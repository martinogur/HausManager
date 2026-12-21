# Instagram-Manager – 21.12.2026 (Mo), Inhalte KW01 (04.–10.01.2027)

## Was wurde gemacht
Für KW01 habe ich **7 Feed-Beiträge (je 12:00) und 21 Storys (je 3 pro Tag um 08:15, 12:15, 19:15)** erstellt, zusammen 28 Inhalte.
Alles ist gerendert und angesehen. Nichts ist gepostet, eingeplant oder committet.

- Plan mit Tabellen, Captions, Hashtags und Alt-Texten (gleiches Format wie KW53): `marketing/instagram/fuer-mac/2027-KW01/plan.md`
- Quellen: `marketing/instagram/fuer-mac/2027-KW01/beitraege.json`, `storys.json`
- Grafiken: `marketing/instagram/fuer-mac/2027-KW01/grafiken/beitraege/<id>/` und `grafiken/storys/<id>/folie-01.png`
- Übersichtsbild: `marketing/instagram/fuer-mac/2027-KW01/uebersicht.jpg` (eine Zeile pro Tag: alle Feed-Folien und die 3 Storys)

## Plan der Woche (Feed 12:00)
| Tag | Format | Thema | Datei |
|---|---|---|---|
| Mo 04.01. | Text-Reel (17,5 s) | Zurück aus der Pause? Wir sind für dich da | `grafiken/beitraege/01-zurueck-fuer-dich-da-reel/reel.mp4` |
| Di 05.01. | Karussell (6) | Probereinigung: die letzten 4 Wochen – für wen lohnt sie sich? | `grafiken/beitraege/02-probereinigung-letzte-wochen/` |
| Mi 06.01. | Karussell (5) | Checkliste: Was ein Hausmeister im Januar prüft | `grafiken/beitraege/03-januar-checkliste-hausmeister/` |
| Do 07.01. | Text-Reel (17,5 s) | Jobs: Anpacker oder Redner? (Allrounder + Vertrieb) | `grafiken/beitraege/04-allrounder-oder-vertrieb-reel/reel.mp4` |
| Fr 08.01. | Karussell (7) | Nebenkosten-Saison: Belege für Hausmeisterkosten sortieren | `grafiken/beitraege/05-nebenkosten-belege/` |
| Sa 09.01. | Karussell (6) | Glatteis im Januar: Streugut nachkaufen | `grafiken/beitraege/06-glatteis-streugut/` |
| So 10.01. | Text-Reel (21 s) | Frag den Hausmeister: 4 Fragen, 4 Antworten | `grafiken/beitraege/07-frag-den-hausmeister-reel/reel.mp4` |

4 Karussells, 3 Text-Reels. Alle 21 Storys stehen mit Uhrzeit in `plan.md`.

## Regeln eingehalten
- **Kein Preis-Beitrag** in dieser Woche (der letzte lief am 03.01.). Den Stundenlohn 15–20 €/h nennt nur das Jobs-Reel. Beim Vertrieb steht nur „Grundgehalt plus Provision“, ohne Beträge. Es gibt keinen Kontrollpreis und keine Anfahrtskosten.
- **Keine Dopplung zu KW51–53:** Die Probereinigung kommt mit neuem Blickwinkel („für wen lohnt sie sich?“, ohne Preis). Beim Streugut geht es um den Nachkauf, nicht um Mythen oder glatte Stellen. Die Januar-Checkliste hat andere Punkte als der Jahreswechsel-Check vom 30.12. Die Jobs kommen als Typ-Test. Ein Quiz zu heißem Wasser hätte Story 22-1 aus KW52 doppelt, ich habe es durch ein Streusalz-Quiz ersetzt.
- **„Zurück aus der Pause“** meint die Feiertage der Follower. Wir hatten keine Betriebsferien, deshalb steht nirgends „wir sind zurück“.
- **Nebenkosten:** Es gibt nur Ordnungstipps. Ich sage nicht, welche Kosten umgelegt werden dürfen, und nenne keine Fristen oder Paragrafen. Dazu der Hinweis „kein Rechts- oder Steuerrat“.
- **Streusalz:** Es gibt nur den Verweis auf die Satzung der Stadt, keine Aussage dazu, was erlaubt ist.
- Die Probereinigung gilt nur für Anfragen bis 31.01.2027 und für 1 Treppenhaus je Auftraggeber. Winterdienst wird nur als „werktags bis 7 Uhr, mit Einsatzprotokoll“ beworben. Erreichbarkeit: Mo–Sa 7–20 Uhr, ohne Notdienst und ohne Zusage zur Antwortzeit. Rietberg ist in den Captions genannt.
- Es gibt keine Fotos, Kundenstimmen, Auftragszahlen oder Rechtsbehauptungen mit Zahlen.
- Alle Folien habe ich angesehen. Drei Stellen habe ich korrigiert: zweimal „Ansprechpartner“ mit Silbentrennung und einmal einen Story-Titel, der übers Bild hinausging (jetzt kleiner gesetzt bzw. umformuliert). Die Antwortoptionen A/B/C sind gegen ungünstige Umbrüche geschützt. Die Pixelprüfung am rechten Rand (weiß und grün) zeigt keinen Überstand mehr.

## Tests
- `python3 -m pytest -q marketing/instagram/tests`: 18 bestanden
- `python3 werkzeuge/preise.py --pruefen`: Die Preise stimmen überein. Es kommt nur die bekannte Warnung zu `marketing/seo/konkurrenz.md` (Preis eines Wettbewerbers).
- Testlauf `python3 werkzeuge/insta_tagespaket.py 04.01. …/scratchpad/t01`: 4 Dateien und Caption gefunden. Die anderen Tage: 05.01. 9, 06.01. 8, 07.01. 4, 08.01. 10, 09.01. 9, 10.01. 4 Dateien. Der 03.01. aus KW53 findet weiterhin 9 Dateien.

## Braucht Freigabe / Hinweise
- Das Einplanen übernimmt wie bisher die Mac-Aufgabe im Rahmen der bestehenden Freigabe. Cloud-Agenten veröffentlichen nichts.
- Bringt der Mac am selben Tag dasselbe Thema, bitte den Zusatz-Beitrag tauschen oder weglassen.
- Fragen aus „Frag den Hausmeister“ (Story 10-1, Reel 10.01.) bitte sammeln. Daraus wird eine Fortsetzung.

## Fragen an den Inhaber
1. Notdienst ist im Profil weiter `[OFFEN]`. Bis zur Klärung bewerben wir keinen Notdienst.
2. Darf der Vertrieb öffentlich eine Gehaltsspanne oder Provisionshöhe nennen? Bisher steht dort nur „Grundgehalt plus Provision“.
