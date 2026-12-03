# Bericht instagram-manager – 03.12.2026

## Was wurde gemacht
Ich habe die Lücken für **14.–20.12.2026 (KW51)** für den Mac gefüllt. Gepostet, eingeplant und committet ist nichts.
- **7 zweite Feed-Beiträge, jeweils 12:00:** 4 Karussells und 3 Text-Reels mit `reel.mp4` ohne Ton
- **21 Zusatz-Storys:** 3 pro Tag um 08:15, 12:15 und 19:15, zusätzlich zu den 10 Mac-Storys
- Gerendert mit `marketing/instagram/grafik.py`. Ich habe alle Folien in der Übersicht geprüft und drei Überläufe korrigiert und neu gerendert: einen Story-Titel, einen CTA-Titel und einen Zeilenumbruch im Preisbeispiel.

| Tag 12:00 | Format | Thema |
|---|---|---|
| Mo 14.12. | Karussell | Der Aushang für die Feiertage (Hausordnung) |
| Di 15.12. | Text-Reel | Wohnung leer über die Feiertage? Frostschutz |
| Mi 16.12. | Karussell | Mülltonnen-Service – **einziger Preis-Beitrag** (6,50 €/Abfuhrtermin + 1,34 €/Tonne) |
| Do 17.12. | Text-Reel | Probereinigung: 4 Fragen, 4 Antworten |
| Fr 18.12. | Karussell | Silvester ums Haus vorbereiten |
| Sa 19.12. | Text-Reel | Zwei Wege ins Team (Allrounder + Vertrieb) |
| So 20.12. | Karussell | Jahresend-Check Papierkram (Frist BK-Abrechnung 31.12., § 556 Abs. 3 BGB) |

Dateien:
- Plan mit Tag, Uhrzeit, Datei, Caption, Hashtags und Alt-Text: `marketing/instagram/fuer-mac/2026-KW51/plan.md`
- Übersicht: `marketing/instagram/fuer-mac/2026-KW51/uebersicht.jpg`
- Grafiken: `marketing/instagram/fuer-mac/2026-KW51/grafiken/beitraege/` und `grafiken/storys/`
- Quellen: `beitraege.json`, `storys.json`

Prüfungen:
- `pytest marketing/instagram/tests`: 18 bestanden
- `python3 werkzeuge/preise.py --pruefen`: Preise stimmen überein
- Kein Kontrollpreis, keine Anfahrtskosten, keine Fotos, Kundenstimmen oder erfundenen Zahlen

## Abgrenzung
Diese Themen habe ich bewusst nicht doppelt aufgenommen: Advent im Treppenhaus, Räumpflicht an Feiertagen, Entsorgung nach Weihnachten, Rohrbruch- und Außenwasserhahn-Tipps (Mac-Plan) sowie das Jobs-Reel vom 12.12. (KW49-50).
Empfehlung für die Mac-Stichworte ab 17.12.:
- „Silvester-Reste“ erst am 01./02.01. als kurzer Kehr-Hinweis
- „Jahreswechsel-Check“ für das Gebäude statt für Papierkram

## Braucht Freigabe
- Einplanen durch die Mac-Aufgabe ist im Rahmen der bestehenden Freigabe möglich. Inhaber bitte kurz `uebersicht.jpg` und die Captions sichten.

## Fragen an den Inhaber
1. Gibt es über die Feiertage (24.–26.12., 31.12./01.01.) geänderte Erreichbarkeit? Dann ergänze ich eine Story. Bisher ist im Profil Mo–Sa 7–20 Uhr hinterlegt.
2. Soll der Mülltonnen-Service mit Preis (16.12.) so laufen, oder lieber ohne Preis mit „Angebot auf Anfrage“?
