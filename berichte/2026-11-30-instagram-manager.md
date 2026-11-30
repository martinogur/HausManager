# Bericht 30.11.2026 – instagram-manager: Wochenplan KW 49 (30.11.–06.12.2026)

## Was wurde gemacht
- Wochenplan `marketing/instagram/2026-KW49.md` (Captions, Hashtags, Zeiten, Pfade, DM-Vorlagen) und Grafik-Quelle `marketing/instagram/2026-KW49.json`.
- Mit `grafik.py` gerendert: 3 Karussells, 1 Text-Reel (`reel.mp4`, 15 s, ohne Ton), 7 Storys ohne Sticker → `marketing/instagram/grafiken/2026-KW49/`.
  Alle Folien geprüft; zwei Titel korrigiert (Überlauf „Verstärkung“, Umbruch „2. Advent“ / „wir ab“) und neu gerendert.
- Übersichtsbild aller Grafiken: `marketing/instagram/2026-KW49-uebersicht.jpg` (Pillow-Raster, 1860×2328).
- 11 Einträge in `marketing/instagram/plan.json` (IDs `2026-KW49-*`), alle `status: geplant`, Zeiten Europe/Berlin.
- `posten.py --vorbereiten` (Exit 0, JPEGs unter `marketing/instagram/veroeffentlicht/2026-KW49-*/`), `posten.py --trockenlauf --alle` (alle Einträge gültig, Dateien lokal vorhanden, noch nicht online – erwartet, da nicht gepusht).
- Tests `python3 -m unittest discover -s marketing/instagram/tests`: 18 Tests OK. `werkzeuge/preise.py --pruefen`: Preise stimmen überein.
- Nichts gepostet, nichts committet.

## Plan der Woche
| Zeit | Format | Inhalt | Dateien |
|---|---|---|---|
| Di 01.12. 18:00 | Story | Dezember-Check Winterdienst (DM A/B/C) | `grafiken/2026-KW49/story-1-winter-check/folie-01.png` |
| Di 01.12. 18:02 | Story | Winterdienst ab 125 € (netto + brutto privat) | `grafiken/2026-KW49/story-2-winterdienst-preis/folie-01.png` |
| Di 01.12. 18:30 | Karussell 8 | 5 Fragen zur Räumpflicht + Standardpreise | `grafiken/2026-KW49/01-raeumpflicht-check/` |
| Mi 02.12. 18:00 | Story | Quiz Türschloss umlegbar? (DM A/B/C) | `grafiken/2026-KW49/story-3-quiz-umlegen/folie-01.png` |
| Do 03.12. 11:45 | Story | Auflösung „B: Nein“ + Ratgeber-Hinweis | `grafiken/2026-KW49/story-4-aufloesung/folie-01.png` |
| Do 03.12. 12:00 | Karussell 7 | Hausmeisterkosten umlegen (zum neuen Ratgeber) | `grafiken/2026-KW49/02-hausmeisterkosten-umlegen/` |
| Fr 04.12. 18:00 | Story | Wir suchen Verstärkung (Teaser) | `grafiken/2026-KW49/story-5-verstaerkung/folie-01.png` |
| Sa 05.12. 09:30 | Text-Reel | Wir suchen Verstärkung – Minijob/Teilzeit, ohne Lohnangaben | `grafiken/2026-KW49/03-verstaerkung-reel/reel.mp4` |
| So 06.12. 10:00 | Story | Schönen 2. Advent & Nikolaus | `grafiken/2026-KW49/story-6-advent/folie-01.png` |
| So 06.12. 17:00 | Karussell 8 | Advent im Treppenhaus: 5 Tipps + Preisbeispiel | `grafiken/2026-KW49/04-advent-treppenhaus/` |
| So 06.12. 17:30 | Story | Kontakt WhatsApp 05241 3389748 | `grafiken/2026-KW49/story-7-kontakt/folie-01.png` |

(Alle Pfade unter `marketing/instagram/`.)

## Preise (aus preisliste.json, Stand 25.11.2026)
- Winterdienst Standard: Bereitstellung 125 €, Streueinsatz 25 €, Räumen + Streuen bis 15 cm 53 € (bis 25 m) – netto zzgl. 19 % MwSt.; brutto 148,75 € / 29,75 € / 63,07 €.
- Treppenhaus: 12 € + 3 × 8 € = 36 € je Reinigung, ≈ 156 €/Monat netto; brutto 42,84 € bzw. ≈ 185,64 €.

## Was braucht Freigabe
- Die ganze Woche: „Instagram freigeben“ (Übersicht `marketing/instagram/2026-KW49-uebersicht.jpg`). Bei Freigabe nach Di 01.12. 20:30 müssen die ersten Zeiten verschoben werden (Einträge > 120 Min. verspätet werden nicht nachgeholt).
- Reel und Story 5 „Wir suchen Verstärkung“: nur, wenn die Stellen jetzt öffentlich ausgeschrieben werden sollen (Anzeigen in `personal/stellen/` sind noch Entwurf).
- Post 2 / Story 4 verweisen auf den Ratgeber „Hausmeisterkosten umlegen“ – sinnvoll erst, wenn die Webseite mit dem Ratgeber live ist.

## Fragen an den Inhaber
1. Kleinunternehmerregelung (§ 19 UStG)? Falls ja, muss „zzgl. 19 % MwSt.“ aus allen Preisgrafiken/Captions raus.
2. Stellen Minijob/Teilzeit jetzt ausschreiben?
3. Ist der Ratgeber bis Do 03.12. online?
4. Instagram-Handle / Konto für `posten.py` eingerichtet?

## Hinweis
- In `plan.json` stehen noch die Einträge vom 25.11. (`2026-11-25-*`) mit `status: geplant` und vergangenem Zeitpunkt. Die Feed-Caption dort nennt die Saisonpauschale (220 € + 9,50 €/m) als Hauptpreis – seit der Freigabe vom 25.11. ist das nur noch die Option, Standard ist Bereitstellung + je Einsatz. Vorschlag: diese Einträge nicht mehr freigeben bzw. auf `fehler`/entfernen (nicht von mir geändert).
