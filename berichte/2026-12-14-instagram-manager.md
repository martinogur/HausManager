# Instagram-Manager – 14.12.2026 (Mo), Lücken-Inhalte KW53 (28.12.2026–03.01.2027, Jahreswechsel)

## Was wurde gemacht
Für KW53 habe ich Zusatz-Inhalte für den Mac erstellt: **7 Feed-Beiträge (je 12:00) und 21 Storys (je 3 pro Tag um 08:15, 12:15 und 19:15)**, zusammen 28 Inhalte.
Alles ist gerendert und angesehen. Nichts ist gepostet, eingeplant oder committet.

- Plan mit Tabellen, Captions, Hashtags und Alt-Texten (gleiches Format wie KW52): `marketing/instagram/fuer-mac/2026-KW53/plan.md`
- Quellen: `marketing/instagram/fuer-mac/2026-KW53/beitraege.json`, `storys.json`
- Grafiken: `marketing/instagram/fuer-mac/2026-KW53/grafiken/beitraege/<id>/` und `grafiken/storys/<id>/folie-01.png`
- Übersichtsbild: `marketing/instagram/fuer-mac/2026-KW53/uebersicht.jpg` (eine Zeile pro Tag: alle Feed-Folien und die 3 Storys)

## Plan der Woche (Feed 12:00)
| Tag | Format | Thema | Datei |
|---|---|---|---|
| Mo 28.12. | Karussell (7) | 5 Vorsätze für Vermieter 2027 (ohne Paragrafen und Zahlen) | `grafiken/beitraege/01-vorsaetze-vermieter-2027/` |
| Di 29.12. | Text-Reel (17,5 s) | Jobs: Neustart 2027? 3 Fragen (Allrounder, 15–20 €/h, Gleitzeit) | `grafiken/beitraege/02-job-check-2027-reel/reel.mp4` |
| Mi 30.12. | Karussell (7) | Jahreswechsel-Check: einmal rund ums Haus | `grafiken/beitraege/03-jahreswechsel-check-gebaeude/` |
| Do 31.12. | Karussell (7) | Silvester sicher ums Haus (Nacht + Neujahrsmorgen) | `grafiken/beitraege/04-silvester-sicher-ums-haus/` |
| Fr 01.01. | Text-Reel (17,5 s) | Frohes neues Jahr, Gütersloh (mit Rietberg) | `grafiken/beitraege/05-neujahr-reel/reel.mp4` |
| Sa 02.01. | Text-Reel (20 s) | Januar-Frost: 3 Stellen, die glatt werden | `grafiken/beitraege/06-januar-frost-reel/reel.mp4` |
| So 03.01. | Karussell (6) | Probereinigung: noch 4 Wochen (bis 31.01.), **einziger Preis-Beitrag** | `grafiken/beitraege/07-probereinigung-noch-4-wochen/` |

Die Woche hat 4 Karussells und 3 Text-Reels. Die Silvester-Reste kommen als Storys am 01.01. und 02.01. Alle 21 Storys stehen mit Uhrzeit in `plan.md`.

## Regeln eingehalten
- **Ein Preis-Beitrag (03.01.):** Treppenhaus-Beispiel aus der Preisliste, 36,00 € netto je Reinigung (42,84 € inkl. MwSt.), ≈ 156 € netto im Monat (≈ 185,64 € inkl. MwSt.). Kein Kontrollpreis und keine Anfahrtskosten. Den Stundenlohn 15–20 €/h nennen nur das Jobs-Reel und Story 29-3.
- **Silvester nur allgemein:** Mülltonnen weg von der Hauswand, Türen zu, kein Böller im Flur, nach Mitternacht kurz ums Haus schauen, bei Feuer 112. Ich nenne keine Vorschriften oder Verbote. Inhalte aus KW51 (18.12.: Balkon, Restmüll, Gehweg-Satzung) wiederhole ich nicht.
- **Erreichbarkeit:** Ich verwende nur „wie gewohnt Mo–Sa 7–20 Uhr“. Es gibt keinen Notdienst und keine Zusage zur Antwortzeit. Winterdienst wird nur mit „werktags bis 7 Uhr, mit Einsatzprotokoll“ beworben.
- **Probereinigung** gilt nur für Anfragen bis 31.01.2027 und für 1 Treppenhaus je Auftraggeber. Der 03.01. liegt genau 4 Wochen vor dem Fristende.
- Rietberg habe ich als Teil des Gebiets genannt (Neujahrs-Reel, Jobs- und Probe-Caption).
- Es gibt keine Fotos, Kundenstimmen, Auftragszahlen oder Rechtsbehauptungen mit Zahlen.
- Alle Folien habe ich angesehen. Telefonnummer, MwSt.-Angaben und die Antwortoptionen A/B/C habe ich gegen ungünstige Umbrüche geschützt. Ein Story-Titel ist etwas kleiner gesetzt. Die Prüfung der Pixel am rechten Rand zeigt keinen Überstand.

## Tests
- `python3 -m pytest -q marketing/instagram/tests`: 18 bestanden
- `python3 werkzeuge/preise.py --pruefen`: Preise stimmen überein. Die bekannte Warnung zu `marketing/seo/konkurrenz.md` (Preis eines Wettbewerbers) betrifft diese Inhalte nicht.
- Testlauf `python3 werkzeuge/insta_tagespaket.py 28.12. …/scratchpad/t53`: 10 Dateien und Caption gefunden. Auch die anderen Tage finden alles: 29.12. 4, 30.12. 10, 31.12. 10, 01.01. 4, 02.01. 4, 03.01. 9 Dateien.

## Braucht Freigabe / Hinweise
- Das Einplanen übernimmt wie bisher die Mac-Aufgabe im Rahmen der bestehenden Freigabe. Cloud-Agenten veröffentlichen nichts.
- Diese Woche greift die Mac-Stichworte auf (Silvester-Reste, Jahreswechsel-Check, Januar-Frost, Vermieter). Falls der Mac am selben Tag dasselbe Thema bringt, bitte den Zusatz-Beitrag tauschen oder weglassen.
- Bleibt es am 02.01. mild, kann der Frost-Reel später im Januar laufen.

## Fragen an den Inhaber
1. Gilt „Mo–Sa 7–20 Uhr erreichbar“ auch am Neujahrstag (Fr 01.01.)? Das Reel und die Story 31-3 nennen es so, gestützt auf „über Weihnachten/Silvester wie gewohnt erreichbar“.
2. Notdienst ist im Profil weiter `[OFFEN]`. Bis zur Klärung verweisen wir bei Gefahr nur auf 112.
