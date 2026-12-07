# Instagram-Manager – 07.12.2026 (Mo), Lücken-Inhalte KW52 (21.–27.12., Weihnachten)

## Was wurde gemacht
Ich habe Zusatz-Inhalte für den Mac erstellt, die die Lücken in KW52 füllen: **7 Feed-Beiträge (je 12:00) und 21 Storys (je 3 pro Tag)**, also 28 Inhalte.
Alles ist gerendert und geprüft. Nichts ist gepostet, eingeplant oder committet.

- Plan mit Captions, Hashtags und Alt-Texten: `marketing/instagram/fuer-mac/2026-KW52/plan.md`
- Quellen: `marketing/instagram/fuer-mac/2026-KW52/beitraege.json`, `storys.json`
- Grafiken: `marketing/instagram/fuer-mac/2026-KW52/grafiken/beitraege/…` und `grafiken/storys/…`
- Übersichtsbild: `marketing/instagram/fuer-mac/2026-KW52/uebersicht.jpg`

## Plan der Woche (Feed 12:00, Storys 08:15 / 12:15 / 19:15)
| Tag | Format | Thema | Datei |
|---|---|---|---|
| Mo 21.12. | Karussell (6) | Probereinigung: jetzt anfragen – was wir brauchen (bis 31.01.2027) | `grafiken/beitraege/01-probereinigung-anfragen/` |
| Di 22.12. | Text-Reel (20 s) | 3 Frost-Mythen, die teuer werden | `grafiken/beitraege/02-frost-mythen-reel/reel.mp4` |
| Mi 23.12. | Karussell (7) | Jahresrückblick „Unser 2026“, ohne Zahlen | `grafiken/beitraege/03-jahresrueckblick-2026/` |
| Do 24.12. | Text-Reel (17,5 s) | Frohe Weihnachten, Gütersloh + Nachricht per WhatsApp hinterlassen, bei Gefahr 112 | `grafiken/beitraege/04-frohe-weihnachten-reel/reel.mp4` |
| Fr 25.12. | Text-Reel (17,5 s) | Jobs: Aushilfe Treppenhausreinigung (Minijob, ohne Winterdienst, 15–20 €/h, Gleitzeit) | `grafiken/beitraege/05-minijob-treppenhaus-reel/reel.mp4` |
| Sa 26.12. | Karussell (8) | Wohin mit dem Weihnachtsbaum? 4 Wege in Gütersloh | `grafiken/beitraege/06-weihnachtsbaum-guetersloh/` |
| So 27.12. | Karussell (7) | Treppenhaus nach den Feiertagen wieder fit | `grafiken/beitraege/07-treppenhaus-nach-feiertagen/` |

Mix: 4 Karussells und 3 Text-Reels. Die Storys sind im `plan.md` aufgeführt (Umfragen und Quiz per DM, „Neu im Feed“, Kontakt).

## Regeln eingehalten
- **Kein Preis-Beitrag.** Nur das Jobs-Reel und Story 25-3 nennen den freigegebenen Stundenlohn 15–20 €/h. Es gibt keinen Kontrollpreis und keine Anfahrtskosten.
- **Erreichbarkeit nur allgemein:** „Nachricht per WhatsApp hinterlassen – wir melden uns zurück.“ Für die Feiertage gibt es keine Zusage, innerhalb von 24 Stunden zu antworten, und keine Feiertags- oder Notdienstzeiten.
- **Weihnachtsbaum nur mit Quelle:** Abfallberatung der Stadt Gütersloh, Meldung „Entsorgungsmöglichkeiten für ausgediente Weihnachtsbäume“,
  https://www.guetersloh.de/de/rathaus/presseportal/news/meldungen/archiv/2025/weihnachtsbaumentsorgung.php (abgerufen 07.12.2026).
  Die Termine für Januar 2027 sind noch nicht veröffentlicht. Der Beitrag nennt deshalb keine Daten und keine Öffnungszeiten, sondern verweist auf guetersloh.de, mit Stand-Hinweis.
- **Jahresrückblick** nur mit belegbaren Punkten: Preisrechner auf der Live-Webseite, Fotoprotokoll inklusive, Winterdienst bis 7 Uhr, Probereinigung, offene Stellen. Keine Kunden- oder Auftragszahlen.
- **Keine Doppelung** mit KW51, KW49/50 und den Mac-Stichworten (Silvester-Reste, Jahreswechsel-Check, Januar-Frost, Vermieter-Pflichten).
- Folie 1 aller Beiträge und alle Storys habe ich angesehen. Zu breite Überschriften („Entsorgungspunkt“ sowie fünf Story-Titel) habe ich gekürzt bzw. kleiner gesetzt und neu gerendert. Eine Pixelprüfung zeigt keinen Text mehr außerhalb des Rands.

## Tests
- `python3 -m pytest -q marketing/instagram/tests`: 18 bestanden
- `python3 werkzeuge/preise.py --pruefen`: Preise stimmen überein. Die bekannte Warnung zu `marketing/seo/konkurrenz.md` („35 € pro Stunde“, Wettbewerberpreis) besteht schon länger und betrifft diese Inhalte nicht.

## Braucht Freigabe / Hinweise
- Das Einplanen macht wie bisher die Mac-Aufgabe im Rahmen der bestehenden Freigabe. Cloud-Agenten veröffentlichen nichts.
- **Weihnachtsbaum:** Im Mac-Plan 10.–16.12. stand „Entsorgung nach Weihnachten“. Falls dort schon Weihnachtsbäume behandelt wurden, den Beitrag vom 26.12. tauschen oder weglassen.

## Fragen an den Inhaber
1. Gibt es über die Feiertage feste Erreichbarkeitszeiten oder einen Notdienst? Notdienst ist im Profil noch `[OFFEN]`. Bis zur Klärung bleibt alles bei „Nachricht per WhatsApp hinterlassen“.
2. Sollen die Gütersloher Weihnachtsbaum-Termine für Januar 2027 als Story nachgereicht werden, sobald die Stadt sie veröffentlicht?
