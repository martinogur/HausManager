# Webseiten-Bauer – 04.12.2026

## Abgleich
- `build.py` gegen `firma/profil.md` und `preisliste.json`: Telefon, Zeiten, Orte, Leistungen und Preise stimmen. Preise wie live: netto plus Privatpreis inkl. 19 % MwSt. Kein Kontrollpreis (Gebäudekontrolle „Preis auf Anfrage“), keine Anfahrt. Winterdienst „werktags bis 7 Uhr“ steht da. (Die 32,13 € auf der Kleinreparaturen-Seite sind der Brutto-Mindestbetrag für 30 Minuten, nicht der Kontrollpreis.)
- Saison Dezember: Banner „Winterdienst-Saison November bis März – jetzt für diesen Winter anfragen.“ passt, Winterdienst steht bei den Leistungen vorn. Keine Änderung.
- Probereinigung jetzt eindeutig: „Eine kostenlose Probereinigung (1 Treppenhaus je Auftraggeber) … Anfrage bis 31.01.2027“ (Startseite, Für Verwaltungen).

## Neu / geändert
- Ratgeber `webseite/inhalte/ratgeber/raeumpflicht-guetersloh.md` → `ratgeber-raeumpflicht-guetersloh.html` (ca. 890 Wörter): „Räumpflicht in Gütersloh: Was Vermieter und Eigentümer wissen müssen“. Quelle ist die Straßenreinigungs- und Gebührensatzung der Stadt Gütersloh (Lesefassung mit XIX. Nachtrag vom 18.12.2025, gilt seit 01.01.2026), selbst nachgelesen. Belegt sind: Pflichtige § 1 Abs. 1, § 2 Abs. 1+2; Reinigungsklassen § 6 Abs. 5; Gehweg-Begriff § 1 Abs. 3; Zeiten (7–20 Uhr unverzüglich, sonst werktags bis 7 Uhr, Sonn- und Feiertage bis 9 Uhr) § 4 Abs. 1; Breite 1,50 m bzw. 2,00 m § 4 Abs. 2; Haltestellen § 4 Abs. 3; Salzverbot mit Ausnahmen § 4 Abs. 2; Ordnungswidrigkeit § 9. Haftung und Übertragung auf Mieter sind nur allgemein beschrieben, ohne Paragrafen und ohne Zahlen. Dazu ein Abschnitt zum Einsatzprotokoll, der Hinweis „keine Rechtsberatung“ und keine Preise. Am Ende Links auf die Winterdienst-Seite und `index.html#kontakt`.
- Der Artikel steht automatisch in der Ratgeber-Übersicht, in der Sitemap und auf der Startseite (Ratgeber-Kacheln).
- Winterdienst-Seite: Abschnitt „Mehr zum Thema“ mit Links zu beiden Winterdienst-Ratgebern. Die FAQ „Ab wann muss geräumt werden?“ nennt die Gütersloher Zeiten (§ 4) und unser „werktags bis 7 Uhr“.
- Der bestehende Ratgeber „Winterdienst: Diese Pflichten …“ verlinkt auf den neuen Artikel.
- Keine neue SEO-Seite diese Woche (der Artikel ist die neue Seite).

## Prüfung
- `python3 webseite/build.py`: 16 Seiten.
- `python3 werkzeuge/preise.py --pruefen`: Preise stimmen. Es gibt nur die bekannte Warnung in `marketing/seo/konkurrenz.md`, das ist ein Konkurrenzpreis.
- Playwright, alle 16 Seiten, Desktop 1366 px + iPhone 13: keine Konsolenfehler, kein horizontales Scrollen (innerWidth 390), Bilder und Schriften laden, alle 16 internen Link-Ziele erreichbar, je eine H1. Screenshots von Startseite, Artikel und Winterdienst-Seite angesehen.
- `python3 webseite/freigabe.py`: 1 neu, 5 geändert, Prüfung ok.

## Freigabe nötig
- Freigabe-Übersicht `webseite/freigabe/index.html` („Webseite freigeben“). Noch nicht committet und nicht veröffentlicht.

## Fragen an den Inhaber
- Der Artikel gibt die Satzung verkürzt wieder. Bitte kurz gegenlesen.
- Unser Versprechen „werktags bis 7 Uhr“ deckt die Satzung für Werktage ab. Für Sonn- und Feiertage verlangt die Satzung „bis 9 Uhr“. Sollen wir das auch bewerben? Dafür bräuchten wir Ihre Bestätigung.
