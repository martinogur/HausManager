# Bericht akquise-texter – 30.11.2026 (Tageslauf)

## Was wurde gemacht
- Gelesen: Agenten-Anleitung, `CLAUDE.md`, `firma/profil.md`, `portal/app/vertrieb/preisliste.json` (Stand 25.11.2026),
  `leads/leads.csv` (neu: L052–L062), `leads/adressen.csv`, `berichte/2026-11-30-lead-finder.md`,
  `berichte/2026-11-28-qualitaets-pruefer.md`, als Muster die Briefe L039, L041, L044 und L035.
- **11 Briefe** L052–L062 in `akquise/briefe/` mit Bezug auf den `grund` aus der Leadliste, LinkedIn-Nachricht (alle unter 300 Zeichen) und Nachfass-Plan (Tag 7 / 14 / 30).
- **11 E-Mail-Dateien** in `akquise/emails/`, jeweils Fassung A (nach Einwilligung im Telefonat) und Fassung B (nach Antwort auf den Brief), Kopf mit `an`, `voraussetzung`, `status: entwurf`.
- **Anrufliste** `akquise/anrufliste.md`: Nr. 52–62 ergänzt, „Heute möglich“ um L057 → L060 → L062 erweitert.
- **Telefonleitfaden** auf Version 2: Nutzen „Fehlende Dokumentation“ korrigiert (Sichtkontrolle bei jedem Einsatz inklusive, Fotoprotokoll als eigener Termin – nicht mehr „Gebäudekontrolle mit Protokoll kostenlos“), Preis-Einwand auf das freigegebene Winterdienst-Standardmodell umgestellt (125 € Bereitstellung + 25 € je Streueinsatz, Saisonpauschale als Option, statt „ab 220 € + 9,50 €/m“ und „fester Monatspreis“), neuer Abschnitt „Sonderfälle“ für Pflege-/Seniorenhäuser und öffentliche Unternehmen.
- `leads/leads.csv`: L052–L062 auf `entwurf_fertig`, `naechster_schritt` ohne Semikolon gesetzt. Alle 78 Zeilen haben 16 Felder (der vom lead-finder gemeldete L047-Fehler ist bereits behoben).
- PDF: `python3 akquise/brief_pdf.py L052 … L062` ohne „ZU LANG“ und ohne Platzhalter. L056 musste angepasst werden (langer Firmenname sprengte das Anschriftenfenster, jetzt „conceptGT GmbH & Co. KG“). Danach `neue-briefe-2026-11-30.pdf` (11 Seiten) kopiert und alle Briefe neu erzeugt (`alle-briefe.pdf`, 62 Seiten, ebenfalls ohne Warnungen).
- `python3 werkzeuge/preise.py --pruefen`: Preise stimmen überein.
- Nichts versendet, nichts committet.

## Eingehaltene Regeln
- Preise nur aus `preisliste.json`, höchstens ein Beispiel je Brief: L055 Winterdienst (125 € Bereitstellung + 25 € je Streueinsatz bis 25 m), L053 Objektkontrolle mit Fotoprotokoll (27 € je Termin), jeweils netto zzgl. 19 % MwSt. Alle anderen Briefe ohne Preis, L056 ausdrücklich ohne Preis (Vergaberecht).
- Überall „Sichtkontrolle bei jedem Einsatz inklusive“, Fotoprotokoll nur als eigener Termin.
- Keine Kapazitätsversprechen (geprüft per grep: kein „startklar“, „kurzfristig“, „sofort“, „ohne Wartezeit“, keine Uhrzeit für die Räumung). Die Empfehlung „in 24 h vor Ort“ aus dem Lead-Finder-Bericht wurde **nicht** übernommen; es steht nur „Reaktion innerhalb von 24 Stunden“ (Profil).
- Keine erfundenen Referenzen. Zahlen über die Leads (z. B. rund 150 Objekte, 57 Plätze, 49 Service-Wohnungen, ca. 119 Bewohner, bis zu 79 Wohnungen grünEck) stammen aus der Leadliste mit Quelle.
- Pflege-/Seniorenhäuser: nur Außenanlagen, Winterdienst (Verkehrssicherung für Bewohner und Besucher), Gartenpflege, Kleinreparaturen. Keine Treppenhausreinigung.
- L056 conceptGT: sachlich, Bitte um Aufnahme in die Bieterliste und Berücksichtigung bei Anfragen, Unterlagen erfragen, Nachweise nicht zugesagt.
- L057 AWO (und laut Leadliste auch L060, L062): Kanal „erst anrufen“, Brief trotzdem als Entwurf mit Variante A (nach Telefonat) / B (niemand erreicht).

## Entwürfe zur Freigabe
PDF zum Durchsehen und Drucken: `akquise/briefe/pdf/neue-briefe-2026-11-30.pdf` (11 Seiten).

| ID | Prio | Brief | E-Mail | Vorbehalt vor Versand |
|---|---|---|---|---|
| L052 | A | `akquise/briefe/L052-lia-pflege.md` | `akquise/emails/L052-lia-pflege.md` | Ummeln, Rietberg, Langenberg im Einsatzgebiet? |
| L053 | A | `akquise/briefe/L053-haus-und-hof-haselhorst.md` | `akquise/emails/L053-haus-und-hof-haselhorst.md` | Bielefeld-Gellershagen im Einsatzgebiet? Anfahrt über 25 km nicht in der Preisliste |
| L054 | B | `akquise/briefe/L054-agopark.md` | `akquise/emails/L054-agopark.md` | Brackwede im Einsatzgebiet? |
| L055 | B | `akquise/briefe/L055-jaekel-immobilien.md` | `akquise/emails/L055-jaekel-immobilien.md` | Werther im Einsatzgebiet? |
| L056 | B | `akquise/briefe/L056-conceptgt.md` | `akquise/emails/L056-conceptgt.md` | Nachweise (Haftpflicht, Gewerbeanmeldung) für die Bieterliste noch offen |
| L057 | B | `akquise/briefe/L057-awo-seniorenzentren.md` | `akquise/emails/L057-awo-seniorenzentren.md` | **Erst anrufen**, Empfänger danach anpassen |
| L058 | B | `akquise/briefe/L058-caritas-st-hildegard.md` | `akquise/emails/L058-caritas-st-hildegard.md` | Name Einrichtungsleitung offen (Brief geht an „z. Hd. Einrichtungsleitung“) |
| L059 | B | `akquise/briefe/L059-cww-st-johannes.md` | `akquise/emails/L059-cww-st-johannes.md` | Name Hausleitung offen, Einkauf ggf. zentral in Paderborn |
| L060 | B | `akquise/briefe/L060-artecare-harsewinkler-hoefe.md` | `akquise/emails/L060-artecare-harsewinkler-hoefe.md` | **Erst anrufen** (Kanal laut Leadliste) |
| L061 | C | `akquise/briefe/L061-st-jacobistift.md` | `akquise/emails/L061-st-jacobistift.md` | Werther im Einsatzgebiet? |
| L062 | C | `akquise/briefe/L062-vka-st-josef.md` | `akquise/emails/L062-vka-st-josef.md` | **Erst anrufen**, nur als Ergänzung zur VKA Service gGmbH, Vertretung nur bei echter Kapazität |

Außerdem zur Freigabe: `akquise/telefonleitfaden.md` (Version 2) und die Ergänzung in `akquise/anrufliste.md`.

## Heutige Anrufliste (Montag, 30.11.2026 – Top 5)
Noch kein Brief ist versendet (kein Lead auf `angeschrieben`), Tag-7-Anrufe stehen also noch nicht an. Heute daher nur Leads mit Kanal „Anruf“. Montags sind Verwaltungen gut erreichbar, deshalb zuerst sie.

| # | ID | Firma | Telefon | Ansprechpartner | Aufhänger |
|---|---|---|---|---|---|
| 1 | L009 | Hausverwaltung Santak, Rheda-Wiedenbrück (A) | 05242 404641 | erfragen | Ihre Objekte in Rheda-Wiedenbrück, Gütersloh und Rietberg: ein fester Ansprechpartner, Reaktion innerhalb von 24 Stunden, Sichtkontrolle bei jedem Einsatz inklusive. |
| 2 | L010 | Dari Immobilien, Gütersloh (B) | 05241 6014999 | Simon Dari | Sie bieten einen Notfalldienst bis 20 Uhr, wir sind Mo–Sa 7–20 Uhr erreichbar – von Inhaber zu Inhaber. |
| 3 | L011 | Müller Immobilien, Gütersloh (B) | 0170 5521638 (Impressum), 05241 35507 | Bernd Müller | Für Ihre Häuser in Gütersloh: Treppenhaus, Winterdienst mit Einsatzprotokoll, Garten und Tonnen mit einem festen Ansprechpartner. |
| 4 | L017 | HVG Verwaltungsgesellschaft, Rheda-Wiedenbrück (C) | 05242 57248 | erfragen | Verwalten Sie Objekte, für die Sie einen zuverlässigen Hausmeister aus der Region brauchen? |
| 5 | L057 | AWO Seniorenzentrum Rosenhöhe, Bielefeld-Brackwede (B, neu) | 0521 4476-0 (sonst Frieda-Nadig-Haus 05205 16-0) | Lilija Schwabauer | Wer ist für Winterdienst und Außenanlagen der Rosenhöhe und des Frieda-Nadig-Hauses zuständig, das Haus oder der Bezirksverband? |

Reserve: L060 ArteCare Harsewinkel (05247 40440), L062 VKA St. Josef (05245 8418-0), L036 compassio Verl, L044 Markötter, L050 Parkhotel, L051 Imran.

Hinweis zu L009–L017: In der Anrufliste und in den alten Briefen L001–L021 steht noch „Kontrollprotokoll“ bzw. „Gebäudekontrolle kostenlos“ (Vorbehalt aus der Prüfung vom 28.11.). Die Aufhänger oben sind bereits auf „Sichtkontrolle bei jedem Einsatz inklusive“ umformuliert. Am Telefon bitte so sprechen.

## Fragen an den Inhaber
1. **Einsatzgebiet:** Gehören Bielefeld-Gellershagen (L053), Brackwede/Senne/Sennestadt (L054, L055, L057), Ummeln (L052), Werther (L055, L061), Harsewinkel (L058, L060) und Rietberg/Langenberg (L052) dazu? Der Umkreis im Profil ist noch `[OFFEN]`.
2. **Anfahrt über 25 km:** Die Preisliste kennt nur zwei Zonen (bis 10 km, 10–25 km). Gellershagen liegt eher darüber. Wie soll dort abgerechnet werden? (`preis-waechter`)
3. **Pflege-/Seniorenhäuser als eigene Zielgruppe:** Inzwischen 9 Leads (L035, L036, L052, L057–L062). Soll daraus ein festes Brief-Muster und eine eigene Postkarte werden?
4. **Kapazität im Winter:** L057, L059 und L062 bieten „nach Absprache“ Unterstützung in Spitzenzeiten an. Nur versenden, wenn das im Winter wirklich leistbar ist.
5. **conceptGT (L056):** Welche Nachweise können wir für die Bieterliste vorlegen (Betriebshaftpflicht, Gewerbeanmeldung, Referenzen)?
6. **Profil-Widerspruch Gebäudekontrolle** (weiter offen seit 28.11.): Im Leistungsteil des Profils steht noch „Gebäudekontrolle mit Protokoll – kostenlos inklusive“. Bitte festlegen, dann passe ich L001–L021 und die alten Aufhänger in der Anrufliste an. Im Telefonleitfaden ist es heute schon auf die Preisliste umgestellt.
