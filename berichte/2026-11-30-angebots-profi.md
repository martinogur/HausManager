# Bericht angebots-profi – 30.11.2026 (Wochenlauf KW49)

## Was wurde gemacht
Ich habe alle Vorlagen, Leistungsverzeichnisse, den Rahmenvertrag, den Preisrechner und die Upsell-Liste mit
`portal/app/vertrieb/preisliste.json` abgeglichen (Stand 25.11.2026, Freigaben vom 24. und 25.11.).
Eigene Preise habe ich keine eingeführt. Alle Beträge kommen aus der Preisliste.

| Datei | Anpassung |
|---|---|
| `vorlagen/01-objektbetreuung-rahmenvertrag.md` | Winterdienst-Hinweis: Standard ist jetzt Bereitstellung 125 € + je Einsatz (25 € / 53 €, Meterzuschlag, über 15 cm 53,50 €/h). Die Saisonpauschale 220 € + 9,50 €/m steht als Option. Hecke nur bis 1,5 m zum Meterpreis, darüber nach Aufwand (53,50 €/h + 15 € Entsorgung). Gartenpreise sind als Richtwert gekennzeichnet, Festpreis nach Besichtigung. |
| `vorlagen/02-winterdienst-saisonvertrag.md` | Preisteil neu: Variante 1 Standard (Bereitstellung + je Einsatz, Abrechnung laut Einsatzprotokoll), Variante 2 Option Saisonpauschale. Die Sätze „Pauschale unabhängig vom Schneefall“ und „anteilig bei Abschluss in der Saison“ gelten nur noch für Variante 2. Dokumentation: Das Protokoll ist bei Variante 1 die Abrechnungsgrundlage. |
| `vorlagen/03-gartenpflege-jahresvertrag.md` | „Heckenschnitt bis 2,5 m“ korrigiert auf 1,5 m. Neue Pos. 4a: Hecke über 1,5 m nach Aufwand. Faustregel 0,30–0,40 €/m²/Monat **nicht gelöscht**, aber als „Richtwert, Angebot nach Besichtigung“ und [OFFEN] gekennzeichnet. Pflegekalender Juni mit Hinweis auf § 39 BNatSchG ergänzt. |
| `vorlagen/04-…`, `05-…` | nur den Stand der Preisliste auf 25.11.2026 gesetzt, die Preise stimmen |
| `leistungsverzeichnisse.md` | Winterdienst nach Standard und Option, Hecke bis 1,5 m, Faustregel als Richtwert gekennzeichnet, Kontrollgang „in Bereitstellung enthalten“ |
| `upsell-liste.md` | Preisbasis Winterdienst (Standard und Option) und Garten (Hecke, Richtwert) |
| `preisrechner.md` | Winterdienst-Zeile aufgeteilt in Standard und Option. Das Beispiel „alles zusammen“ ist jetzt als Rechnung mit Saisonpauschale beschriftet. Hecke und Faustregel angepasst. |
| `preisrechner.csv` | Hecke 1,5 m, S5/S6/R9/R12 als „Option Saisonpauschale“ beschriftet. Neue Zeilen S18–S22 und R15–R17 für den Standard (Bereitstellung, Preis je Streu- und je Räumeinsatz mit Meterzuschlag). Die neuen Zeilen stehen am Ende, deshalb bleiben die Bezüge der bestehenden Formeln gleich. |
| `paket_angebot.py`, `objekt_angebot.py` | Nur Texte geändert: Hecke bis 1,5 m, Winterdienst Standard und Option, Paket 3 als „Saisonpauschale“ benannt, Stand der Preisliste 25.11., FREIGABE-Notiz „vom Inhaber freigegeben 25.11.“ statt „neu zur Bestätigung“. Die Rechenlogik ist unverändert. |

Objektkontrolle (27 € eigener Termin, Sichtkontrolle inklusive) war überall schon richtig.

## Prüfungen
- `python3 werkzeuge/preise.py --pruefen`: „Preise stimmen überein“, keine Fehler und keine Warnungen.
- Für `objekt_angebot.py` und `paket_angebot.py` gibt es keine eigenen Tests. Ein Rauchtest mit Beispieldaten ist
  gelaufen: Paketpreise 226,34 / 321,85 / 359,98 € netto, gleich wie im Preisrechner. Winterdienst-Staffel 125 / 25 / 53 €.
- `pytest -q` in `portal/app` lässt sich hier nicht ausführen, weil Django in der Umgebung fehlt. Am Portal habe ich nichts geändert.
- Nichts committet.

## Braucht Freigabe
- Alle geänderten Vorlagen sind Entwürfe. **Vor Verwendung rechtlich prüfen lassen.**

## Fragen an den Inhaber
1. Soll die Garten-Faustregel 0,30–0,40 €/m²/Monat in Angeboten überhaupt genannt werden? Sie ist jetzt nur als Richtwert gekennzeichnet.
2. Winterdienst Standard: Wird die Bereitstellung (125 €) bei Abschluss während der Saison voll oder anteilig berechnet?
3. Paket 3 in `paket_angebot.py` rechnet den Winterdienst weiter als Saisonpauschale, weil ein fester Monatspreis
   sonst nicht möglich ist. Ist das so gewollt, oder soll Paket 3 die Bereitstellung plus „Einsätze nach Protokoll“ zeigen?
4. `objekt_angebot.py` schreibt in Kundenangebote „Wir übernehmen die Räum- und Streupflicht“. Die Betriebshaftpflicht
   mit Winterdienst ist aber noch [OFFEN]. Laut Vorlage 02 darf die Pflicht ohne Versicherungsnachweis nicht übernommen werden.
   Bitte die Versicherung bestätigen, sonst muss der Satz entfernt werden.
5. Weiter offen wie bisher: Kleinunternehmerregelung § 19 UStG, Zahlungsziel, Laufzeiten und Kündigungsfristen, Räumzeiten laut Satzung.

## Hinweis an andere Agenten (außerhalb meines Ordners, nicht geändert)
Dort steht der Winterdienst noch mit 220 € + 9,50 €/m als einziges Modell oder die Faustregel als Preis:
`akquise/briefe/L012-…`, `L022-…`, `akquise/emails/L012-…`, `marketing/facebook/2026-KW48.md`,
`marketing/instagram/2026-11-25-posten.md`, `marketing/seo/google-profil.md` (Garten „ca. 0,30–0,40 €“ als Preis),
`webseite/build.py` (Faustregel als Jahrespauschale). Prüfen sollen das `preis-waechter`, `akquise-texter`, die Social-Media-Agenten und `webseiten-bauer`.
Die Herleitung in `preiskalkulation.md` und `.xlsx` (Stand 24.11.) zeigt beim Heckenschnitt noch „bis 2,5 m“. Die Datei steht auf der Ausnahmeliste, deshalb habe ich sie nicht geändert.
