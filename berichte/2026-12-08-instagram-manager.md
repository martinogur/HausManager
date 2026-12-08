# Instagram-Manager – 08.12.2026 (Di): Extra-Reels und -Storys 09.–13.12.

## Was wurde gemacht
Der Inhaber hat am 08.12. geschrieben: „Poste weitere Storys und Reels usw.“ Dafür habe ich zusätzliche Inhalte für die Mac-Aufgabe erstellt: **5 Text-Reels (je eins pro Tag um 17:00) und 25 Storys (je 5 pro Tag um 09:30, 11:30, 14:30, 16:30 und 20:00)**, zusammen 30 Inhalte.
Nichts ist gepostet, eingeplant oder committet. Das Einplanen macht wie bisher der Mac über die Meta Business Suite, im Rahmen der bestehenden Freigabe.

- Plan mit Tag, Uhrzeit, Datei, Captions, Hashtags und Alt-Texten: `marketing/instagram/fuer-mac/2026-extra-0912/plan.md`
- Quellen: `reels.json`, `storys.json` · Grafiken: `grafiken/reels/<id>/reel.mp4` und `grafiken/storys/<id>/folie-01.png`
- Übersicht: `marketing/instagram/fuer-mac/2026-extra-0912/uebersicht.jpg`

| Tag | 17:00 Reel (1080×1920, 14,6 s, ohne Ton) | Storys-Schwerpunkt |
|---|---|---|
| Mi 09.12. | 3 Fehler beim Streuen | Quiz Nachstreuen, Probereinigung-Erinnerung, Umfrage „Wer streut?“ |
| Do 10.12. | Was macht ein Hausmeister eigentlich? | Quiz „Was nicht?“, persönlich statt Callcenter, Frag den Hausmeister |
| Fr 11.12. | Kleiner Defekt, großer Ärger (**einziger Preis-Inhalt**: 53,50 €/h netto, 63,67 € brutto) | Umfrage, Mängel früh melden, Job-Hinweis 15–20 €/h, Mo–Sa 7–20 Uhr |
| Sa 12.12. | Frag den Hausmeister (Antwort per DM) | Fragen-Aufruf, Beispielfragen, Umfrage, Antwort in 24 h |
| So 13.12. | Erstes Mietshaus? 4 Dinge regeln | 3. Advent, Umfrage Wohnungen, „Probe“, Besichtigung kostenlos |

## Regeln eingehalten
- **Keine Doppelung:** Die vorgeschlagenen Themen „Vorher/Nachher-Checkliste Treppenhaus“ (09.12., 12:00), „Räumpflicht-Satzung“ (05.12. und 11.12.) und ein Job-Reel (12.12., 12:00) gibt es schon in KW49-50. Ich habe sie deshalb nicht neu erstellt. Der Job-Hinweis kommt nur als Story am 11.12.
- Kein Kontrollpreis, keine Anfahrt, keine Fotos, keine Kundenstimmen, keine erfundenen Zahlen. Den Preis nenne ich netto und brutto, er kommt aus `preisliste.json`.
- Alle Folien habe ich angesehen. Sechs Story-Titel waren zu breit oder schlecht umbrochen; ich habe die Schrift kleiner gesetzt und die Umbrüche geschützt, dann neu gerendert. Eine Pixelprüfung am rechten Rand zeigt keinen Überstand mehr.

## Tests
- `python3 -m pytest -q marketing/instagram/tests`: 18 bestanden
- `python3 werkzeuge/preise.py --pruefen`: Preise stimmen überein. Die bekannte Warnung zu `marketing/seo/konkurrenz.md` (Wettbewerberpreis) betrifft diese Inhalte nicht.

## Fragen an den Inhaber
1. Werden bei Kleinreparaturen Materialkosten zusätzlich berechnet? Die Preisliste sagt dazu nichts, deshalb erwähnt das Reel vom 11.12. Material nicht.
2. Sind 3 Feed-Beiträge pro Tag gewollt (12:00 KW49-50, 17:00 Extra, 18:00 Mac)? Falls nein, die Extra-Reels nach dem 27.12. einplanen.
