# Preis-Wächter – 02.12.2026

## Anlass: Entscheidungen des Inhabers vom 02.12.2026
1. **Gebäudekontrolle:** „Gebäudekontrolle ist dabei, sobald irgendwas anderes zum Auftrag kommt. Kommt nichts in Auftrag, nur die Kontrolle, gibt es den Pauschalpreis von 27 €.“
   Einheitliche Formulierung jetzt überall: **„Gebäudekontrolle mit Fotoprotokoll inklusive bei jedem Auftrag (z. B. Treppenhaus, Winterdienst, Garten, Mülltonnen, Reparaturen). Nur Kontrolle ohne weiteren Auftrag: 27 € netto pauschal (32,13 € inkl. MwSt.).“**
   Sie ersetzt „Sichtkontrolle bei jedem Einsatz inklusive, Objektkontrolle mit Fotoprotokoll als eigener Termin“.
2. **Winterdienst:** „werktags bis 7 Uhr geräumt und gestreut“ ist bestätigt und darf beworben werden. Andere Uhrzeiten werden nicht zugesagt.
3. **Kennenlern-Angebot:** kostenlose Probereinigung eines Treppenhauses bei Anfrage bis 31.01.2027. Es gilt für Hausverwaltungen, WEGs (auch selbstverwaltete) und private Vermieter, die ihre Häuser selbst verwalten. Bedingung bisher „1 Treppenhaus je Verwaltung“, jetzt „1 Treppenhaus je Auftraggeber“.

## Alte → neue Regel
| | vorher | jetzt |
|---|---|---|
| Kontrolle bei laufendem Auftrag | Sichtkontrolle inklusive; Objektkontrolle mit Fotoprotokoll 27 € je Begehung extra | Gebäudekontrolle mit Fotoprotokoll **inklusive (0 €)** |
| Nur Kontrolle, kein weiterer Auftrag | 27 € netto je Begehung | **27 € netto pauschal** (32,13 € inkl. MwSt.), Betrag unverändert |
| Portal `kalkulation.kontrolle()` | immer 27 € × Kontrollen/Monat | 0 €, sobald Treppenhaus, Mülltonnen, Garten oder Winterdienst dabei ist; 27 € nur ohne weitere Leistung. Die Arbeitszeit zählt weiter zu den Selbstkosten |

**Folge für Richtpreise mit monatlicher Kontrolle (−27 €/Monat netto):**
| Beispiel | vorher | jetzt |
|---|---|---|
| MFH 6 WE, alle Bausteine, Winterdienst-Saisonpauschale verteilt | 359,98 € netto (428,38 € brutto) | **332,98 € netto (396,25 € brutto)** |
| Monatspauschale ohne Winterdienst | 321,85 € | **294,85 €** |
| Wohnanlage 12 WE / Anlage 24 WE | ca. 471 € / 799 € | **ca. 444 € / 772 €** |
| Paket 2 / Paket 3 (`paket_angebot.py`) | 321,85 € / 359,98 € | **294,85 € / 332,98 €** (Pakete enthalten keine eigene Monatskontrolle mehr, Kontrolle inklusive) |

## Geänderte Dateien
- **Preisliste und Werkzeug:** `portal/app/vertrieb/preisliste.json`: `stand` 2026-12-02, Freigabe „2026-12-02: Inhaber – Gebäudekontrolle … inklusive bei jedem Auftrag; nur Kontrolle ohne weiteren Auftrag 27 € netto pauschal (Betrag unverändert)“, neuer Block `kontrolle` (Regel + Hinweis), 4 neue Muster in `veraltete_preise` („Sichtkontrolle … inklusive/bei jedem/dabei/ohne Befund“, „bei jedem Einsatz … Sichtkontrolle“, „Kontrolle … als eigener Termin“, „Kontrolle … 27 € je Begehung/Kontrolltermin“). „Kontrolle mit Protokoll inklusive“ ist **kein** Muster und gilt damit als korrekt. Ausnahme ergänzt: `akquise/einladungen/E001-fedder-zuenkler.md` (am 24.11. per E-Mail versendet, laut `berichte/2026-12-02-mac-stand.md`, daher als Dokument unverändert). `werkzeuge/preise.py`: neue PREISE-Zeile mit netto + brutto.
- **Profil:** `firma/profil.md`: PREISE-Block neu erzeugt; von Hand geändert: Leistungen (Gebäudekontrolle, Winterdienst bis 7 Uhr werktags, Kennenlern-Angebot mit Zielgruppe) und Stärken.
- **Webseite:** `webseite/build.py` (alle Kontrolle-Stellen; Karte heißt jetzt „Gebäudekontrolle“ mit „27 € netto pauschal, nur Kontrolle ohne weiteren Auftrag“ und „privat 32,13 €“; Winterdienst „werktags bis 7 Uhr“ in Kurztext und Leistungsumfang; Kennenlern-Angebot auf der Startseite im Abschnitt „Für Hausverwaltungen & WEGs“ und als Hinweis auf „Für Hausverwaltungen“), `webseite/public/*` neu gebaut, `webseite/freigabe.py` (offene Kontrolle-Frage gestrichen), `webseite/freigabe/aenderungen.md` (3 neue Punkte), Freigabe-Übersicht `webseite/freigabe/index.html` neu (Prüfung ok, Handy 390 px ohne Überbreite, Desktop 1366 px; geänderte Abschnitte zusätzlich als Bild geprüft).
- **Portal:** `vertrieb/kalkulation.py` (Regel oben), `vertrieb/tests/test_fachlogik.py` (Beispiele 333/444/772 € + neuer Test für inklusive bzw. Pauschale), `agenten/tests/test_ablaeufe.py` (Angebot Treppenhaus + Kontrolle = 156,00 € statt 183,00 €), `agenten/team/vertrieb.py` und `agenten/team/marketing.py` (Texte), `stammdaten/management/commands/testdaten.py` (Katalog OK-KONTROLLE: „nur Kontrolle ohne weiteren Auftrag (sonst inklusive)“, pauschal), `templates/cockpit/angebot_rechner.html` (Feldbeschriftung). Kein Datenmodell geändert.
- **Angebote:** `akquise/angebote/paket_angebot.py`, `objekt_angebot.py` (Texte; Kontrolle nicht mehr als 27-€-Zusatz angeboten), `preisrechner.md` (Sätze, Beispielrechnung, Richtwerte), `preisrechner.csv` (E12/S16/R7: Formel `=C13*C33*((C14+C15+C16+C17)=0)`, also 0 €, sobald eine andere Leistung gewählt ist; Hinweis X1), `leistungsverzeichnisse.md`, `upsell-liste.md`, `vorlagen/01-objektbetreuung-rahmenvertrag.md` (Pos. 5 Kontrolle inklusive, alte Pos. 6 „27 € je Begehung“ entfällt), `vorlagen/03-…`, `vorlagen/04-…`. Bereits erstellte Kundenangebote wurden nicht angefasst.
- **Akquise (nur Entwürfe, laut `berichte/2026-12-02-zusammenfuehrung.md` ist keiner davon versendet):** 49 Briefe und 43 E-Mails in `akquise/briefe/`, `akquise/emails/`, `akquise/nachfass-serie.md`, Einladungen E002, E003, E004, E005, E006, E007; `akquise/telefonleitfaden.md` (Kontrolle, „werktags bis 7 Uhr“ als einzige Räumzusage, Kennenlern-Satz mit Zielgruppe, Pauschale netto/brutto), `akquise/anrufliste.md` (L053, L055 und Hinweise zur Uhrzeit). `python3 akquise/brief_pdf.py`: 67 Briefe, **keiner ZU LANG**.
- **Marketing:** `marketing/whatsapp/automatische-nachrichten.md` (/winter, /objekt, neue Schnellantworten /kontrolle und /probe, Katalog), `marketing/seo/google-profil.md` (Beschreibung 653 Zeichen, Leistung, FAQ 3 und 5, Beitrag 3, Beitrag 5 mit 7 Uhr, Regelblock), `marketing/seo/keywords.md`, `marketing/online-werbeplan.md` (Regeln, Beschreibung, Leistungen/Preistabelle, G1, G2, G3 mit Kennenlern-Angebot, G4 als „nur Kontrolle“-Fall), `marketing/facebook/seite.md`, `marketing/facebook/2026-KW49.md/.json`, `marketing/instagram/profil.md` (Bio-Variante B dabei auf 147 Zeichen gekürzt, sie war schon vorher über 150), `marketing/instagram/2026-KW49.json`, `fuer-mac/2026-KW49-50/` (beitraege.json, storys.json, plan.md), `werbung/2026-12-reichweite/` (anzeigen.json, kampagne.md; Motiv 2 „Für Hausverwaltungen, WEGs & private Vermieter“), Veraltet-Hinweise in `werbung/kampagne.md`, `werbung/anzeigen.json`, `werbung/grafiken/anzeigen/VERALTET.txt` (der alte Grund war durch die Entscheidung überholt).
- **Grafiken neu gerendert (`grafik.py`, nur betroffene Posts):** fuer-mac Beiträge 01, 03, 06 und Story 08-1; Reichweite Motiv 1 (Feed, Story, Reel), Motiv 2 (Feed, Story, Reel), Motiv 3 Reel; Instagram KW49 „Advent im Treppenhaus“ Folie 5; Facebook KW49 „Advent“ Folie 5. Übersichtsbilder aktualisiert: `fuer-mac/2026-KW49-50/uebersicht.jpg`, `werbung/2026-12-reichweite/uebersicht.jpg`, `marketing/instagram/2026-KW49-uebersicht.jpg`.
- `PROJECT_MASTERPLAN.md` (Beispielwerte 333/444/772 €).
- **Bewusst unverändert:** `akquise/angebote/preiskalkulation.md` und `preiskalkulation_erzeugen.py` (freigegebene Herleitung vom 24.11.), bereits gepostete KW48-Beiträge („Gebäudekontrolle mit Protokoll inklusive“ ist jetzt richtig), E001 (versendet), Stellenanzeigen/Karriere („Objektkontrollen mit Fotoprotokoll“ als Aufgabe für Mitarbeitende, kein Kundenversprechen), interne Notizen in `leads/leads.csv`.

## Prüfungen
- `python3 werkzeuge/preise.py --schreiben` und `--pruefen`: „Preise stimmen überein“, **keine Warnungen**.
- Portal `pytest -q` (Postgres lokal gestartet, Rolle `hh`/DB `hh_dev` neu angelegt): **241 bestanden, 1 fehlgeschlagen**: `vertrieb/tests/test_dienste.py::test_bestand_importieren_ist_idempotent`. Der Test erwartet für L001 den Status `kontakt_geplant`. `leads/leads.csv` führt L001 seit dem Commit f8d00ce aber als „angeschrieben“ (Import → `qualifiziert`). Der Test schlägt auch auf dem unveränderten Stand HEAD fehl, mit den Preisänderungen hat er nichts zu tun. Zuständig ist `portal-entwickler`.
- `bash portal/db/tests/run.sh`: alle Tests bestanden.
- Instagram-Tests (`python3 -m unittest discover -s marketing/instagram/tests`): 18 bestanden.

## Braucht Freigabe des Inhabers
- **Webseite:** neue Version gebaut, Freigabe-Übersicht `webseite/freigabe/index.html` ist erstellt. Live erst nach „Webseite freigeben“.
- Alle geänderten Entwürfe (Briefe, E-Mails, Einladungen, WhatsApp, Google, Facebook, Instagram, Anzeigen) bleiben Entwürfe. Nichts ist verschickt, veröffentlicht oder committet.

## Fragen an den Inhaber
1. **Zusätzliche Kontrolltermine bei laufendem Auftrag** (z. B. eine monatliche Begehung zusätzlich zur Reinigung): sind die auch inklusive? Das Portal rechnet sie zurzeit mit 0 € und zählt die Arbeitszeit als Kosten. Dadurch fallen die Margen der Beispielobjekte unter das Ziel von 8 % (2,8 / 4,8 / 7,2 %). In Vorlagen und Texten werden zusätzliche Termine deshalb nicht mehr angeboten.
2. Kennenlern-Angebot: Passt „1 Treppenhaus je Auftraggeber“ als Bedingung?
3. Weiter offen: Kleinunternehmerregelung § 19 UStG (alle Bruttopreise rechnen mit 19 %).

## Nebenbefund (nicht geändert)
- `portal/app/agenten/team/marketing.py` schreibt in Social-Texten „Gütersloh & 30 km Umkreis“. Laut Profil sind es ca. 25 km. Das gehört nicht zur Preisfrage und ist offen für `portal-entwickler`.
