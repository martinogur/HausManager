# Webseiten-Bauer – 11.12.2026

## Abgleich
- `build.py` gegen `firma/profil.md` und `preisliste.json` geprüft: Telefon, Zeiten (Mo–Sa 7–20 Uhr), Leistungen und Preise stimmen. Preise wie live: netto plus Privatpreis inkl. 19 % MwSt. Kein Kontrollpreis („Preis auf Anfrage“), keine Anfahrt. Winterdienst „werktags bis 7 Uhr“ steht da. Probereinigung: „1 Treppenhaus je Auftraggeber, Anfrage bis 31.01.2027“.
- Saison Dezember: Banner „Winterdienst-Saison November bis März – jetzt für diesen Winter anfragen.“ passt, Winterdienst steht vorn. Keine Änderung.
- Abweichung bei den Orten: Rietberg steht in `ORTE` (Startseite „Einsatzgebiet“, Fußzeile, Google-Daten). Im Profil steht Rietberg nicht in der Umkreis-Liste, und in `keywords.md` ist der Punkt noch offen. Das war schon live so. Nicht geändert, siehe Frage unten.

## Neu / geändert
- Neuer Ratgeber `webseite/inhalte/ratgeber/frostschutz-mehrfamilienhaus.md` → `ratgeber-frostschutz-mehrfamilienhaus.html` (ca. 860 Wörter): „Frostschutz im Mehrfamilienhaus: Was Vermieter vor Weihnachten und bei Leerstand tun sollten“. Keywords aus `keywords.md`: Frostschutz Leerstand, Leerstand Winter Kontrolle, Haus über Weihnachten kontrollieren. Er behandelt Wasserleitungen, Heizung und Leerstand, Außenwasserhähne, Kellerfenster und Türen, Dachrinne und Fallrohre und schließt mit einer Checkliste vor Weihnachten.
  - Es gibt keine Paragrafen und keine Zahlen. Zu Rechtsfragen steht nur Allgemeines, dazu der Hinweis „keine Rechtsberatung“. Zur Versicherung steht nur „Bedingungen der Gebäudeversicherung prüfen“.
  - Schluss: Gebäudekontrolle mit Fotoprotokoll bei jedem Auftrag inklusive, zusätzliche Kontrollen bei laufendem Auftrag kostenlos, „nur Kontrolle: Preis auf Anfrage“, ohne Betrag. Dazu „über Weihnachten und Silvester wie gewohnt Mo–Sa 7–20 Uhr erreichbar“ und der Link `index.html#kontakt`.
- Interne Links: Der neue Artikel verlinkt auf die Ratgeber Räumpflicht und Winterdienst. Die Winterdienst-Seite hat unter „Mehr zum Thema“ den dritten Link. Der Ratgeber „Winterdienst-Pflichten“ verlinkt auf den Frostschutz-Artikel. Ratgeber-Übersicht, Startseiten-Kacheln und Sitemap werden automatisch ergänzt.
- Version 13 (Räumpflicht-Ratgeber) ist weiter enthalten.

## Prüfung
- `python3 webseite/build.py`: 17 Seiten.
- `python3 werkzeuge/preise.py --pruefen`: Preise stimmen. Es gibt nur die bekannte Warnung in `marketing/seo/konkurrenz.md`, das ist ein Konkurrenzpreis.
- Playwright, alle 17 Seiten, Desktop 1366 px und iPhone 13 (34 Aufrufe):
  - keine Konsolenfehler, kein horizontales Scrollen (innerWidth 390)
  - Bilder, Alt-Texte und Schriften (Archivo, Inter) ok
  - je eine H1, alle 17 internen Link-Ziele erreichbar
  - Screenshots von Startseite und neuem Artikel angesehen
- `python3 webseite/freigabe.py`: 2 neu, 5 geändert, Prüfung ok.

## Freigabe nötig
- Freigabe-Übersicht `webseite/freigabe/index.html` (Version mit Räumpflicht + Frostschutz). Nicht committet, nicht veröffentlicht.

## Fragen an den Inhaber
- Gehört Rietberg zum Einsatzgebiet? Wenn nicht, nehmen wir es von der Webseite.
- Bitte den Frostschutz-Artikel kurz gegenlesen, vor allem den Satz zu den Kontrollen und die Formulierung „Fällt uns dabei etwas auf, etwa ein offenes Kellerfenster oder eine verstopfte Dachrinne, melden wir es Ihnen mit Foto.“
