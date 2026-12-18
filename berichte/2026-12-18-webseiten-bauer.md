# Webseiten-Bauer – 18.12.2026

## Abgleich
- Ich habe `build.py` mit `firma/profil.md` und `preisliste.json` abgeglichen. Telefon, Zeiten (Mo–Sa 7–20 Uhr), Leistungen und Preise stimmen. Preise stehen wie live netto und für Privatkunden inkl. 19 % MwSt. Ein Kontrollpreis wird nicht genannt („Preis auf Anfrage“), Anfahrt auch nicht. Winterdienst steht mit „werktags bis 7 Uhr“, die Probereinigung mit „1 Treppenhaus je Auftraggeber, Anfrage bis 31.01.2027“.
- Einsatzgebiet: Rietberg ist vom Inhaber bestätigt (Profil, 11.12.) und steht schon in `ORTE`. Die offene Frage vom 11.12. ist damit erledigt.
- Feiertage: Profil sagt „wie gewohnt erreichbar“, die Webseite nennt Mo–Sa 7–20 Uhr. Das passt, keine Änderung.
- Saison Dezember: Der Banner „Winterdienst-Saison November bis März – jetzt für diesen Winter anfragen.“ passt, und Winterdienst steht bei den Leistungen vorn. Keine Änderung.

## Neu / geändert
- Neuer Ratgeber `webseite/inhalte/ratgeber/treppenhausreinigung-mehrfamilienhaus.md` → `ratgeber-treppenhausreinigung-mehrfamilienhaus.html` (ca. 870 Wörter): „Treppenhausreinigung im Mehrfamilienhaus: Wie oft, wer macht's, wer zahlt?“. Keywords: Treppenhausreinigung Mehrfamilienhaus, Treppenhausreinigung Pflicht Mieter (Ratgeber-Idee #6), Treppenhausreinigung Vermieter.
  - Der Text nennt die üblichen Intervalle ohne Normen. Kehrwoche gibt es nur, wenn sie vereinbart ist (allgemein formuliert). Als einzige Norm steht § 2 Nr. 9 BetrKV drin, verlinkt auf gesetze-im-internet.de. Dazu eine Checkliste zum Leistungsumfang und der Hinweis „keine Rechtsberatung“.
  - Kein Preisbeispiel, nur ein Link zur Treppenhaus-Seite mit den Preisen. Die Probereinigung steht wörtlich wie im Profil. Am Ende der Link `index.html#kontakt`.
- Die Treppenhaus-Seite hat jetzt einen Abschnitt „Mehr zum Thema“ mit Links zum neuen Artikel und zu „Hausmeisterkosten umlegen“.
- Im Ratgeber „Hausmeisterkosten umlegen“ steht jetzt ein Satz mit Link zum neuen Artikel.
- Ratgeber-Übersicht, Startseiten-Kacheln und Sitemap haben den Artikel automatisch übernommen.

## Prüfung
- `python3 webseite/build.py`: 18 Seiten.
- `python3 werkzeuge/preise.py --pruefen`: Die Preise stimmen. Es gibt nur die bekannte Warnung in `marketing/seo/konkurrenz.md`, dort steht ein Konkurrenzpreis.
- Playwright hat alle 18 Seiten geprüft, auf Desktop 1366 px und iPhone 13:
  - keine Konsolenfehler und kein horizontales Scrollen (innerWidth 390)
  - Bilder mit Alt-Texten laden, die Schriften Archivo und Inter laden
  - je Seite genau eine H1
  - alle internen Links erreichbar
- Die Screenshots der Startseite und des neuen Artikels habe ich angesehen.
- `python3 webseite/freigabe.py`: 1 neu, 4 geändert, Prüfung ok.

## Freigabe nötig
- Die Freigabe-Übersicht liegt in `webseite/freigabe/index.html`. Sie ist nicht committet und nicht veröffentlicht.

## Fragen an den Inhaber
- Bitte den neuen Artikel kurz gegenlesen. Wichtig sind vor allem die allgemeinen Aussagen zu Kehrwoche/Hausordnung und zur WEG. Das ist keine Rechtsberatung, aber Ihr Blick aus der Praxis hilft.
