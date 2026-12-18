#!/usr/bin/env python3
"""Baut die Webseite von Hausmeister Helden nach webseite/public/.

Alle Inhalte stehen in diesem Skript (FIRMA, LEISTUNGEN, FAQ, ORTE) und in
inhalte/ratgeber/*.md. Ändern -> `python3 webseite/build.py` -> public/ hochladen.
Keine Abhängigkeiten außer Python 3.
"""
import datetime as dt
import html
import json
import re
import shutil
from pathlib import Path

ROOT = Path(__file__).resolve().parent
OUT = ROOT / "public"
HEUTE = dt.date.today()
# Versionskennung für CSS/JS: ändert sich nur, wenn sich die Dateien ändern (nicht täglich)
import hashlib as _h
ASSET_V = _h.sha1(b"".join((Path(__file__).resolve().parent / "static" / f).read_bytes() for f in ("style.css", "app.js"))).hexdigest()[:8]

# ---------------------------------------------------------------- Preise (einzige Quelle: portal/app/vertrieb/preisliste.json)
PREISLISTE = json.loads((ROOT.parent / "portal" / "app" / "vertrieb" / "preisliste.json").read_text(encoding="utf-8"))
P, WD = PREISLISTE["preise"], PREISLISTE["winterdienst_staffel"]


def eur(cent, stellen=2) -> str:
    """Cent (int oder Text) → „12,50 €“ bzw. bei stellen=0 „156 €“."""
    wert = float(cent) / 100
    text = f"{wert:,.{stellen}f}".replace(",", "X").replace(".", ",").replace("X", ".")
    return f"{text} €"


MWST = 1.19  # Bruttopreise für Privatkunden (PAngV); § 19 UStG ist beim Inhaber noch offen


def brutto(cent, stellen=2) -> str:
    """Nettopreis in Cent → Bruttopreis inkl. 19 % MwSt. als Euro-Text (für Privatkunden)."""
    from decimal import Decimal, ROUND_HALF_UP
    return eur((Decimal(str(cent)) * Decimal(str(MWST))).quantize(Decimal("1"), ROUND_HALF_UP), stellen)  # auf volle Cent, kaufmännisch


def cent_m(wert) -> str:
    """Cent-Werte mit Nachkomma (z. B. „14“ = 0,14 €) als Euro-Text."""
    return eur(float(wert), 2)


TH_BEISPIEL = round((P["th_grund"] + 3 * P["th_etage"]) * 52 / 12)        # 1 Treppenhaus, 3 Etagen, wöchentlich
WD_BEISPIEL_SAISON = P["wd_grund"] + 25 * P["wd_lfm"]                      # Saisonpauschale bei 25 m
HECKE_BIS_M = str(PREISLISTE["hecke"]["hoehe_pauschal_bis_m"]).replace(".", ",")
PREISE_JS = json.dumps({"th_grund": P["th_grund"], "th_etage": P["th_etage"], "th_zuschlag": float(P["th_zuschlag_14taegig"]),
                        "mu_termin": P["mu_termin"], "mu_leerung": P["mu_leerung"], "wd": WD, "wd_grund": P["wd_grund"],
                        "wd_lfm": P["wd_lfm"]})

# ---------------------------------------------------------------- Stammdaten
FIRMA = {
    "name": "Hausmeister Helden",
    "inhaber": "Martin Ogur",
    "strasse": "Auf der Benkert 68",
    "plz": "33330",
    "ort": "Gütersloh",
    "tel": "05241 3389748",
    "tel_link": "+4952413389748",
    "wa": "4952413389748",
    "mail": "info@haus-meister-helden.de",
    "url": "https://www.haus-meister-helden.de",
    "zeiten": "Mo–Sa, 7:00–20:00 Uhr",
    "slogan": "Ihr Haus. Unsere Pflicht.",
    # Microsoft Clarity (Besucherstatistik). Lädt nur nach Einwilligung im Banner. Leer = aus, kein Banner.
    "clarity_id": "zn0j31ario",
    # Google-Bewertungslink (aus dem Google-Unternehmensprofil: „Bewertungen erhalten“ → Link kopieren).
    # Solange leer, zeigt /bewertung.html eine Danke-Seite mit Kontaktmöglichkeit statt der Weiterleitung.
    "google_bewertung": "",
    "geo": (51.9069, 8.3786),  # ungefähr Gütersloh – für Google
}
ORTE = ["Gütersloh", "Rheda-Wiedenbrück", "Verl", "Harsewinkel", "Herzebrock-Clarholz",
        "Steinhagen", "Halle (Westf.)", "Schloß Holte-Stukenbrock", "Bielefeld-Süd", "Rietberg"]

ICON = {
    "reinigung": '<path d="M3 21h18M6 21V10l6-5 6 5v11"/><path d="M10 21v-5h4v5"/><path d="M17 3l1 2 2 1-2 1-1 2-1-2-2-1 2-1z"/>',
    "winter": '<path d="M12 2v20M4.9 6l14.2 12M19.1 6L4.9 18"/><path d="M9 3.5l3 2 3-2M9 20.5l3-2 3 2M3 10l3.3.8L5.5 14M21 10l-3.3.8.8 3.2"/>',
    "garten": '<path d="M11 20A7 7 0 0 1 9.8 6.1C15.5 5 17 4.5 19 2c1 2 2 4.2 2 8 0 5.5-4.8 10-10 10z"/><path d="M2 21c0-3 1.9-5.4 5.2-6.1C9.5 14.5 12 13 13 12"/>',
    "reparatur": '<path d="M14.7 6.3a1 1 0 0 0 0 1.4l1.6 1.6a1 1 0 0 0 1.4 0l3.8-3.8a6 6 0 0 1-7.9 7.9l-6.9 6.9a2.1 2.1 0 0 1-3-3l6.9-6.9a6 6 0 0 1 7.9-7.9l-3.8 3.8z"/>',
    "muell": '<path d="M3 6h18M8 6V4h8v2M19 6l-1 14a2 2 0 0 1-2 2H8a2 2 0 0 1-2-2L5 6M10 11v6M14 11v6"/>',
    "kontrolle": '<rect x="8" y="2" width="8" height="4" rx="1"/><path d="M16 4h2a2 2 0 0 1 2 2v14a2 2 0 0 1-2 2H6a2 2 0 0 1-2-2V6a2 2 0 0 1 2-2h2"/><path d="M9 14l2 2 4-4"/>',
    "phone": '<path d="M22 16.9v3a2 2 0 0 1-2.2 2 19.8 19.8 0 0 1-8.6-3.1 19.5 19.5 0 0 1-6-6A19.8 19.8 0 0 1 2.1 4.2 2 2 0 0 1 4.1 2h3a2 2 0 0 1 2 1.7c.1 1 .4 1.9.7 2.8a2 2 0 0 1-.5 2.1L8 9.9a16 16 0 0 0 6 6l1.3-1.3a2 2 0 0 1 2.1-.4c.9.3 1.8.6 2.8.7a2 2 0 0 1 1.7 2z"/>',
    "mail": '<rect x="2" y="4" width="20" height="16" rx="2"/><path d="M22 7l-10 6L2 7"/>',
    "pin": '<path d="M20 10c0 6-8 12-8 12S4 16 4 10a8 8 0 0 1 16 0z"/><circle cx="12" cy="10" r="3"/>',
    "clock": '<circle cx="12" cy="12" r="10"/><path d="M12 6v6l4 2"/>',
    "check": '<path d="M5 12l5 5 9-10"/>',
    "arrow": '<path d="M5 12h14M13 6l6 6-6 6"/>',
    "shield": '<path d="M12 22s8-4 8-10V5l-8-3-8 3v7c0 6 8 10 8 10z"/><path d="M9 12l2 2 4-4"/>',
    "user": '<circle cx="12" cy="8" r="4"/><path d="M4 21a8 8 0 0 1 16 0"/>',
    "bolt": '<path d="M13 2L3 14h9l-1 8 10-12h-9z"/>',
    "euro": '<path d="M18 7a7 7 0 1 0 0 10M4 10h10M4 14h10"/>',
}
WA_SVG = ('<svg viewBox="0 0 32 32" aria-hidden="true"><path fill="currentColor" d="M16 3C8.8 3 3 8.7 3 15.8c0 2.3.6 4.5 1.8 6.4L3 29l7-1.8a13 13 0 0 0 6 1.5c7.2 0 13-5.7 13-12.8S23.2 3 16 3zm0 23.4c-1.9 0-3.8-.5-5.4-1.5l-.4-.2-4.1 1.1 1.1-4-.3-.4a10.5 10.5 0 0 1-1.6-5.6C5.3 10 10.1 5.3 16 5.3s10.7 4.7 10.7 10.5S21.9 26.4 16 26.4zm5.9-7.9c-.3-.2-1.9-.9-2.2-1s-.5-.2-.7.2-.8 1-1 1.2-.4.2-.7.1a8.7 8.7 0 0 1-4.3-3.7c-.3-.6.3-.5.9-1.6.1-.2 0-.4 0-.5l-1-2.4c-.3-.6-.5-.5-.7-.5h-.6c-.2 0-.6.1-.9.4s-1.1 1.1-1.1 2.7 1.2 3.1 1.3 3.3c.2.2 2.3 3.5 5.5 4.9 2 .9 2.8.9 3.8.8.6-.1 1.9-.8 2.2-1.5s.3-1.3.2-1.5c-.1-.1-.3-.2-.7-.4z"/></svg>')


def icon(name, cls=""):
    return f'<svg class="{cls}" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">{ICON[name]}</svg>'


LOGO = ('<svg viewBox="0 0 240 56" role="img" aria-label="Hausmeister Helden">'
        '<g fill="none" stroke="#7ccc13" stroke-width="6" stroke-linecap="round" stroke-linejoin="round">'
        '<path d="M5 31L29 9l10 9v-8h7v14l11 10"/></g>'
        '<g fill="#7ccc13"><rect x="21" y="25" width="5" height="5" rx="1"/><rect x="28" y="25" width="5" height="5" rx="1"/>'
        '<rect x="21" y="32" width="5" height="5" rx="1"/><rect x="28" y="32" width="5" height="5" rx="1"/></g>'
        '<text x="68" y="31" font-family="Archivo,system-ui,sans-serif" font-weight="850" font-stretch="82%" font-size="27" fill="currentColor" textLength="164" lengthAdjust="spacingAndGlyphs">HAUSMEISTER</text>'
        '<text x="69" y="50" font-family="Archivo,system-ui,sans-serif" font-weight="500" font-size="12.5" fill="currentColor" textLength="160" lengthAdjust="spacing">HELDEN</text>'
        '</svg>')

# ---------------------------------------------------------------- Leistungen
LEISTUNGEN = [
    {
        "slug": "treppenhausreinigung-guetersloh", "icon": "reinigung", "name": "Treppenhausreinigung",
        "kurz": "Regelmäßige Reinigung von Treppenhäusern, Fluren und Gemeinschaftsbereichen – sauber, zuverlässig, termingerecht.",
        "preis": f"ab {eur(TH_BEISPIEL, 0)}", "einheit": "netto / Monat · wöchentlich, 3 Etagen",
        "preisdetail": f"{eur(P['th_grund'], 0)} je Treppenhaus und Reinigung plus {eur(P['th_etage'], 0)} je Etage (netto). Aufzugkabine {eur(P['th_aufzug'])} je Reinigung. Bei 14-täglicher Reinigung {round(float(P['th_zuschlag_14taegig']) * 100)} % Aufschlag je Reinigung. Beispiel: 1 Treppenhaus mit 3 Etagen, wöchentlich = ca. {eur(TH_BEISPIEL, 0)} netto im Monat.",
        "brutto": f"privat ca. {brutto(TH_BEISPIEL, 0)} inkl. 19 % MwSt.",
        "brutto_detail": f"{brutto(P['th_grund'])} je Treppenhaus und Reinigung plus {brutto(P['th_etage'])} je Etage, Aufzugkabine {brutto(P['th_aufzug'])}; Beispiel 1 Treppenhaus mit 3 Etagen, wöchentlich = ca. {brutto(TH_BEISPIEL, 0)} im Monat.",
        "titel": "Treppenhausreinigung in Gütersloh",
        "intro": "Ein sauberes Treppenhaus ist die Visitenkarte jedes Mehrfamilienhauses. Wir reinigen Treppen, Flure, Handläufe, Eingangsbereiche und Kellergänge nach festem Plan – damit Mieter zufrieden sind und Sie keine Beschwerden mehr bearbeiten müssen.",
        "umfang": ["Treppenstufen und Podeste kehren und feucht wischen", "Handläufe, Geländer, Lichtschalter und Türgriffe reinigen",
                   "Eingangsbereich, Briefkastenanlage und Haustür säubern", "Kellerflure und Gemeinschaftsräume nach Absprache",
                   "Spinnweben entfernen, Fensterbänke abwischen", "Gebäudekontrolle mit Fotoprotokoll – inklusive"],
        "fuer": "Hausverwaltungen, WEG-Verwaltungen, Vermieter und Eigentümergemeinschaften in Gütersloh und Umgebung.",
        "faq": [("Wie oft wird gereinigt?", "Wöchentlich, 14-täglich oder monatlich – ganz nach Bedarf. Den günstigsten Preis je Reinigung haben Sie bei wöchentlicher Reinigung."),
                ("Bringen Sie Reinigungsmittel mit?", "Ja, Material und Reinigungsmittel bringen wir mit."),
                ("Was passiert, wenn etwas kaputt ist?", "Wir melden Ihnen Schäden mit Foto und beheben Kleinigkeiten auf Wunsch direkt mit.")],
        "ratgeber": [("ratgeber-treppenhausreinigung-mehrfamilienhaus.html", "Treppenhausreinigung im Mehrfamilienhaus: Wie oft, wer macht's, wer zahlt?"),
                     ("ratgeber-hausmeisterkosten-umlegen.html", "Hausmeisterkosten umlegen: Was Vermieter und Verwaltungen wissen sollten")],
    },
    {
        "slug": "winterdienst-guetersloh", "icon": "winter", "name": "Winterdienst",
        "kurz": "Schneeräumung, Eisentfernung und Streudienst für sichere Zugänge – werktags bis 7 Uhr geräumt und gestreut. Saison von November bis März.",
        "preis": f"ab {eur(WD['bereitstellung'], 0)}", "einheit": f"netto / Saison + ab {eur(WD['streu_bis_25m'], 0)} je Einsatz",
        "preisdetail": (f"Bereitstellung {eur(WD['bereitstellung'])} je Objekt und Saison (Geräte, Streumittel, Wetterkontrolle, Einsatzprotokoll). "
                        f"Danach zahlen Sie nur tatsächliche Einsätze: Streuen bei Glätte und Schnee bis 3 cm {eur(WD['streu_bis_25m'])}, "
                        f"Räumen und Streuen bis 15 cm Schnee {eur(WD['raeum_bis_25m'])} je Einsatz (bis {WD['grund_meter']} m Gehweg; "
                        f"je weiterer Meter {eur(WD['streu_je_weiterer_m'])} bzw. {eur(WD['raeum_je_weiterer_m'])}), darüber nach Aufwand {eur(P['stunde'])} je Stunde. "
                        f"Planbar statt nach Einsatz: Saisonpauschale {eur(P['wd_grund'], 0)} + {eur(P['wd_lfm'])} je Meter, alle Einsätze inklusive "
                        f"(25 m = {eur(WD_BEISPIEL_SAISON)}). Alle Preise netto, Saison November–März. Einzeleinsatz ohne Vertrag ab {eur(P['wd_einzeleinsatz'])}."),
        "brutto": f"privat {brutto(WD['bereitstellung'])} + ab {brutto(WD['streu_bis_25m'])} inkl. 19 % MwSt.",
        "brutto_detail": (f"Bereitstellung {brutto(WD['bereitstellung'])} je Objekt und Saison, Streueinsatz {brutto(WD['streu_bis_25m'])}, "
                          f"Räumen und Streuen bis 15 cm {brutto(WD['raeum_bis_25m'])} je Einsatz (bis {WD['grund_meter']} m; je weiterer Meter "
                          f"{brutto(WD['streu_je_weiterer_m'])} bzw. {brutto(WD['raeum_je_weiterer_m'])}), darüber {brutto(P['stunde'])} je Stunde. "
                          f"Saisonpauschale {brutto(P['wd_grund'])} + {brutto(P['wd_lfm'])} je Meter. Einzeleinsatz ohne Vertrag ab {brutto(P['wd_einzeleinsatz'])}."),
        "titel": "Winterdienst in Gütersloh",
        "ratgeber": [("ratgeber-raeumpflicht-guetersloh.html", "Räumpflicht in Gütersloh: Was Vermieter und Eigentümer wissen müssen"),
                     ("ratgeber-winterdienst-pflichten-vermieter.html", "Winterdienst: Diese Pflichten haben Vermieter und Verwaltungen"),
                     ("ratgeber-frostschutz-mehrfamilienhaus.html", "Frostschutz im Mehrfamilienhaus: Was Vermieter vor Weihnachten und bei Leerstand tun sollten")],
        "intro": "Als Eigentümer oder Verwalter tragen Sie die Verkehrssicherungspflicht – rutscht jemand vor Ihrem Haus aus, kann das teuer werden. Wir übernehmen das Räumen und Streuen zuverlässig und dokumentieren jeden Einsatz, damit Sie im Ernstfall einen Nachweis haben.",
        "umfang": ["Räumen von Gehwegen, Hauszugängen, Treppen und Mülltonnenplätzen", "Streuen mit abstumpfenden bzw. zulässigen Streumitteln",
                   "Werktags bis 7 Uhr geräumt und gestreut – passend zu den Räumzeiten in Gütersloh", "Kontrollfahrten bei Glätte- und Schneewarnung",
                   "Einsatzdokumentation mit Datum und Uhrzeit", "Saisonvertrag von November bis März"],
        "fuer": "Hausverwaltungen, Vermieter, Gewerbeobjekte, Praxen und Privathäuser in Gütersloh und Umgebung.",
        "faq": [("Ab wann muss geräumt werden?", "Die genauen Zeiten regelt die Straßenreinigungssatzung der jeweiligen Stadt. In Gütersloh muss Schnee, der nach 20 Uhr gefallen ist, werktags bis 7 Uhr und an Sonn- und Feiertagen bis 9 Uhr des folgenden Tages beseitigt sein (§ 4 der Straßenreinigungssatzung). Wir räumen und streuen werktags bis 7 Uhr – sprechen Sie uns an."),
                ("Übernehmen Sie die Haftung?", "Wir übernehmen die Durchführung des Winterdienstes vertraglich und dokumentieren jeden Einsatz. Details regelt der Winterdienstvertrag."),
                ("Kann ich noch mitten in der Saison einsteigen?", "Ja, solange Kapazitäten frei sind. Fragen Sie am besten frühzeitig an.")],
    },
    {
        "slug": "gartenpflege-guetersloh", "icon": "garten", "name": "Gartenarbeit",
        "kurz": "Rasenmähen, Heckenpflege, Laub entfernen – Ihre Grünanlagen gepflegt das ganze Jahr über.",
        "preis": "ab 0,30 €", "einheit": "netto je m² Grünfläche / Monat · Richtwert",
        "preisdetail": (f"Abrechnung nach Fläche statt pauschal: {eur(P['ga_gang'])} je Einsatz plus z. B. {cent_m(P['ga_rasen_qm'])} je m² Rasen und Mahd, "
                        f"{cent_m(P['ga_beet_qm'])} je m² Beet, Hecke bis {HECKE_BIS_M} m Höhe {cent_m(P['ga_hecke_lfm'])} je Meter, höhere Hecken nach Aufwand "
                        f"({eur(P['stunde'])} je Stunde + Entsorgung) (netto). Richtwert für eine Jahrespauschale: etwa 0,30–0,40 € netto je m² Grünfläche und Monat – "
                        f"kein Festpreis, das genaue Angebot erhalten Sie nach der Besichtigung."),
        "brutto": "privat ab 0,36 € inkl. 19 % MwSt.",
        "brutto_detail": (f"{brutto(P['ga_gang'])} je Einsatz, Rasen {brutto(P['ga_rasen_qm'])} je m² und Mahd, Beet {brutto(P['ga_beet_qm'])} je m², "
                          f"Hecke bis {HECKE_BIS_M} m {brutto(P['ga_hecke_lfm'])} je Meter, höhere Hecken {brutto(P['stunde'])} je Stunde + Entsorgung. "
                          f"Richtwert Jahrespauschale etwa 0,36–0,48 € je m² und Monat."),
        "titel": "Gartenpflege in Gütersloh",
        "intro": "Gepflegte Außenanlagen steigern den Wert einer Immobilie und sorgen für zufriedene Mieter. Wir kümmern uns um Rasen, Hecken, Beete und Laub – regelmäßig und ohne dass Sie daran denken müssen.",
        "umfang": ["Rasen mähen und Kanten schneiden", "Hecken- und Strauchschnitt", "Laub entfernen im Herbst",
                   "Beete von Unkraut befreien", "Wege und Plätze sauber halten", "Grünschnitt-Entsorgung nach Absprache"],
        "fuer": "Wohnanlagen, Mehrfamilienhäuser, Gewerbeflächen und Privatgärten in Gütersloh und Umgebung.",
        "faq": [("Machen Sie auch einmalige Einsätze?", "Ja – zum Beispiel einen Frühjahrs- oder Herbstschnitt. Für Wohnanlagen empfehlen wir die laufende Pflege."),
                ("Wer entsorgt den Grünschnitt?", "Auf Wunsch übernehmen wir die Entsorgung – das klären wir im Angebot.")],
    },
    {
        "slug": "kleinreparaturen-guetersloh", "icon": "reparatur", "name": "Kleinreparaturen",
        "kurz": "Türen, Beleuchtung, kleine Defekte – wir beheben Schäden schnell und fachgerecht, bevor sie größer werden.",
        "preis": eur(P["stunde"]), "einheit": "netto / Stunde",
        "preisdetail": f"{eur(P['stunde'])} netto je Stunde, abgerechnet je angefangene 15 Minuten (mindestens 30 Minuten). Material nach Verbrauch.",
        "brutto": f"privat {brutto(P['stunde'])} inkl. 19 % MwSt.",
        "brutto_detail": f"{brutto(P['stunde'])} je Stunde, je angefangene 15 Minuten {brutto(P['viertelstunde'])}, mindestens {brutto(P['mindestauftrag'])}.",
        "titel": "Kleinreparaturen & Hausmeister-Arbeiten in Gütersloh",
        "intro": "Eine klemmende Tür, ein defektes Licht im Flur, eine lose Leiste – kleine Schäden werden schnell zu großen Ärgernissen. Wir erledigen Kleinreparaturen zügig und melden Ihnen, was gemacht wurde.",
        "umfang": ["Leuchtmittel tauschen, Bewegungsmelder prüfen", "Türen, Türschließer und Schlösser einstellen",
                   "Kleine Montagen und Ausbesserungen", "Silikonfugen, Leisten, Griffe", "Meldung größerer Schäden mit Foto an die Verwaltung"],
        "fuer": "Hausverwaltungen, Vermieter und Gewerbekunden – auch als Ergänzung zur laufenden Objektbetreuung.",
        "faq": [("Wie schnell sind Sie vor Ort?", "Sie erhalten innerhalb von 24 Stunden eine Rückmeldung, dann stimmen wir den Termin mit Ihnen ab."),
                ("Machen Sie auch Elektro- oder Sanitärarbeiten?", "Arbeiten, die einen Meisterbetrieb erfordern, übernehmen wir nicht – wir melden sie Ihnen und koordinieren auf Wunsch mit einem Fachbetrieb.")],
    },
    {
        "slug": "muelltonnen-service-guetersloh", "icon": "muell", "name": "Mülltonnen-Service",
        "kurz": "Bereitstellen, zurückstellen und Sauberhalten der Müllbereiche – ohne dass Sie daran denken müssen.",
        "preis": eur(P["mu_termin"]), "einheit": "netto je Abfuhrtermin",
        "preisdetail": f"{eur(P['mu_termin'])} je Abfuhrtermin (Bereitstellen und Zurückstellen) plus {eur(P['mu_leerung'])} je Tonnen-Leerung, Müllplatz kehren {eur(P['mu_platz_woche'])} je Woche (netto). Für ein typisches Mehrfamilienhaus meist 70–100 € im Monat.",
        "brutto": f"privat {brutto(P['mu_termin'])} inkl. 19 % MwSt.",
        "brutto_detail": f"{brutto(P['mu_termin'])} je Abfuhrtermin plus {brutto(P['mu_leerung'])} je Tonnen-Leerung, Müllplatz kehren {brutto(P['mu_platz_woche'])} je Woche.",
        "titel": "Mülltonnen-Service in Gütersloh",
        "intro": "Volle Tonnen, die nicht rausgestellt wurden, und unordentliche Müllplätze sind ein Dauerthema in Mehrfamilienhäusern. Wir stellen die Tonnen zu den Abfuhrterminen bereit, holen sie zurück und halten den Müllplatz sauber.",
        "umfang": ["Bereitstellen der Tonnen zu den Abfuhrterminen", "Zurückstellen nach der Leerung", "Müllplatz sauber halten",
                   "Fehlbefüllungen melden", "Sperrmüll-Ablagerungen dokumentieren und melden"],
        "fuer": "Mehrfamilienhäuser, Wohnanlagen und Gewerbeobjekte in Gütersloh und Umgebung.",
        "faq": [("Kennen Sie die Abfuhrtermine?", "Ja, wir richten uns nach dem Abfuhrkalender Ihrer Stadt.")],
    },
    {
        # Entscheidung Inhaber 02.12.2026: inklusive bei jedem Auftrag; Kontrollpreis wird öffentlich nicht genannt
        "slug": None, "icon": "kontrolle", "name": "Gebäudekontrolle", "feature": True,
        "kurz": "Gebäudekontrolle mit Fotoprotokoll – bei jedem Auftrag inklusive (z. B. Treppenhaus, Winterdienst, Garten, Mülltonnen, Reparaturen). Fällt uns etwas auf, melden wir es Ihnen.",
        "preis": "Inklusive", "einheit": "bei jedem Auftrag",
        "brutto": "Nur Kontrolle ohne weiteren Auftrag: Preis auf Anfrage",
    },
]

# Entscheidung Inhaber 02.12.2026: Kennenlern-Angebot gilt für Verwaltungen, WEGs (auch selbstverwaltete) und private Vermieter
PROBEREINIGUNG = ("Eine kostenlose Probereinigung (1 Treppenhaus je Auftraggeber) für Hausverwaltungen, WEGs (auch selbstverwaltete) und private Vermieter, "
                  "die ihre Häuser selbst verwalten – Anfrage bis 31.01.2027.")

FAQ = [
    ("Was kostet ein Hausmeisterservice in Gütersloh?", "Das hängt von Größe und Leistungen ab. Ein Treppenhaus mit 3 Etagen wöchentlich zu reinigen kostet z. B. ca. " + eur(TH_BEISPIEL, 0) + " netto im Monat, Winterdienst ab " + eur(WD['bereitstellung'], 0) + " netto Bereitstellung pro Saison plus ab " + eur(WD['streu_bis_25m'], 0) + " je Einsatz. Wir rechnen nach tatsächlichem Aufwand, nicht pauschal pro Wohnung. Mit unserem Preisrechner sehen Sie sofort einen Richtwert – das konkrete Angebot erhalten Sie nach einer kostenlosen Besichtigung."),
    ("Wie schnell bekomme ich ein Angebot?", "Sie erhalten innerhalb von 24 Stunden eine Rückmeldung. Nach der kostenlosen Objektbesichtigung erstellen wir Ihnen zügig ein schriftliches Angebot."),
    ("In welchen Orten sind Sie im Einsatz?", "In Gütersloh und Umgebung – unter anderem in " + ", ".join(ORTE[1:6]) + ". Fragen Sie gern auch für andere Orte im Kreis Gütersloh an."),
    ("Arbeiten Sie auch für Hausverwaltungen mit mehreren Objekten?", "Ja, genau darauf sind wir ausgerichtet: ein fester Ansprechpartner für alle Objekte, eine Gebäudekontrolle mit Fotoprotokoll bei jedem Auftrag inklusive und beim Winterdienst ein Einsatzprotokoll, das Sie direkt an Eigentümer weitergeben können."),
    ("Wie erreiche ich Sie am schnellsten?", f"Per Telefon oder WhatsApp unter {FIRMA['tel']} – {FIRMA['zeiten']}. Sie können uns auch über das Anfrageformular schreiben."),
    ("Gibt es eine Mindestlaufzeit?", "Die Laufzeit vereinbaren wir individuell im Angebot. Für einmalige Einsätze wie Gartenarbeit oder Reparaturen gibt es keine Laufzeit."),
]


# ---------------------------------------------------------------- Hilfen
def e(s):
    return html.escape(s, quote=True)


def wa(text="Hallo Hausmeister Helden, ich hätte gern ein Angebot."):
    from urllib.parse import quote
    return f"https://wa.me/{FIRMA['wa']}?text={quote(text)}"


def saison():
    m = HEUTE.month
    if m in (11, 12, 1, 2):
        return ("❄️ Winterdienst-Saison November bis März – jetzt für diesen Winter anfragen.", "winterdienst-guetersloh.html")
    if m in (3, 4, 5):
        return ("🌱 Frühjahr: Jetzt Gartenpflege und Frühjahrsputz für Ihre Wohnanlage planen.", "gartenpflege-guetersloh.html")
    if m in (6, 7, 8):
        return ("🌿 Sommer: Rasen, Hecken und Außenanlagen – wir halten alles in Schuss.", "gartenpflege-guetersloh.html")
    return ("🍂 Herbst: Laubentfernung jetzt buchen – und den Winterdienst gleich mit.", "winterdienst-guetersloh.html")


def schema_business():
    return {
        "@context": "https://schema.org", "@type": "HomeAndConstructionBusiness",
        "@id": FIRMA["url"] + "/#firma", "name": FIRMA["name"], "url": FIRMA["url"] + "/",
        "image": FIRMA["url"] + "/img/logo.jpg", "logo": FIRMA["url"] + "/img/logo.jpg",
        "telephone": FIRMA["tel_link"], "email": FIRMA["mail"], "founder": FIRMA["inhaber"],
        "slogan": FIRMA["slogan"], "priceRange": "€€",
        "address": {"@type": "PostalAddress", "streetAddress": FIRMA["strasse"], "postalCode": FIRMA["plz"],
                    "addressLocality": FIRMA["ort"], "addressRegion": "NRW", "addressCountry": "DE"},
        "geo": {"@type": "GeoCoordinates", "latitude": FIRMA["geo"][0], "longitude": FIRMA["geo"][1]},
        "areaServed": [{"@type": "City", "name": o} for o in ORTE],
        "openingHoursSpecification": [{"@type": "OpeningHoursSpecification",
                                       "dayOfWeek": ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday"],
                                       "opens": "07:00", "closes": "20:00"}],
        "hasOfferCatalog": {"@type": "OfferCatalog", "name": "Leistungen", "itemListElement": [
            {"@type": "Offer", "itemOffered": {"@type": "Service", "name": l["name"]}} for l in LEISTUNGEN]},
    }


def schema_faq(items):
    return {"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [
        {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in items]}


def ld(obj):
    return '<script type="application/ld+json">' + json.dumps(obj, ensure_ascii=False) + "</script>"


NAV = [("index.html#leistungen", "Leistungen"), ("hausverwaltungen.html", "Für Verwaltungen"),
       ("index.html#preisrechner", "Preisrechner"), ("ratgeber.html", "Ratgeber"), ("index.html#kontakt", "Kontakt")]


def page(slug, title, desc, body, schema=(), nav_home=False):
    canonical = FIRMA["url"] + "/" + ("" if slug == "index.html" else slug)
    s_text, s_link = saison()
    nav = "".join(f'<a href="{(h.replace("index.html", "") if nav_home else h)}">{t}</a>' for h, t in NAV)
    schemas = "".join(ld(x) for x in schema)
    return f"""<!doctype html>
<html lang="de">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{e(title)}</title>
<meta name="description" content="{e(desc)}">
<link rel="canonical" href="{canonical}">
<meta name="theme-color" content="#0d100e">
<meta property="og:type" content="website">
<meta property="og:locale" content="de_DE">
<meta property="og:title" content="{e(title)}">
<meta property="og:description" content="{e(desc)}">
<meta property="og:url" content="{canonical}">
<meta property="og:image" content="{FIRMA['url']}/img/logo.jpg">
<link rel="icon" href="img/favicon.svg" type="image/svg+xml">
<link rel="preload" href="fonts/archivo.woff2" as="font" type="font/woff2" crossorigin>
<link rel="preload" href="fonts/inter.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="style.css?v={ASSET_V}">
{f'<meta name="hh-clarity" content="{e(FIRMA["clarity_id"])}">' if FIRMA["clarity_id"] else ""}
{schemas}
</head>
<body>
<a class="skip" href="#main">Zum Inhalt springen</a>
<div class="season"><a href="{s_link}">{s_text}</a></div>
<div class="topbar"><div class="container">
  <span><span class="dot"></span>Gütersloh &amp; Umgebung<span class="hours"> · {FIRMA['zeiten']}</span></span>
  <span><a href="tel:{FIRMA['tel_link']}">{FIRMA['tel']}</a><span class="hide-sm"> · <a href="mailto:{FIRMA['mail']}">{FIRMA['mail']}</a></span></span>
</div></div>
<header class="header"><div class="container">
  <a class="brand" href="{'#top' if nav_home else 'index.html'}">{LOGO}</a>
  <button class="nav-toggle" aria-label="Menü öffnen" aria-expanded="false" aria-controls="nav"><span></span><span></span><span></span></button>
  <nav class="nav" id="nav" aria-label="Hauptmenü">{nav}<a class="btn btn-primary" href="{'#kontakt' if nav_home else 'index.html#kontakt'}">Kostenlos anfragen</a></nav>
</div></header>
<main id="main">
{body}
</main>
{cta_band()}
{footer()}
<div class="mobilebar">
  <a class="btn btn-ghost" style="color:#fff;border-color:#3a423c" href="tel:{FIRMA['tel_link']}">{icon('phone')} Anrufen</a>
  <a class="btn btn-wa" href="{wa()}" target="_blank" rel="noopener">{WA_SVG} WhatsApp</a>
</div>
<a class="wa-float" href="{wa()}" target="_blank" rel="noopener" aria-label="Per WhatsApp schreiben" style="color:#fff">{WA_SVG}</a>
<script id="hh-preise" type="application/json">{PREISE_JS}</script>
<script src="app.js?v={ASSET_V}" defer></script>
</body>
</html>
"""


def cta_band():
    return f"""<section class="cta-band"><div class="container">
  <div><h2>Bereit für Ihren Helden?</h2><p>Kostenlose Objektbesichtigung · Antwort innerhalb von 24 Stunden</p></div>
  <div class="btn-row"><a class="btn btn-dark" href="tel:{FIRMA['tel_link']}">{icon('phone')} {FIRMA['tel']}</a>
  <a class="btn btn-ghost" href="{wa()}" target="_blank" rel="noopener">{WA_SVG} WhatsApp</a></div>
</div></section>"""


def footer():
    leist = "".join(f'<li><a href="{l["slug"]}.html">{l["name"]}</a></li>' for l in LEISTUNGEN if l["slug"])
    orte = "".join(f"<li>{o}</li>" for o in ORTE[:7])
    return f"""<footer class="footer"><div class="container">
<div class="cols">
  <div><a class="brand" href="index.html" style="color:#fff">{LOGO}</a>
  <p style="margin-top:18px;max-width:34ch">Hausmeisterservice für Hausverwaltungen, Eigentümer und Gewerbe in Gütersloh &amp; Umgebung. {FIRMA['slogan']}</p></div>
  <div><h4>Leistungen</h4><ul>{leist}<li><a href="hausverwaltungen.html">Für Hausverwaltungen</a></li><li><a href="karriere.html">Jobs &amp; Karriere</a></li></ul></div>
  <div><h4>Einsatzgebiet</h4><ul>{orte}</ul></div>
  <div><h4>Kontakt</h4><ul>
    <li>{FIRMA['name']}<br>{FIRMA['strasse']}<br>{FIRMA['plz']} {FIRMA['ort']}</li>
    <li><a href="tel:{FIRMA['tel_link']}">{FIRMA['tel']}</a></li>
    <li><a href="mailto:{FIRMA['mail']}">{FIRMA['mail']}</a></li>
    <li>{FIRMA['zeiten']}</li></ul></div>
</div>
<div class="legal"><span>© {HEUTE.year} {FIRMA['name']} · Inhaber {FIRMA['inhaber']}</span>
<span><a href="impressum.html">Impressum</a> · <a href="datenschutz.html">Datenschutz</a>{' · <a href="#" data-statistik>Statistik-Einstellungen</a>' if FIRMA["clarity_id"] else ""} · <a href="ratgeber.html">Ratgeber</a> · <a href="karriere.html">Jobs</a></span></div>
</div></footer>"""


def leistungen_saison():
    """Reihenfolge der Leistungskarten nach Jahreszeit: Saisonleistung zuerst, Objektkontrolle bleibt am Ende."""
    m = HEUTE.month
    vorne = {11: "winter", 12: "winter", 1: "winter", 2: "winter", 9: "garten", 10: "garten"}.get(m, "garten")
    zweite = "winter" if m in (9, 10) else None
    def rang(l):
        if l.get("feature"):
            return 9
        if l["icon"] == vorne:
            return 0
        if l["icon"] == zweite:
            return 1
        return 2
    return sorted(LEISTUNGEN, key=rang)


def leistung_cards(link_prefix=""):
    out = []
    for l in leistungen_saison():
        cls = "card feature reveal" if l.get("feature") else "card reveal"
        more = f'<a class="more" href="{link_prefix}{l["slug"]}.html" aria-label="Mehr zu {e(l["name"])}">Mehr erfahren →</a>' if l["slug"] else '<span class="pill">Mit Fotoprotokoll</span>'
        out.append(f"""<article class="{cls}">
  <div class="icon">{icon(l['icon'])}</div>
  <h3>{l['name']}</h3>
  <p>{l['kurz']}</p>
  <div class="price"><span><b>{l['preis']}</b> <small>{l['einheit']}</small><small class="brutto">{l.get('brutto', '')}</small></span>{more}</div>
</article>""")
    return "\n".join(out)


def faq_html(items):
    return '<div class="faq">' + "".join(f"<details><summary>{e(q)}</summary><p>{e(a)}</p></details>" for q, a in items) + "</div>"


# ---------------------------------------------------------------- Startseite
def startseite(artikel):
    towns = "".join(f'<span class="{"main" if i == 0 else ""}">{o}</span>' for i, o in enumerate(ORTE))
    pins = [("Gütersloh", 50, 50, "center"), ("Harsewinkel", 28, 24, ""), ("Herzebrock-Clarholz", 24, 70, ""),
            ("Rheda-Wiedenbrück", 44, 80, ""), ("Rietberg", 62, 86, ""), ("Verl", 74, 62, ""),
            ("Schloß Holte-St.", 82, 40, ""), ("Steinhagen", 66, 18, ""), ("Halle (Westf.)", 40, 10, "")]
    pin_html = "".join(f'<span class="pin {c}" style="left:{x}%;top:{y}%">{n}</span>' for n, x, y, c in pins)
    neueste = "".join(f'<article class="card reveal"><time datetime="{a["datum"]}">{fmt_datum(a["datum"])}</time><h3>{e(a["titel"])}</h3><p>{e(a["beschreibung"])}</p><div class="price"><a class="more" href="{a["datei"]}">Weiterlesen →</a></div></article>' for a in artikel[:3])
    body = f"""
<section class="hero" id="top"><div class="container">
  <div>
    <span class="badge"><span class="dot" style="display:inline-block;width:8px;height:8px;border-radius:50%;background:#7ccc13"></span> Jetzt in Gütersloh &amp; Umgebung verfügbar</span>
    <h1>Ihr Haus.<span class="hl">Unsere Pflicht.</span></h1>
    <p class="lead">Hausmeisterservice für Hausverwaltungen, Eigentümer und Gewerbe in Gütersloh: Treppenhausreinigung, Winterdienst, Gartenpflege und Kleinreparaturen – mit festem Ansprechpartner und Rückmeldung innerhalb von 24 Stunden.</p>
    <div class="btn-row">
      <a class="btn btn-primary" href="#kontakt">Kostenlose Besichtigung {icon('arrow')}</a>
      <a class="btn btn-ghost" href="#preisrechner">Preis berechnen</a>
    </div>
    <div class="trust">
      <div><strong>24 h</strong><span>Reaktionszeit</span></div>
      <div><strong>0 €</strong><span>Erstbesichtigung</span></div>
      <div><strong>1</strong><span>fester Ansprechpartner</span></div>
      <div><strong>6 Tage</strong><span>erreichbar, 7–20 Uhr</span></div>
    </div>
  </div>
  <div class="hero-visual" aria-hidden="true">
    <div class="report">
      <div class="report-head"><div><b>Einsatzübersicht</b><br><small>Beispiel · Musterstraße 12 · Gütersloh</small></div><span class="pill">Erledigt</span></div>
      <ul>
        <li><span class="chk">{icon('check')}</span><span>Treppenhaus gereinigt<small>EG bis 3. OG, Handläufe, Eingang</small></span></li>
        <li><span class="chk">{icon('check')}</span><span>Gehweg geräumt &amp; gestreut<small>Winterdienst · 06:45 Uhr</small></span></li>
        <li><span class="chk">{icon('check')}</span><span>Leuchtmittel im Keller getauscht<small>Kleinreparatur · Foto im Anhang</small></span></li>
        <li><span class="chk">{icon('check')}</span><span>Gebäudekontrolle ohne Befund<small>Fotoprotokoll · inklusive bei jedem Auftrag</small></span></li>
      </ul>
    </div>
    <div class="chat">Super, danke! Wie immer zuverlässig 👍<small>Beispiel · 07:52</small></div>
  </div>
</div></section>

<section class="section" id="leistungen"><div class="container">
  <div class="section-head"><span class="eyebrow">Was wir tun</span><h2>Alles aus einer Hand</h2>
  <p class="lead">Ein Dienstleister statt fünf: Wir übernehmen die laufende Betreuung Ihrer Immobilie – planbar, dokumentiert und zu transparenten Preisen.</p></div>
  <div class="grid grid-3">{leistung_cards()}</div>
  <div class="note">{icon('euro')} Fairer Festpreis nach Aufwand – nicht pauschal pro Wohnung. Für Hausverwaltungen getrennt nach Betriebskostenarten, damit Sie direkt umlegen können. Preise netto zzgl. 19 % MwSt., für Privatkunden steht der Preis inkl. MwSt. jeweils darunter.</div>
</div></section>

<section class="section dark" id="verwaltungen"><div class="container split">
  <div>
    <span class="eyebrow">Für Hausverwaltungen &amp; WEGs</span>
    <h2>Weniger Anrufe.<br><span class="hl">Mehr Ruhe.</span></h2>
    <p class="lead">Sie verwalten Objekte – wir kümmern uns darum, dass dort alles läuft. Mit klaren Abläufen, die Ihnen Arbeit abnehmen statt neue zu machen.</p>
    <ul class="checklist">
      <li><b>Ein fester Ansprechpartner</b>Inhaber {FIRMA['inhaber']} persönlich – kein Callcenter, keine Warteschleife.</li>
      <li><b>Winterdienst mit Einsatzprotokoll</b>Jeder Räum- und Streueinsatz dokumentiert – direkt weiterleitbar an Eigentümer und Beirat.</li>
      <li><b>Probleme früh erkennen</b>Gebäudekontrolle mit Fotoprotokoll bei jedem Auftrag inklusive, Schäden melden wir mit Foto.</li>
      <li><b>Erreichbar per WhatsApp</b>Kurze Wege, schnelle Antworten – {FIRMA['zeiten']}.</li>
      <li><b>Kennenlern-Angebot</b>{PROBEREINIGUNG}</li>
    </ul>
    <a class="btn btn-primary" href="hausverwaltungen.html">Leistungen für Verwaltungen {icon('arrow')}</a>
  </div>
  <div class="stat-panel reveal">
    <h3>Der Unterschied</h3>
    <table class="compare"><thead><tr><th></th><th>Oft üblich</th><th>Hausmeister Helden</th></tr></thead><tbody>
      <tr><td>Rückmeldung</td><td>Tage</td><td>Innerhalb 24 h</td></tr>
      <tr><td>Ansprechpartner</td><td>Wechselnd</td><td>Immer derselbe</td></tr>
      <tr><td>Winterdienst-Nachweis</td><td>Keiner</td><td>Einsatzprotokoll</td></tr>
      <tr><td>Gebäudekontrolle mit Fotoprotokoll</td><td>Selten vereinbart</td><td>Bei jedem Auftrag inklusive</td></tr>
      <tr><td>Besichtigung</td><td>Kostenpflichtig</td><td>Kostenlos</td></tr>
    </tbody></table>
  </div>
</div></section>

<section class="section soft" id="ablauf"><div class="container">
  <div class="section-head center"><span class="eyebrow">So einfach geht's</span><h2>In 4 Schritten betreut</h2></div>
  <div class="steps">
    <div class="step reveal"><h3>Anfrage</h3><p>Per Telefon, WhatsApp oder Formular – wir melden uns innerhalb von 24 Stunden.</p></div>
    <div class="step reveal"><h3>Besichtigung</h3><p>Wir schauen uns Ihr Objekt kostenlos und unverbindlich vor Ort an.</p></div>
    <div class="step reveal"><h3>Angebot</h3><p>Sie erhalten ein klares Festpreis-Angebot – ohne versteckte Kosten.</p></div>
    <div class="step reveal"><h3>Start</h3><p>Wir legen los – und melden uns, wenn uns am Objekt etwas auffällt.</p></div>
  </div>
</div></section>

<section class="section" id="preisrechner"><div class="container">
  <div class="section-head"><span class="eyebrow">Interaktiver Preisrechner</span><h2>Was kostet Ihr Hausmeisterservice?</h2>
  <p class="lead">Leistungen wählen, Objekt beschreiben – und sofort einen Richtwert sehen. Wir rechnen nach Aufwand, nicht pauschal pro Wohnung.</p></div>
  <form class="calc" id="rechner" onsubmit="return false">
    <div class="calc-in">
      <fieldset><legend>Welche Leistungen benötigen Sie?</legend><div class="chips">
        <label class="chip"><input type="checkbox" name="l" value="reinigung" checked><span>Treppenhausreinigung</span></label>
        <label class="chip"><input type="checkbox" name="l" value="winter"><span>Winterdienst</span></label>
        <label class="chip"><input type="checkbox" name="l" value="garten"><span>Gartenpflege</span></label>
        <label class="chip"><input type="checkbox" name="l" value="muell" checked><span>Mülltonnen-Service</span></label>
      </div></fieldset>
      <div class="calc-grid">
        <div class="field" data-for="reinigung"><label for="r-th">Treppenhäuser</label><input type="number" id="r-th" min="1" max="10" value="1" inputmode="numeric"></div>
        <div class="field" data-for="reinigung"><label for="r-et">Etagen je Treppenhaus</label><input type="number" id="r-et" min="1" max="12" value="3" inputmode="numeric"></div>
        <div class="field" data-for="reinigung"><label for="r-int">Reinigung</label><select id="r-int"><option value="w">wöchentlich</option><option value="z">14-täglich</option></select></div>
        <div class="field" data-for="winter"><label for="r-m">Gehweg + Zuwege (Meter)</label><input type="number" id="r-m" min="0" max="500" value="25" inputmode="numeric"></div>
        <div class="field" data-for="garten"><label for="r-qm">Grünfläche (m²)</label><input type="number" id="r-qm" min="0" max="10000" value="200" inputmode="numeric"></div>
        <div class="field" data-for="muell"><label for="r-ab">Abfuhrtermine pro Monat</label><input type="number" id="r-ab" min="1" max="20" value="6" inputmode="numeric"></div>
      </div>
      <p style="color:var(--muted);font-size:.9rem;margin:0">Gebäudekontrolle mit Fotoprotokoll bei jedem Auftrag inklusive. Kleinreparaturen {eur(P['stunde'])}/Std. netto ({brutto(P['stunde'])} inkl. MwSt.) nach Aufwand. Gartenpflege als Richtwert, das genaue Angebot gibt es nach der Besichtigung.</p>
    </div>
    <div class="calc-out" aria-live="polite">
      <span class="eyebrow" style="color:#7ccc13">Richtwert pro Monat (netto)</span>
      <div class="total" id="summe">– €</div>
      <ul class="breakdown" id="aufstellung"></ul>
      <a class="btn btn-primary" id="rechner-cta" href="{wa()}" target="_blank" rel="noopener">Festpreis-Angebot anfragen {icon('arrow')}</a>
      <small>Richtwerte, netto zzgl. 19 % MwSt. Den Festpreis erhalten Sie nach kostenloser Besichtigung.</small>
    </div>
  </form>
</div></section>

<section class="section soft" id="gebiet"><div class="container split">
  <div>
    <span class="eyebrow">Einsatzgebiet</span><h2>Gütersloh &amp; Umgebung</h2>
    <p class="lead">Wir sind in Gütersloh zu Hause und betreuen Objekte im gesamten Umland. Kurze Wege bedeuten schnelle Einsätze – gerade im Winterdienst entscheidend.</p>
    <div class="towns">{towns}</div>
  </div>
  <div class="map reveal" role="img" aria-label="Einsatzgebiet rund um Gütersloh">{pin_html}</div>
</div></section>

<section class="section" id="ueber-uns"><div class="container split">
  <div>
    <span class="eyebrow">Über uns</span><h2>Nicht irgendein Hausmeister.</h2>
    <p class="lead">Hausmeister Helden steht für einen einfachen Anspruch: Was wir zusagen, halten wir. Wir sind schnell erreichbar, arbeiten sorgfältig und sagen Ihnen offen, was ein Objekt braucht – und was nicht.</p>
    <div class="owner"><div class="avatar">MO</div><div><b>{FIRMA['inhaber']}</b><br><span style="color:var(--muted)">Inhaber &amp; Ihr persönlicher Ansprechpartner</span></div></div>
  </div>
  <div class="values">
    <div class="reveal"><b>Blitzschnell</b><p>Per Telefon und WhatsApp erreichbar – Rückmeldung innerhalb von 24 Stunden.</p></div>
    <div class="reveal"><b>Persönlich</b><p>Kein Callcenter. Sie sprechen immer direkt mit dem Inhaber.</p></div>
    <div class="reveal"><b>Proaktiv</b><p>Gebäudekontrolle mit Fotoprotokoll bei jedem Auftrag – wir melden Probleme, bevor sie teuer werden.</p></div>
    <div class="reveal"><b>Transparent</b><p>Klare Preise, schriftliches Angebot, keine versteckten Kosten.</p></div>
  </div>
</div></section>

<section class="section soft" id="faq"><div class="container">
  <div class="section-head center"><span class="eyebrow">Häufige Fragen</span><h2>Gut zu wissen</h2></div>
  {faq_html(FAQ)}
</div></section>

{'<section class="section article-list"><div class="container"><div class="section-head"><span class="eyebrow">Ratgeber</span><h2>Wissen für Vermieter &amp; Verwalter</h2></div><div class="grid grid-3">' + neueste + '</div></div></section>' if artikel else ''}

<section class="section dark" id="kontakt"><div class="container contact">
  <div>
    <span class="eyebrow">Kontakt &amp; Anfrage</span><h2>Kostenlose Besichtigung anfragen</h2>
    <p class="lead">Wir besichtigen Ihr Objekt unverbindlich und erstellen ein individuelles Angebot – komplett kostenlos.</p>
    <ul class="contact-list">
      <li><span class="icon">{icon('phone')}</span><div><small>Telefon</small><a href="tel:{FIRMA['tel_link']}">{FIRMA['tel']}</a></div></li>
      <li><span class="icon" style="color:#25d366">{WA_SVG}</span><div><small>WhatsApp</small><a href="{wa()}" target="_blank" rel="noopener">{FIRMA['tel']}</a></div></li>
      <li><span class="icon">{icon('mail')}</span><div><small>E-Mail</small><a href="mailto:{FIRMA['mail']}">{FIRMA['mail']}</a></div></li>
      <li><span class="icon">{icon('pin')}</span><div><small>Adresse</small><span class="v">{FIRMA['strasse']}, {FIRMA['plz']} {FIRMA['ort']}</span></div></li>
      <li><span class="icon">{icon('clock')}</span><div><small>Erreichbarkeit</small><span class="v">{FIRMA['zeiten']}</span></div></li>
    </ul>
  </div>
  <form class="form" id="anfrage">
    <h3>Ihre Anfrage</h3>
    <div class="row">
      <div class="field"><label for="f-name">Name *</label><input id="f-name" name="name" autocomplete="name" required></div>
      <div class="field"><label for="f-firma">Firma / Verwaltung</label><input id="f-firma" name="firma" autocomplete="organization"></div>
    </div>
    <div class="row">
      <div class="field"><label for="f-tel">Telefon *</label><input id="f-tel" name="telefon" type="tel" autocomplete="tel" required></div>
      <div class="field"><label for="f-ort">Objekt / Ort</label><input id="f-ort" name="ort" placeholder="z. B. Gütersloh, 12 Einheiten"></div>
    </div>
    <div class="field"><label for="f-leistung">Leistung</label><select id="f-leistung" name="leistung">
      <option>Komplette Objektbetreuung</option>{''.join(f'<option>{l["name"]}</option>' for l in LEISTUNGEN if l['slug'])}<option>Sonstiges</option></select></div>
    <div class="field"><label for="f-msg">Nachricht</label><textarea id="f-msg" name="nachricht" rows="4" placeholder="Was dürfen wir für Sie tun?"></textarea></div>
    <div class="btn-row">
      <button class="btn btn-wa" type="submit" value="wa">{WA_SVG} Per WhatsApp senden</button>
      <button class="btn btn-dark" type="submit" value="mail">{icon('mail')} Per E-Mail senden</button>
    </div>
    <div class="anfrage-hilfe" id="anfrage-hilfe" hidden role="status">
      <b>Hat sich kein E-Mail-Programm geöffnet?</b> Kein Problem – so erreicht uns Ihre Anfrage trotzdem:
      <div class="btn-row"><a class="btn btn-wa" id="hilfe-wa" href="{wa()}" target="_blank" rel="noopener">{WA_SVG} Per WhatsApp senden</a>
      <a class="btn btn-dark" href="tel:{FIRMA['tel_link']}">{icon('phone')} {FIRMA['tel']}</a>
      <button class="btn btn-ghost" type="button" id="hilfe-kopieren">Text kopieren</button></div>
      <span>Kopierten Text einfach in eine E-Mail an <a href="mailto:{FIRMA['mail']}">{FIRMA['mail']}</a> einfügen.</span>
    </div>
    <small>Ihre Angaben werden nicht auf dieser Webseite gespeichert, sondern öffnen eine fertige Nachricht in WhatsApp oder Ihrem E-Mail-Programm. Mehr in der <a href="datenschutz.html">Datenschutzerklärung</a>.</small>
  </form>
</div></section>
"""
    return page("index.html", "Hausmeisterservice Gütersloh | Hausmeister Helden",
                "Hausmeister Helden – Hausmeisterservice in Gütersloh & Umgebung: Treppenhausreinigung, Winterdienst, Gartenpflege, Kleinreparaturen. Rückmeldung innerhalb von 24 Stunden, Besichtigung kostenlos.",
                body, [schema_business(), schema_faq(FAQ)], nav_home=True)


# ---------------------------------------------------------------- Leistungsseiten
def leistungsseite(l):
    umfang = "".join(f"<li>{e(x)}</li>" for x in l["umfang"])
    ratgeber = ("<h2>Mehr zum Thema</h2><ul>" + "".join(f'<li><a href="{h}">{e(t)}</a></li>' for h, t in l["ratgeber"]) + "</ul>") if l.get("ratgeber") else ""
    andere = "".join(f'<li><a href="{x["slug"]}.html">{x["name"]} in Gütersloh</a></li>' for x in LEISTUNGEN if x["slug"] and x is not l)
    body = f"""
<section class="page-hero"><div class="container">
  <div class="crumbs"><a href="index.html">Start</a> / <a href="index.html#leistungen">Leistungen</a> / {l['name']}</div>
  <h1>{e(l['titel'])}</h1>
  <p class="lead">{e(l['kurz'])}</p>
  <div class="btn-row"><a class="btn btn-primary" href="index.html#kontakt">Kostenlos anfragen {icon('arrow')}</a>
  <a class="btn btn-ghost" style="color:#fff;border-color:#3a423c" href="{wa('Hallo Hausmeister Helden, ich interessiere mich für ' + l['name'] + '.')}" target="_blank" rel="noopener">{WA_SVG} WhatsApp</a></div>
</div></section>
<section class="section"><div class="container with-aside">
  <div class="prose">
    <p class="lead">{e(l['intro'])}</p>
    <h2>Unsere Leistungen</h2>
    <ul class="checklist">{umfang}</ul>
    <h2>Für wen?</h2>
    <p>{e(l['fuer'])}</p>
    <h2>Preis</h2>
    <p><strong>{l['preis']} {l['einheit']}</strong></p>
    <p>{e(l.get('preisdetail', ''))}</p>
    <p><strong>Für Privatkunden (inkl. 19 % MwSt.):</strong> {e(l.get('brutto_detail', ''))}</p>
    <p>Preise netto zzgl. 19 % MwSt., für Privatkunden inkl. MwSt. wie oben angegeben. Das genaue Festpreis-Angebot erstellen wir nach einer kostenlosen Besichtigung. Eine Gebäudekontrolle mit Fotoprotokoll ist bei jedem Auftrag inklusive.</p>
    <h2>Häufige Fragen</h2>
    {faq_html(l['faq'])}
    {ratgeber}<h2>Weitere Leistungen</h2>
    <ul>{andere}</ul>
  </div>
  <aside class="aside-card">
    <div class="icon" style="background:rgba(124,204,19,.14);color:#7ccc13">{icon(l['icon'])}</div>
    <h3>{l['name']}</h3>
    <p><b style="color:#fff;font-size:1.4rem">{l['preis']}</b> {l['einheit']}<br><small>{l.get('brutto', '')}</small></p>
    <ul class="checklist" style="margin:16px 0 24px">
      <li>Rückmeldung innerhalb von 24 Stunden</li><li>Besichtigung kostenlos</li><li>Gebäudekontrolle mit Fotoprotokoll inklusive</li></ul>
    <a class="btn btn-primary" style="width:100%" href="tel:{FIRMA['tel_link']}">{icon('phone')} {FIRMA['tel']}</a>
  </aside>
</div></section>"""
    schema = [schema_business(), schema_faq(l["faq"]),
              {"@context": "https://schema.org", "@type": "Service", "name": l["titel"], "serviceType": l["name"],
               "provider": {"@id": FIRMA["url"] + "/#firma"}, "areaServed": ORTE, "description": l["intro"]}]
    return page(l["slug"] + ".html", f"{l['titel']} | Hausmeister Helden",
                f"{l['titel']}: {l['kurz']} {l['preis']} {l['einheit']}. Jetzt kostenlos anfragen.", body, schema)


def verwaltungsseite():
    body = f"""
<section class="page-hero"><div class="container">
  <div class="crumbs"><a href="index.html">Start</a> / Für Hausverwaltungen</div>
  <h1>Hausmeisterservice für Hausverwaltungen in Gütersloh</h1>
  <p class="lead">Sie verwalten. Wir halten Ihre Objekte in Schuss – zuverlässig, dokumentiert und mit einem Ansprechpartner für alle Liegenschaften.</p>
  <div class="btn-row"><a class="btn btn-primary" href="index.html#kontakt">Objektbesichtigung vereinbaren {icon('arrow')}</a></div>
</div></section>
<section class="section"><div class="container">
  <div class="note" style="margin:0 0 32px">{icon('reinigung')} <span><b>Kennenlern-Angebot:</b> {PROBEREINIGUNG}</span></div>
  <div class="section-head"><span class="eyebrow">Ihr Vorteil</span><h2>Was Verwaltungen an uns schätzen</h2></div>
  <div class="grid grid-3">
    <article class="card reveal"><div class="icon">{icon('user')}</div><h3>Ein Ansprechpartner</h3><p>Inhaber {FIRMA['inhaber']} ist direkt für Sie da – für alle Objekte, ohne Weiterleitung.</p></article>
    <article class="card reveal"><div class="icon">{icon('kontrolle')}</div><h3>Gebäudekontrolle mit Fotoprotokoll</h3><p>Inklusive bei jedem Auftrag (z. B. Treppenhaus, Winterdienst, Garten, Mülltonnen, Reparaturen) – ideal für Eigentümer und Beirat. Nur Kontrolle ohne weiteren Auftrag: Preis auf Anfrage.</p></article>
    <article class="card reveal"><div class="icon">{icon('bolt')}</div><h3>Schnelle Reaktion</h3><p>Rückmeldung innerhalb von 24 Stunden, erreichbar {FIRMA['zeiten']}.</p></article>
    <article class="card reveal"><div class="icon">{icon('shield')}</div><h3>Winterdienst mit Nachweis</h3><p>Jeder Einsatz dokumentiert – für Ihre Verkehrssicherungspflicht.</p></article>
    <article class="card reveal"><div class="icon">{icon('euro')}</div><h3>Planbare Kosten</h3><p>Fester Monatspreis nach Aufwand, getrennt nach Betriebskostenarten – direkt umlegbar.</p></article>
    <article class="card reveal"><div class="icon">{icon('reinigung')}</div><h3>Alles aus einer Hand</h3><p>Reinigung, Winterdienst, Garten, Tonnen und Reparaturen – ein Vertrag statt fünf.</p></article>
  </div>
</div></section>
<section class="section soft"><div class="container">
  <div class="section-head"><span class="eyebrow">Leistungen</span><h2>Unser Leistungsangebot</h2></div>
  <div class="grid grid-3">{leistung_cards()}</div>
</div></section>
<section class="section"><div class="container">
  <div class="section-head center"><span class="eyebrow">Häufige Fragen</span><h2>Fragen von Verwaltungen</h2></div>
  {faq_html(FAQ[:4])}
</div></section>"""
    return page("hausverwaltungen.html", "Hausmeisterservice für Hausverwaltungen in Gütersloh | Hausmeister Helden",
                "Hausmeisterservice für Hausverwaltungen und WEGs in Gütersloh: ein Ansprechpartner, Gebäudekontrolle mit Fotoprotokoll bei jedem Auftrag inklusive, Winterdienst mit Einsatzprotokoll, Rückmeldung in 24 Stunden.",
                body, [schema_business(), schema_faq(FAQ[:4])])


# ---------------------------------------------------------------- Ratgeber
def md(text):
    """Sehr kleiner Markdown-Konverter: #/##/###, Absätze, - Listen, **fett**, [Link](url)."""
    def inline(s):
        s = e(s)
        s = re.sub(r"\*\*(.+?)\*\*", r"<strong>\1</strong>", s)
        s = re.sub(r"\[(.+?)\]\((.+?)\)", r'<a href="\2">\1</a>', s)
        return s
    out, liste, para = [], False, []

    def flush():
        nonlocal para
        if para:
            out.append("<p>" + inline(" ".join(para)) + "</p>")
            para = []
    for line in text.splitlines():
        s = line.strip()
        if s.startswith("- "):
            flush()
            if not liste:
                out.append("<ul>"); liste = True
            out.append("<li>" + inline(s[2:]) + "</li>"); continue
        if liste:
            out.append("</ul>"); liste = False
        if not s:
            flush(); continue
        m = re.match(r"(#{2,3}) (.+)", s)
        if m:
            flush(); lvl = len(m.group(1)); out.append(f"<h{lvl}>{inline(m.group(2))}</h{lvl}>"); continue
        para.append(s)
    flush()
    if liste:
        out.append("</ul>")
    return "\n".join(out)


def fmt_datum(d):
    y, m, t = d.split("-")
    return f"{int(t)}.{int(m)}.{y}"


def lade_artikel():
    arts = []
    for f in sorted((ROOT / "inhalte" / "ratgeber").glob("*.md")):
        raw = f.read_text(encoding="utf-8")
        meta, _, inhalt = raw.partition("\n---\n")
        kv = dict(line.split(":", 1) for line in meta.strip("-\n").splitlines() if ":" in line)
        kv = {k.strip(): v.strip() for k, v in kv.items()}
        arts.append({"titel": kv["titel"], "beschreibung": kv["beschreibung"], "datum": kv["datum"],
                     "datei": "ratgeber-" + f.stem + ".html", "html": md(inhalt)})
    return sorted(arts, key=lambda a: a["datum"], reverse=True)


def artikelseite(a):
    body = f"""
<section class="page-hero"><div class="container">
  <div class="crumbs"><a href="index.html">Start</a> / <a href="ratgeber.html">Ratgeber</a></div>
  <h1>{e(a['titel'])}</h1><p class="lead">{e(a['beschreibung'])}</p>
  <p style="color:#98a29a;font-size:.9rem">{fmt_datum(a['datum'])} · von {FIRMA['inhaber']}, {FIRMA['name']}</p>
</div></section>
<section class="section"><div class="container with-aside">
  <article class="prose">{a['html']}
  <p style="margin-top:2em;font-size:.9rem;color:var(--muted)">Hinweis: Dieser Beitrag ersetzt keine Rechtsberatung.</p></article>
  <aside class="aside-card"><h3>Lieber abgeben?</h3><p>Wir übernehmen das für Sie – in Gütersloh &amp; Umgebung.</p>
  <a class="btn btn-primary" style="width:100%" href="index.html#kontakt">Kostenlos anfragen</a></aside>
</div></section>"""
    schema = [{"@context": "https://schema.org", "@type": "Article", "headline": a["titel"], "description": a["beschreibung"],
               "datePublished": a["datum"], "author": {"@type": "Person", "name": FIRMA["inhaber"]},
               "publisher": {"@id": FIRMA["url"] + "/#firma"}}]
    return page(a["datei"], f"{a['titel']} | Hausmeister Helden", a["beschreibung"], body, schema)


def ratgeberliste(arts):
    cards = "".join(f'<article class="card reveal"><time datetime="{a["datum"]}">{fmt_datum(a["datum"])}</time><h3>{e(a["titel"])}</h3><p>{e(a["beschreibung"])}</p><div class="price"><a class="more" href="{a["datei"]}">Weiterlesen →</a></div></article>' for a in arts)
    body = f"""
<section class="page-hero"><div class="container"><div class="crumbs"><a href="index.html">Start</a> / Ratgeber</div>
<h1>Ratgeber für Vermieter &amp; Verwalter</h1><p class="lead">Praxiswissen rund um Hausmeisterservice, Winterdienst, Reinigung und Pflege von Immobilien in Gütersloh.</p></div></section>
<section class="section article-list"><div class="container"><div class="grid grid-3">{cards or '<p>Bald gibt es hier die ersten Beiträge.</p>'}</div></div></section>"""
    return page("ratgeber.html", "Ratgeber für Vermieter & Hausverwaltungen | Hausmeister Helden",
                "Tipps zu Winterdienst, Treppenhausreinigung, Gartenpflege und Objektbetreuung – vom Hausmeisterservice aus Gütersloh.", body)


# ---------------------------------------------------------------- Karriere
# Texte aus den freigegebenen Anzeigen in personal/stellen/ (Inhaber 02.12.2026 „Stellen freigeben“), jeweils Langfassung:
# aushilfe-minijob.md, hausmeister-teilzeit.md, allrounder-aushilfe-teilzeit-vollzeit.md, vertrieb-kundenbetreuung.md.
# Entscheidung Inhaber 03.12.2026: gewerbliche Stellen 15–20 €/h je nach Erfahrung; Aushilfe nur Treppenhausreinigung (kein Winterdienst);
# Hausmeister und Allrounder Gleitzeit/flexibel, nur im Winter Bereitschaft für den Winterdienst.
# Nur Inhalte OHNE [OFFEN]. Vertrieb Grundgehalt
# plus Provision ohne Beträge. Winterdienst „werktags bis 7 Uhr“ laut Profil. NICHT eintragen, solange [OFFEN]:
# Wochenstunden, Uhrzeiten, Arbeitskleidung/Werkzeug/Fahrzeug/Diensthandy, bezahlte Einarbeitung/Probearbeit, Zuschläge,
# Befristung, Urlaubstage, Provisionshöhe.
# Ist eine Stelle besetzt: aus STELLEN entfernen. Ist die Liste leer, erscheint der Hinweis auf Initiativbewerbungen.
LOHN_GEWERBLICH = "15–20 € pro Stunde, je nach Erfahrung"
GLEITZEIT = "Gleitzeit: Ihre Arbeitszeiten sind flexibel – wann Sie Ihre Einsätze erledigen, stimmen wir gemeinsam ab"
WINTER_BEREITSCHAFT = ("Nur im Winter: Bereitschaft für den Winterdienst. Wir haben unseren Kunden zugesagt, dass die Wege werktags "
                       "bis 7 Uhr geräumt und gestreut sind – bei Schnee oder Glätte sind Sie deshalb früh morgens unterwegs")
WINTER_WETTER = ("Winterdienst richtet sich nach dem Wetter: Einsätze kommen oft kurzfristig und können auch am Wochenende "
                 "oder an Feiertagen anfallen")
STELLEN = [
    {
        "titel": "Aushilfe Treppenhausreinigung (m/w/d)", "art": "Minijob", "anzahl": "2 Stellen",
        "ort": "Gütersloh &amp; Umgebung", "lohn": "15–20 €/Std.", "icon": "reinigung",
        "kurz": "Treppenhäuser, Flure und Gemeinschaftsräume in Mehrfamilienhäusern reinigen – im Minijob mit flexiblen Arbeitszeiten. Kein Winterdienst.",
        "aufgaben": ["Treppenhäuser, Flure und Gemeinschaftsräume reinigen (fegen, wischen, Geländer, Fenster im Treppenhaus)",
                     "Eingangsbereiche, Haustüren und Briefkastenanlagen sauber halten",
                     "Kurze Rückmeldung per Foto, wenn Ihnen in einem Objekt etwas auffällt (Defekt, Schaden)"],
        "zeiten": [GLEITZEIT,
                   "Kein Winterdienst: Bei dieser Stelle räumen und streuen Sie nicht",
                   "Ihre Stunden planen wir im Rahmen der Minijob-Grenze"],
        "profil": ["Zuverlässigkeit und Pünktlichkeit – unsere Kunden verlassen sich darauf, dass die Treppenhäuser sauber sind",
                   "Sorgfältiges Arbeiten – Erfahrung in der Reinigung ist hilfreich, aber keine Voraussetzung, wir arbeiten Sie ein",
                   "Deutschkenntnisse, die für kurze Absprachen mit uns und mit Bewohnern ausreichen",
                   "Ein Smartphone für Einsatzplan und Zeiterfassung"],
        "bieten": ["Stundenlohn: " + LOHN_GEWERBLICH,
                   "Minijob bis zur gesetzlichen Verdienstgrenze (2026: 603 € im Monat, ab 01.01.2027 steigt sie mit dem Mindestlohn)",
                   "Gleitzeit und flexible Arbeitszeiten, Einsätze planbar über unseren Einsatzplan",
                   "Einarbeitung: Die ersten Einsätze machen wir gemeinsam",
                   "Schutzausrüstung für die Arbeit (z. B. Handschuhe) stellen wir, ebenso Reinigungsmittel und Geräte",
                   "Bezahlter Urlaub und Lohnfortzahlung im Krankheitsfall – gesetzlich, auch im Minijob",
                   "Ein fester Ansprechpartner: der Inhaber persönlich"],
        "frage": "wann Sie arbeiten können und ob Sie schon Erfahrung in der Reinigung haben",
    },
    {
        "titel": "Hausmeister/Hausmeisterin (m/w/d)", "art": "Teilzeit", "anzahl": "1 Stelle",
        "ort": "Gütersloh &amp; Umgebung", "lohn": "15–20 €/Std.", "icon": "reparatur",
        "kurz": "Winterdienst, Kleinreparaturen, Objektkontrollen mit Fotoprotokoll und Gartenpflege – Ansprechpartner/in vor Ort für Bewohner und Hausverwaltungen.",
        "aufgaben": ["Nur im Winter (November bis März): Räumen und Streuen von Gehwegen und Zugängen mit Einsatzprotokoll, Kontrolle der Streugutvorräte",
                     "Kleinreparaturen: Türen und Schlösser einstellen, Leuchtmittel tauschen, kleine Defekte beheben",
                     "Regelmäßige Objektkontrollen mit Fotoprotokoll (per App)",
                     "Gartenpflege: Rasen mähen, Hecken schneiden, Laub entfernen",
                     "Mülltonnen-Service und Müllplätze sauber halten",
                     "Mithilfe bei der Treppenhausreinigung, z. B. bei Urlaub oder Krankheit im Team",
                     "Ansprechpartner/in vor Ort für Bewohner und Hausverwaltungen bei kleinen Anliegen"],
        "zeiten": [GLEITZEIT, WINTER_BEREITSCHAFT, WINTER_WETTER,
                   "Im Sommer verschiebt sich der Schwerpunkt auf Garten und Außenanlagen"],
        "profil": ["Handwerkliches Geschick und Erfahrung mit Werkzeug – eine handwerkliche Ausbildung ist willkommen, aber keine Bedingung",
                   "Selbstständige, zuverlässige Arbeitsweise und ein Blick für Ordnung",
                   "Freundlicher Umgang mit Bewohnern und Kunden; Deutschkenntnisse, mit denen Sie Absprachen treffen und kurze Protokolle schreiben können",
                   "Bereitschaft zu körperlicher Arbeit draußen und im Winter zu frühen Einsätzen im Winterdienst",
                   "Umgang mit dem Smartphone (Einsatzplanung, Fotoprotokolle)"],
        "bieten": ["Stundenlohn: " + LOHN_GEWERBLICH,
                   "Schutzausrüstung für die Arbeit (z. B. Warnweste, Handschuhe, Gehörschutz für Gartengeräte) stellen wir",
                   "Gleitzeit und flexible Arbeitszeiten",
                   "Einarbeitung durch den Inhaber, kurze Wege, fester Ansprechpartner",
                   "Abwechslungsreiche Arbeit drinnen und draußen"],
        "frage": "welche Erfahrung Sie mitbringen und ab wann Sie anfangen können",
    },
    {
        "titel": "Allrounder (m/w/d) für Hausmeisterservice", "art": "Minijob, Teilzeit oder Vollzeit", "anzahl": "",
        "ort": "Gütersloh &amp; Umgebung (ca. 25 km)", "lohn": "15–20 €/Std.", "icon": "garten",
        "kurz": "Treppenhaus, Garten, Mülltonnen, kleine Reparaturen und kleine Ausbesserungsarbeiten, im Winter Winterdienst – im Minijob, in Teilzeit oder in Vollzeit, mit flexiblen Arbeitszeiten.",
        "aufgaben": ["Nur im Winter (November bis März): Gehwege, Hauszugänge und Wege zu den Mülltonnen räumen und streuen, den Einsatz kurz im Protokoll festhalten",
                     "Treppenhausreinigung: Treppenhäuser, Flure und Gemeinschaftsbereiche reinigen",
                     "Außenanlagen und Garten: Rasen mähen, Hecken schneiden, Laub entfernen, Wege kehren",
                     "Mülltonnen-Service: Tonnen an Abfuhrtagen raus- und reinstellen, Müllplätze sauber halten",
                     "Kleine Reparaturen und kleine Ausbesserungsarbeiten: z. B. Türen einstellen, Leuchtmittel tauschen, kleine Defekte beheben",
                     "Gebäudekontrollen mit Fotoprotokoll: Bei den Einsätzen achten Sie darauf, ob etwas defekt ist, und melden es mit Foto über das Smartphone",
                     "Welche Aufgaben Sie übernehmen, richtet sich nach dem Modell und Ihren Stärken – nicht jede Person muss alles können"],
        "zeiten": [GLEITZEIT, WINTER_BEREITSCHAFT, WINTER_WETTER,
                   "Wie viele Stunden Sie arbeiten, sprechen wir je nach Modell ab (Minijob, Teilzeit oder Vollzeit)"],
        "profil": ["Zuverlässigkeit und Pünktlichkeit, denn unsere Kunden verlassen sich darauf, dass die Wege frei und die Treppenhäuser sauber sind",
                   "Bereitschaft, draußen bei jedem Wetter körperlich zu arbeiten, im Winter auch früh morgens",
                   "So viel Deutsch, dass Sie Absprachen mit uns und mit Kunden bzw. Bewohnern treffen können",
                   "Handwerkliches Geschick ist von Vorteil, aber keine Voraussetzung – wir arbeiten Sie ein",
                   "Führerschein Klasse B ist von Vorteil",
                   "Sie sollten die Einsatzorte in Gütersloh und Umgebung auch früh morgens erreichen können",
                   "Ein Smartphone für Einsatzplan, Zeiterfassung und Fotoprotokolle"],
        "bieten": ["Stundenlohn: " + LOHN_GEWERBLICH,
                   "Minijob, Teilzeit oder Vollzeit, Stunden nach Absprache, Gleitzeit und flexible Arbeitszeiten",
                   "Einarbeitung durch den Inhaber: Die ersten Einsätze machen wir gemeinsam",
                   "Schutzausrüstung für die Arbeit (z. B. Warnweste, Handschuhe) stellen wir",
                   "Bezahlter Urlaub und Lohnfortzahlung bei Krankheit nach den gesetzlichen Regeln, auch im Minijob",
                   "Der Inhaber ist Ihr fester Ansprechpartner, ohne lange Dienstwege"],
        "hinweis": "Im Minijob dürfen Sie 2026 höchstens 603 € im Monat verdienen. Bei 15 € pro Stunde sind das ungefähr 40 Stunden im Monat. Am 01.01.2027 steigt die Grenze mit dem Mindestlohn – Ihre Stunden planen wir dann entsprechend neu.",
        "frage": "welches Modell Sie möchten (Minijob, Teilzeit oder Vollzeit), ab wann Sie anfangen können, ob Sie im Winter früh morgens arbeiten können und ob Sie schon Erfahrung haben",
    },
    {
        "titel": "Mitarbeiter (m/w/d) Vertrieb & Kundenbetreuung", "art": "Minijob, Teilzeit oder Vollzeit", "anzahl": "1 Stelle",
        "ort": "Vor Ort in Gütersloh", "lohn": "Grundgehalt + Provision", "icon": "phone",
        "kurz": "Hausverwaltungen, Eigentümergemeinschaften, Vermieter und Gewerbe anrufen, Besichtigungen vereinbaren, Angebote erstellen, Verträge abschließen und Kundenanfragen beantworten.",
        "aufgaben": ["Telefonisch nachfassen: Sie rufen Hausverwaltungen, Wohnungseigentümergemeinschaften, Vermieter und Gewerbebetriebe an, die wir angeschrieben haben, z. B. zu unserem Kennenlern-Angebot",
                     "Termine vereinbaren: Sie stimmen Besichtigungstermine für Objekte ab und tragen sie in den Kalender ein",
                     "Angebote erstellen und Verträge abschließen: Sie erstellen Angebote nach unserer Preisliste und schließen Verträge selbstständig ab. Bei offenen Angeboten fragen Sie nach, wie es weitergeht",
                     "Kundenanfragen beantworten: per Telefon, WhatsApp und E-Mail, freundlich und zügig",
                     "Kundendaten pflegen: Gesprächsergebnisse, Termine und Kontaktdaten in unserem Verwaltungsportal festhalten",
                     "Je nach Interesse: unsere Beiträge in den sozialen Medien in Absprache mit dem Inhaber mit betreuen",
                     "Sie arbeiten eng mit dem Inhaber zusammen. Preise nennen Sie nach unserer Preisliste; Abweichungen davon, zum Beispiel Rabatte, stimmen Sie mit dem Inhaber ab"],
        "zeiten_titel": "Arbeitszeiten",
        "zeiten": ["Minijob, Teilzeit oder Vollzeit: Wie viele Stunden Sie arbeiten, sprechen wir gemeinsam ab",
                   "Hausverwaltungen und Gewerbekunden erreicht man vor allem werktags zu Bürozeiten. Ein Teil der Arbeitszeit sollte deshalb werktags tagsüber liegen"],
        "profil": ["Gutes Deutsch in Wort und Schrift, denn Sie telefonieren und schreiben mit Kunden",
                   "Freundliches und sicheres Auftreten am Telefon",
                   "Organisationstalent: Sie behalten Termine, Rückrufe und offene Angebote im Blick",
                   "Sicherer Umgang mit Smartphone und PC (E-Mail, WhatsApp, Kalender, Web-Anwendungen)",
                   "Erfahrung im Vertrieb, in der Kundenbetreuung oder im Immobilienbereich ist von Vorteil, aber keine Voraussetzung"],
        "bieten": ["Grundgehalt plus Provision für jeden gewonnenen Auftrag",
                   "Fester Arbeitsort vor Ort in Gütersloh",
                   "Minijob, Teilzeit oder Vollzeit, Stunden nach Absprache",
                   "Einarbeitung durch den Inhaber",
                   "Der Inhaber ist Ihr fester Ansprechpartner, ohne lange Dienstwege",
                   "Bezahlter Urlaub und Lohnfortzahlung bei Krankheit nach den gesetzlichen Regeln, auch im Minijob"],
        "hinweis": "Im Minijob dürfen Sie 2026 höchstens 603 € im Monat verdienen. Am 01.01.2027 steigt die Grenze mit dem Mindestlohn. Die Provision zählt dabei zum Verdienst dazu.",
        "frage": "welches Modell Sie möchten (Minijob, Teilzeit oder Vollzeit), ab wann Sie anfangen können und welche Erfahrung Sie mitbringen",
    },
]


def karriereseite():
    from urllib.parse import quote
    wa_job = wa("Hallo Hausmeister Helden, ich interessiere mich für eine Stelle bei Ihnen.")
    def liste(xs):
        return '<ul class="checklist">' + "".join(f"<li>{e(x)}</li>" for x in xs) + "</ul>"
    def pills(st):
        xs = [st['art'], st.get('anzahl'), st['ort'], st['lohn']]
        return " ".join(f'<span class="pill">{x}</span>' for x in xs if x)
    stellen = "".join(f"""<article class="card job">
  <div class="icon">{icon(st.get('icon', 'user'))}</div>
  <h3>{e(st['titel'])}</h3>
  <p class="job-meta">{pills(st)}</p>
  <p>{e(st['kurz'])}</p>
  <div class="faq"><details><summary>Mehr erfahren: Aufgaben, Arbeitszeiten, Lohn</summary>
    <h4>Ihre Aufgaben</h4>{liste(st['aufgaben'])}
    <h4>{st.get('zeiten_titel', 'Arbeitszeiten – ehrlich gesagt')}</h4>{liste(st['zeiten'])}
    <h4>Was Sie mitbringen</h4>{liste(st['profil'])}
    <h4>Was wir bieten</h4>{liste(st['bieten'])}
    {f"<h4>Hinweis zum Minijob</h4><p>{e(st['hinweis'])}</p>" if st.get('hinweis') else ""}
    <h4>So bewerben Sie sich</h4>
    <p>Ein Anschreiben brauchen Sie nicht. Eine kurze Nachricht reicht: Schreiben Sie uns, {e(st['frage'])}.</p>
    <ul class="checklist"><li>WhatsApp: <a href="{wa('Hallo Hausmeister Helden, ich interessiere mich für die Stelle: ' + st['titel'] + ' (' + st['art'] + ').')}" target="_blank" rel="noopener">{FIRMA['tel']}</a></li>
      <li>Telefon: <a href="tel:{FIRMA['tel_link']}">{FIRMA['tel']}</a> ({FIRMA['zeiten']})</li>
      <li>E-Mail: <a href="mailto:{FIRMA['mail']}?subject={quote('Bewerbung: ' + st['titel'])}">{FIRMA['mail']}</a></li></ul>
    <p>Unterlagen wie einen Lebenslauf senden Sie bitte per E-Mail und nicht per WhatsApp. Zeugnisse und Foto brauchen wir nicht. Hinweise zum Datenschutz: <a href="datenschutz.html#bewerbung">Datenschutzerklärung, Abschnitt Bewerbungen</a>.</p>
  </details></div>
  <div class="btn-row"><a class="btn btn-wa" href="{wa('Hallo Hausmeister Helden, ich interessiere mich für die Stelle: ' + st['titel'] + ' (' + st['art'] + ').')}" target="_blank" rel="noopener">{WA_SVG} Per WhatsApp melden</a></div>
</article>""" for st in STELLEN) or '<p class="lead">Derzeit keine offenen Stellen – Initiativbewerbungen sind trotzdem willkommen.</p>'
    knoepfe = f"""<div class="btn-row">
    <a class="btn btn-wa" href="{wa_job}" target="_blank" rel="noopener">{WA_SVG} Per WhatsApp melden</a>
    <a class="btn btn-primary" href="mailto:{FIRMA['mail']}?subject=Bewerbung">{icon('mail')} Per E-Mail bewerben</a>
    <a class="btn btn-ghost" style="color:#fff;border-color:#3a423c" href="tel:{FIRMA['tel_link']}">{icon('phone')} {FIRMA['tel']}</a></div>"""
    body = f"""
<section class="page-hero"><div class="container">
  <div class="crumbs"><a href="index.html">Start</a> / Jobs &amp; Karriere</div>
  <h1>Jobs in Gütersloh: Werden Sie ein Held</h1>
  <p class="lead">Wir suchen zuverlässige Leute in Gütersloh und Umgebung, die mit anpacken. Ob Minijob, Teilzeit oder Vollzeit, draußen im Objekt oder im Vertrieb am Telefon: Bei uns sehen Sie am Ende des Tages, was Sie geschafft haben.</p>
  {knoepfe}
</div></section>

<section class="section"><div class="container">
  <div class="section-head"><span class="eyebrow">Warum Hausmeister Helden?</span><h2>Ehrliche Arbeit, kurzer Draht</h2></div>
  <div class="grid grid-3">
    <article class="card"><div class="icon">{icon('user')}</div><h3>Kurzer Draht</h3><p>Inhaber {FIRMA['inhaber']} ist Ihr direkter Ansprechpartner – keine langen Dienstwege.</p></article>
    <article class="card"><div class="icon">{icon('shield')}</div><h3>Sicher arbeiten</h3><p>Schutzausrüstung wie Warnweste und Handschuhe stellen wir, ebenso Reinigungsmittel und – im Winterdienst – Streugut.</p></article>
    <article class="card"><div class="icon">{icon('clock')}</div><h3>Gleitzeit und flexible Arbeitszeiten</h3><p>Die regulären Einsätze stehen im Einsatzplan per App, wann Sie sie erledigen, stimmen wir flexibel ab. Nur im Winterdienst geht es je nach Wetter kurzfristig los.</p></article>
    <article class="card"><div class="icon">{icon('check')}</div><h3>Einarbeitung vor Ort</h3><p>Die ersten Einsätze machen wir gemeinsam – Quereinsteiger sind willkommen.</p></article>
    <article class="card"><div class="icon">{icon('euro')}</div><h3>Klare Bezahlung</h3><p>Im Objekt 15–20 € pro Stunde, je nach Erfahrung. Im Vertrieb Grundgehalt plus Provision für jeden gewonnenen Auftrag. Die Stunden sprechen wir gemeinsam ab.</p></article>
    <article class="card"><div class="icon">{icon('winter')}</div><h3>Ehrlich gesagt</h3><p>Als Hausmeister/in oder Allrounder heißt es im Winter bei Schnee und Glätte früh morgens raus: Werktags müssen die Wege bis 7 Uhr geräumt und gestreut sein, wetterabhängig wird auch am Wochenende und an Feiertagen gearbeitet. Die Aushilfe in der Treppenhausreinigung hat keinen Winterdienst. Dafür ist die Arbeit abwechslungsreich und an der frischen Luft.</p></article>
  </div>
</div></section>

<section class="section soft" id="stellen"><div class="container">
  <div class="section-head"><span class="eyebrow">Offene Stellen</span><h2>Wen wir suchen</h2></div>
  <div class="grid grid-2">{stellen}</div>
</div></section>

<section class="section"><div class="container">
  <div class="section-head center"><span class="eyebrow">Bewerbung</span><h2>So einfach bewerben Sie sich</h2></div>
  <div class="steps steps-3">
    <div class="step"><h3>Melden Sie sich</h3><p>Per WhatsApp, Telefon oder E-Mail. Ein Anschreiben brauchen Sie nicht – eine kurze Nachricht reicht.</p></div>
    <div class="step"><h3>Kennenlernen</h3><p>Ein kurzes Gespräch, in dem wir Aufgaben, Arbeitszeiten und Lohn offen besprechen.</p></div>
    <div class="step"><h3>Start</h3><p>Wir klären Vertrag und Anmeldung und legen gemeinsam los.</p></div>
  </div>
  <div class="note">{icon('phone')} WhatsApp und Telefon: {FIRMA['tel']} ({FIRMA['zeiten']}) · E-Mail: <a href="mailto:{FIRMA['mail']}?subject=Bewerbung">{FIRMA['mail']}</a> · Unterlagen wie einen Lebenslauf bitte per E-Mail, nicht per WhatsApp. Zeugnisse und Foto brauchen wir nicht.</div>
  <p style="margin-top:24px;color:var(--muted)">Wir freuen uns über alle Bewerbungen – unabhängig von Geschlecht, Alter, Herkunft, Religion, Behinderung oder sexueller Identität.</p>
  <p style="color:var(--muted);font-size:.92rem">Datenschutz: Wenn Sie sich bei uns bewerben, verarbeiten wir Ihre Angaben nur für das Bewerbungsverfahren und löschen sie spätestens sechs Monate nach dessen Abschluss. Bei Nachrichten per WhatsApp verarbeitet auch WhatsApp/Meta Daten. Wenn Sie das nicht möchten, melden Sie sich bitte per Telefon oder E-Mail. Mehr dazu in unserer <a href="datenschutz.html#bewerbung">Datenschutzerklärung</a>.</p>
</div></section>"""
    return page("karriere.html", "Jobs in Gütersloh: Hausmeister, Allrounder, Aushilfe & Vertrieb | Hausmeister Helden",
                "4 Jobs in Gütersloh: Aushilfe Treppenhausreinigung, Hausmeister/in, Allrounder (15–20 €/Std. je nach Erfahrung, Gleitzeit) und Vertrieb (Grundgehalt + Provision). Minijob, Teilzeit oder Vollzeit.",
                body)


# ---------------------------------------------------------------- Rechtliches
def impressum():
    body = f"""<section class="page-hero"><div class="container"><h1>Impressum</h1></div></section>
<section class="section"><div class="container prose">
<h2>Angaben gemäß § 5 DDG</h2>
<p>{FIRMA['name']}<br>Inhaber: {FIRMA['inhaber']}<br>{FIRMA['strasse']}<br>{FIRMA['plz']} {FIRMA['ort']}</p>
<h2>Kontakt</h2><p>Telefon: {FIRMA['tel']}<br>E-Mail: <a href="mailto:{FIRMA['mail']}">{FIRMA['mail']}</a></p>
<!-- Einzelunternehmen; USt-IdNr. ergänzen, falls vorhanden -->
<h2>Verantwortlich für den Inhalt</h2><p>{FIRMA['inhaber']}, Anschrift wie oben.</p>
<h2>Verbraucherstreitbeilegung</h2><p>Wir sind nicht bereit und nicht verpflichtet, an Streitbeilegungsverfahren vor einer Verbraucherschlichtungsstelle teilzunehmen.</p>
<h2>Haftung für Inhalte und Links</h2><p>Die Inhalte dieser Seite wurden mit größter Sorgfalt erstellt. Für die Richtigkeit, Vollständigkeit und Aktualität übernehmen wir keine Gewähr. Für Inhalte verlinkter externer Seiten sind ausschließlich deren Betreiber verantwortlich.</p>
</div></section>"""
    return page("impressum.html", "Impressum | Hausmeister Helden", "Impressum von Hausmeister Helden, Gütersloh.", body)


STATISTIK_VORAB = """<p>Diese Webseite setzt ohne Ihre Einwilligung <strong>keine Cookies</strong> und lädt <strong>keine Analyse- oder Werbetools</strong>. Schriften und Bilder werden zusammen mit der Webseite ausgeliefert. Nur wenn Sie im Hinweisfenster „Statistik erlauben“ wählen, wird die Besucherstatistik Microsoft Clarity geladen (siehe <a href="#statistik">Abschnitt 4a</a>). Ihre Auswahl speichern wir dafür im lokalen Speicher Ihres Browsers.</p>"""

STATISTIK_ABSCHNITT = """<h2 id="statistik">4a. Besucherstatistik mit Microsoft Clarity (nur mit Einwilligung)</h2>
<p>Wenn Sie einwilligen, nutzen wir Microsoft Clarity, einen Dienst der Microsoft Ireland Operations Limited, One Microsoft Place, South County Business Park, Leopardstown, Dublin 18, Irland. Clarity zeigt uns, wie unsere Webseite genutzt wird – z. B. welche Seiten aufgerufen werden, wie weit gescrollt wird, wohin geklickt wird und an welcher Stelle Besucher abbrechen. Dazu werden Nutzungsdaten (u. a. IP-Adresse, Gerät, Browser, Klicks, Mausbewegungen, Scrolltiefe, aufgerufene Seiten, Herkunftsseite) erfasst und Cookies gesetzt; Sitzungen können als Ablauf wiedergegeben werden. Eingaben in Formularfelder werden von Clarity standardmäßig ausgeblendet. Wir nutzen die Daten nur, um die Webseite zu verbessern.</p>
<p>Rechtsgrundlage ist Ihre Einwilligung (Art. 6 Abs. 1 lit. a DSGVO, § 25 Abs. 1 TDDDG). Ohne Einwilligung wird Clarity nicht geladen. Sie können die Einwilligung jederzeit mit Wirkung für die Zukunft über den Link „Statistik-Einstellungen“ unten auf jeder Seite widerrufen. Eine Übermittlung in die USA ist möglich; Microsoft ist nach dem EU-US Data Privacy Framework zertifiziert (Art. 45 DSGVO). Weitere Informationen: <a href="https://privacy.microsoft.com/de-de/privacystatement" rel="noopener">Datenschutzerklärung von Microsoft</a>.</p>"""


def datenschutz():
    body = f"""<section class="page-hero"><div class="container"><h1>Datenschutzerklärung</h1></div></section>
<section class="section"><div class="container prose">
<h2>1. Verantwortlicher</h2>
<p>{FIRMA['name']}, Inhaber {FIRMA['inhaber']}, {FIRMA['strasse']}, {FIRMA['plz']} {FIRMA['ort']}, Telefon {FIRMA['tel']}, E-Mail <a href="mailto:{FIRMA['mail']}">{FIRMA['mail']}</a>.</p>
<h2>2. Das Wichtigste vorab</h2>
{STATISTIK_VORAB if FIRMA["clarity_id"] else '<p>Diese Webseite setzt <strong>keine Cookies</strong>, verwendet <strong>keine Analyse- oder Werbetools</strong> und lädt <strong>keine Inhalte von Drittanbietern</strong> (Schriften und Bilder werden zusammen mit der Webseite ausgeliefert).</p>'}
<h2>3. Hosting und Server-Logfiles</h2>
<p>Die Webseite wird über GitHub Pages bereitgestellt, einen Dienst der GitHub B.V., Prins Bernhardplein 200, 1097 JB Amsterdam, Niederlande (ein Unternehmen der GitHub, Inc., USA). Beim Aufruf verarbeitet GitHub technisch notwendige Daten (z. B. IP-Adresse, Datum und Uhrzeit, aufgerufene Seite, Browser), um die Seite sicher und stabil auszuliefern (Art. 6 Abs. 1 lit. f DSGVO). Dabei ist eine Übermittlung in die USA möglich; GitHub, Inc. ist nach dem EU-US Data Privacy Framework zertifiziert (Art. 45 DSGVO). Weitere Informationen: <a href="https://docs.github.com/de/site-policy/privacy-policies/github-general-privacy-statement" rel="noopener">Datenschutzerklärung von GitHub</a>.</p>
<p>Unsere Domain und unsere E-Mail-Postfächer werden von der IONOS SE, Elgendorfer Str. 57, 56410 Montabaur, betrieben. Mit IONOS besteht ein Vertrag zur Auftragsverarbeitung.</p>
<h2>4. Kontaktaufnahme</h2>
<p>Wenn Sie uns per Telefon, E-Mail oder WhatsApp kontaktieren, verarbeiten wir Ihre Angaben zur Bearbeitung Ihrer Anfrage und für mögliche Anschlussfragen (Art. 6 Abs. 1 lit. b und f DSGVO). Das Anfrageformular speichert keine Daten auf dieser Webseite, sondern öffnet eine vorausgefüllte Nachricht in WhatsApp oder Ihrem E-Mail-Programm.</p>
<p><strong>WhatsApp:</strong> Wenn Sie uns über WhatsApp schreiben, werden Daten von WhatsApp Ireland Ltd. (Meta) verarbeitet; dabei ist eine Übermittlung in die USA möglich. Wenn Sie das nicht möchten, nutzen Sie bitte Telefon oder E-Mail.</p>
{STATISTIK_ABSCHNITT if FIRMA["clarity_id"] else ""}
<h2 id="bewerbung">5. Bewerbungen</h2>
<p>Wenn Sie sich bei uns bewerben (per Telefon, E-Mail, WhatsApp oder Post), verarbeiten wir Ihre Angaben ausschließlich für das Bewerbungsverfahren (Art. 6 Abs. 1 lit. b DSGVO, § 26 BDSG). Ihre Daten geben wir nicht an Dritte weiter; technische Dienstleister wie unser E-Mail-Anbieter IONOS verarbeiten sie nur in unserem Auftrag. Kommt kein Arbeitsverhältnis zustande, löschen wir Ihre Unterlagen spätestens sechs Monate nach Abschluss des Verfahrens. Für Bewerbungen per WhatsApp gilt zusätzlich der Hinweis unter Punkt 4.</p>
<h2>6. Speicherdauer</h2>
<p>Wir löschen Ihre Daten, sobald sie für den Zweck nicht mehr erforderlich sind und keine gesetzlichen Aufbewahrungspflichten (z. B. für Angebote und Rechnungen) entgegenstehen.</p>
<h2>7. Ihre Rechte</h2>
<p>Sie haben das Recht auf Auskunft, Berichtigung, Löschung, Einschränkung der Verarbeitung, Datenübertragbarkeit und Widerspruch (Art. 15–21 DSGVO) sowie das Recht auf Beschwerde bei einer Aufsichtsbehörde, z. B. der Landesbeauftragten für Datenschutz und Informationsfreiheit Nordrhein-Westfalen.</p>
<p>Stand: {HEUTE:%m/%Y}</p>
</div></section>"""
    return page("datenschutz.html", "Datenschutz | Hausmeister Helden", "Datenschutzerklärung von Hausmeister Helden, Gütersloh.", body)


def bewertungsseite():
    """Ziel der QR-Codes auf Karten/Rechnungen. Leitet direkt zu Google weiter (kein Vorfiltern nach Zufriedenheit)."""
    link = FIRMA["google_bewertung"]
    if link:
        inhalt = f"""<p class="lead">Danke, dass Sie sich einen Moment Zeit nehmen! Sie werden zu Google weitergeleitet.</p>
<a class="btn btn-primary" href="{e(link)}" rel="noopener">Jetzt bei Google bewerten {icon('arrow')}</a>"""
        kopf = f'<meta http-equiv="refresh" content="1;url={e(link)}">'
    else:
        inhalt = f"""<p class="lead">Danke, dass Sie uns bewerten möchten! Unser Google-Profil ist gerade im Aufbau – der Link folgt in Kürze.</p>
<p class="lead">Bis dahin freuen wir uns über Ihre Rückmeldung per WhatsApp oder E-Mail.</p>
<div class="btn-row"><a class="btn btn-wa" href="{wa('Hallo Hausmeister Helden, meine Rückmeldung zum Einsatz: ')}" target="_blank" rel="noopener">{WA_SVG} WhatsApp</a>
<a class="btn btn-ghost" style="color:#fff;border-color:#3a423c" href="mailto:{FIRMA['mail']}">{icon('mail')} E-Mail</a></div>"""
        kopf = ""
    body = f"""<section class="page-hero"><div class="container"><h1>Ihre Bewertung</h1>{inhalt}</div></section>"""
    html_seite = page("bewertung.html", "Bewertung | Hausmeister Helden", "Bewerten Sie Hausmeister Helden.", body)
    return html_seite.replace("<head>", "<head>\n" + kopf + '\n<meta name="robots" content="noindex">', 1)


def seite_404():
    body = f"""<section class="page-hero"><div class="container"><h1>Seite nicht gefunden</h1>
<p class="lead">Diese Seite gibt es nicht (mehr). Aber wir sind trotzdem für Sie da.</p>
<a class="btn btn-primary" href="index.html">Zur Startseite</a></div></section>"""
    return page("404.html", "Seite nicht gefunden | Hausmeister Helden", "Seite nicht gefunden.", body)


# ---------------------------------------------------------------- Build
def main():
    if OUT.exists():
        shutil.rmtree(OUT)
    OUT.mkdir()
    for sub in ("fonts", "img"):
        shutil.copytree(ROOT / "static" / sub, OUT / sub)
    for f in ("style.css", "app.js"):
        shutil.copy(ROOT / "static" / f, OUT / f)
    for f in (ROOT / "static").glob("google*.html"):  # Bestätigungsdatei Google Search Console
        shutil.copy(f, OUT / f.name)
    (OUT / "img" / "favicon.svg").write_text(
        '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 64 64"><rect width="64" height="64" rx="14" fill="#0d100e"/>'
        '<path d="M9 38L32 16l9 8v-7h7v13l7 8" fill="none" stroke="#7ccc13" stroke-width="6" stroke-linecap="round" stroke-linejoin="round"/>'
        '<g fill="#7ccc13"><rect x="25" y="33" width="6" height="6" rx="1"/><rect x="33" y="33" width="6" height="6" rx="1"/>'
        '<rect x="25" y="41" width="6" height="6" rx="1"/><rect x="33" y="41" width="6" height="6" rx="1"/></g></svg>', encoding="utf-8")

    arts = lade_artikel()
    seiten = {"index.html": startseite(arts), "hausverwaltungen.html": verwaltungsseite(),
              "ratgeber.html": ratgeberliste(arts), "impressum.html": impressum(),
              "datenschutz.html": datenschutz(), "404.html": seite_404(),
              "bewertung.html": bewertungsseite(), "karriere.html": karriereseite()}
    for l in LEISTUNGEN:
        if l["slug"]:
            seiten[l["slug"] + ".html"] = leistungsseite(l)
    for a in arts:
        seiten[a["datei"]] = artikelseite(a)
    for name, inhalt in seiten.items():
        (OUT / name).write_text(inhalt, encoding="utf-8")

    urls = "".join(f"<url><loc>{FIRMA['url']}/{'' if n == 'index.html' else n}</loc><lastmod>{HEUTE}</lastmod></url>"
                   for n in seiten if n not in ("404.html", "bewertung.html"))
    (OUT / "sitemap.xml").write_text('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">' + urls + "</urlset>\n", encoding="utf-8")
    (OUT / "robots.txt").write_text(f"User-agent: *\nAllow: /\nSitemap: {FIRMA['url']}/sitemap.xml\n", encoding="utf-8")
    (OUT / ".htaccess").write_text("ErrorDocument 404 /404.html\n<IfModule mod_expires.c>\nExpiresActive On\nExpiresByType text/css \"access plus 1 month\"\nExpiresByType application/javascript \"access plus 1 month\"\nExpiresByType font/woff2 \"access plus 1 year\"\nExpiresByType image/jpeg \"access plus 1 month\"\n</IfModule>\n", encoding="utf-8")
    print(f"{len(seiten)} Seiten gebaut -> {OUT}")


if __name__ == "__main__":
    main()
