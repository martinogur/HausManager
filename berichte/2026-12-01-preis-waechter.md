# Preis-Wächter – 01.12.2026

## Anlass
Entscheidung des Inhabers (01.12.2026, wörtlich): „Die Anfahrt wird nur berechnet wenn ich es sage, also komplett raus lassen erstmal.“

## Alte → neue Regel
| | vorher | jetzt |
|---|---|---|
| Anfahrt Gütersloh bis 10 km | 14,50 € netto (17,26 € brutto), in Texten genannt | standardmäßig **nicht berechnet**, in Kundentexten nicht genannt |
| Anfahrt Umland 10–25 km | 36,50 € netto (43,44 € brutto), in Texten genannt | wie oben |
| Portal `einzelauftrag()` | schlug Anfahrt automatisch auf | Standard ohne Anfahrt, nur mit Schalter `anfahrt_berechnen=True` |

Die Sätze `anfahrt_zone1`/`anfahrt_zone2` bleiben in `portal/app/vertrieb/preisliste.json` als interne Werte für den Einzelfall. Alle anderen Preise sind unverändert.

## Geänderte Dateien
- **Preisliste:** `portal/app/vertrieb/preisliste.json`: `stand` auf 2026-12-01, Freigabe „2026-12-01: Inhaber – Anfahrt standardmäßig nicht berechnen, nur nach seiner Ansage“, neues Feld `anfahrt` (`standard_berechnen: false` + Hinweis), sieben neue Muster in `veraltete_preise` (z. B. „zzgl. … Anfahrt“, Anfahrt mit 14,50/36,50/17,26/43,44, „Anfahrtszone“, „Anfahrt nach Entfernung“)
- **Werkzeug/Profil:** `werkzeuge/preise.py` (Anfahrt-Zeile hängt jetzt vom Feld `anfahrt.standard_berechnen` ab), `firma/profil.md` (PREISE-Block neu erzeugt)
- **Webseite:** `webseite/build.py` (Anfahrt bei Kleinreparaturen netto und brutto entfernt), `webseite/public/kleinreparaturen-guetersloh.html` (neu gebaut), `webseite/freigabe/aenderungen.md`, `webseite/freigabe.py` (offene Anfahrt-Frage gestrichen), `webseite/freigabe/index.html`
- **Portal:** `vertrieb/kalkulation.py`, `vertrieb/tests/test_fachlogik.py`, `vertrieb/region.py` (nur Docstring), `vertrieb/scoring.py` (Begründungstexte ohne „Anfahrtszone“), `stammdaten/management/commands/testdaten.py` (Demo-Rechnung ohne Anfahrt, Katalogeinträge ANF-* als „nur nach Ansage Inhaber“ gekennzeichnet)
- **Angebote:** `vorlagen/01-objektbetreuung-rahmenvertrag.md`, `vorlagen/05-einzelauftrag.md` (Anfahrt-Position entfernt, Positionen neu nummeriert), `leistungsverzeichnisse.md`, `upsell-liste.md`, `preisrechner.md` (Anfahrt-Zeile: „Standard: keine – nur nach Absprache“, 0 €; Beispiel Kleinreparatur 45 Min. jetzt 40,50 € netto / 48,20 € brutto), `preisrechner.csv` (nur Hinweistext X1, da es dort keine Formelzeile für die Anfahrt gibt; Formeln unverändert)
- **Akquise (alles Entwürfe, nichts davon ist verschickt):** Briefe L032, L053, L061, L064; E-Mails L032, L064; Einladungen E014, E015 + `uebersicht.md` (Zeichenzahlen angepasst); `leads/email-erlaubt.md`
- **Marketing:** `marketing/whatsapp/automatische-nachrichten.md` (/preis, Katalog Kleinreparaturen und Objektkontrolle), `marketing/instagram/2026-KW49.md`, `marketing/facebook/2026-KW49.md` (interne Preisnotiz), `marketing/seo/keywords.md`
- Bewusst unverändert: `akquise/anrufliste.md` („kurze Anfahrt“ als Nähe-Argument), `akquise/angebote/preiskalkulation.md` und `preiskalkulation_erzeugen.py` (interne Herleitung der Sätze), `leads/leads.csv` (Spalten und Inhalt der Leadliste). Keine Instagram- oder Facebook-Grafik nennt die Anfahrt, deshalb wurde nichts neu gerendert.

## Prüfungen
- `python3 werkzeuge/preise.py --pruefen`: „Preise stimmen überein“, keine Warnungen
- Portal `pytest -q`: 222 bestanden; `bash portal/db/tests/run.sh`: alle Tests bestanden
- Instagram-Tests: 18 bestanden
- `python3 akquise/brief_pdf.py`: 65 Briefe, keiner ZU LANG

## Braucht Freigabe
- **Webseite:** neue Version (Kleinreparaturen ohne Anfahrt) liegt in der Freigabe-Übersicht `webseite/freigabe/index.html`. Live geht sie erst, wenn der Inhaber „Webseite freigeben“ schreibt.
- WhatsApp-Schnellantwort /preis und Katalog: neue Texte erst nach Freigabe in WhatsApp Business übernehmen.
- Die angepassten Briefe, E-Mails und Einladungen bleiben Entwürfe.

## Fragen an den Inhaber
- Sollen die Kundentexte aktiv „keine Anfahrtskosten“ sagen? Derzeit wird die Anfahrt einfach nicht erwähnt, weil Sie sie im Einzelfall doch berechnen wollen.
- E014 Spenge (ca. 26 km) und E015 Bad Rothenfelde (ca. 25 km): Lohnt sich die Entfernung ohne Anfahrtsgeld? Bitte vor dem Absenden entscheiden.
- Vorlagen und Preisrechner nennen weiter „Preisliste, Stand 25.11.2026“. Die Beträge sind gleich geblieben, deshalb wurde das Datum nicht geändert.
