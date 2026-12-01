# Bericht akquise-texter – 01.12.2026 (Dienstag)

## Was wurde gemacht
- Gelesen: `CLAUDE.md`, `firma/profil.md`, `portal/app/vertrieb/preisliste.json` (Stand 25.11.2026), `leads/leads.csv`, `leads/adressen.csv`,
  `berichte/2026-12-01-lead-finder.md`, `berichte/2026-11-30-qualitaets-pruefer.md` (Regeln), Muster-Briefe L053 und L055, `berichte/wochenplan.md`.
- Impressum bzw. Webseite der drei neuen Leads nochmals geprüft (01.12.2026): Anschriften stimmen mit `leads/adressen.csv` überein.
  StadtBlick nennt im Impressum nur „Inhaber: Böttger“. Trialog nennt keinen Ansprechpartner für die Hausverwaltung.
- **3 Briefe** mit LinkedIn-Text und Nachfass (Tag 7 Anruf, Tag 14 Postkarte „Winter“, Tag 30 Saisonangebot):
  - `akquise/briefe/L063-asset-gruppe.md`: z. Hd. David Severins (GF). Konkreter, sachlicher Bezug auf die Kökerstraße 6–8 (28 Wohnungen + Gewerbe). Angebot: Pilotobjekt mit kostenloser Besichtigung. Der Award wird bewusst nicht erwähnt.
  - `akquise/briefe/L064-trialog-hausverwaltung.md`: An den Bereich Hausverwaltung, „Sehr geehrte Damen und Herren“. Bezug auf den Verwalterwechsel zum Jahresende und auf Neubauten bis zum Regelbetrieb (laut Webseite). Den Zustand bei der Übernahme halten wir per Objektkontrolle mit Fotoprotokoll fest.
  - `akquise/briefe/L065-stadtblick-hausverwaltung.md`: z. Hd. Geschäftsleitung, „Sehr geehrte Damen und Herren“, weil das Impressum keinen Vornamen und keine Anrede nennt. Kernaussage: ein Ansprechpartner für alle Gemeinschaften. **Rietberg nennen wir bewusst nicht**, weil das Einsatzgebiet noch offen ist.
- **Je Brief höchstens eine Preisangabe** aus der Preisliste, netto zzgl. 19 % MwSt.:
  - L063: Winterdienst, 125 € Bereitstellung + 25 € je Streueinsatz bis 25 m
  - L064: Objektkontrolle mit Fotoprotokoll, 27 € zzgl. Anfahrt
  - L065: Treppenhaus, Beispiel aus der Preisliste ≈ 156 €/Monat
- Einheitlich in allen Texten: „Sichtkontrolle bei jedem Einsatz inklusive“, „Auffälligkeiten melde ich Ihnen direkt“, Reaktion innerhalb von 24 Stunden, Mo–Sa 7–20 Uhr. Es gibt kein „sofort“, „kurzfristig“ oder „bevor Mieter anrufen“, keine Uhrzeiten und keine Referenzen.
- **3 E-Mail-Dateien** `akquise/emails/L063-…`, `L064-…`, `L065-…`:
  - Fassung A gilt nach einer dokumentierten Einwilligung im Telefonat und enthält einen Abmeldehinweis.
  - Fassung B gilt nach einer Antwort auf den Brief.
  - Beide Fassungen haben einen Hinweis auf § 7 UWG und den Status `entwurf`.
- `akquise/anrufliste.md`: Abschnitt „Ergänzung 01.12.2026“ mit Nr. 63–65 (Tag 7, kein Sofort-Anruf).
- `leads/leads.csv`: L063–L065 haben jetzt `entwurf_fertig` und einen `naechster_schritt` ohne Semikolon. Alle Zeilen haben 16 Felder.
- PDF: `python3 akquise/brief_pdf.py L063 L064 L065` erzeugt 3 Seiten ohne ZU LANG und ohne Platzhalter. Daraus ist `akquise/briefe/pdf/neue-briefe-2026-12-01.pdf` entstanden. Danach wurden alle Briefe neu erzeugt: `alle-briefe.pdf` hat jetzt 65 Seiten, kein ZU LANG.
- `werkzeuge/preise.py --pruefen`: Die Preise stimmen überein. Es wurde nichts versendet und nichts committet.

## Zur Freigabe
- Briefe L063, L064, L065 (`akquise/briefe/pdf/neue-briefe-2026-12-01.pdf`). L063 darf laut Lead-Finder vor den offenen Etappen raus.
- E-Mail-Vorlagen L063–L065: nur wenn die Voraussetzung erfüllt ist.

## Anrufliste heute (Di 01.12.)
Für Etappe 1 ist noch kein Versand bestätigt (in leads.csv kein `angeschrieben`). Deshalb gibt es noch keine Tag-7-Anrufe. Die Spalte „Ergebnis“ ist auch für die Anrufe vom Montag leer.

| # | ID | Firma | Telefon | Aufhänger |
|---|---|---|---|---|
| 1 | L009 (A) | Hausverwaltung Santak, Rheda-Wiedenbrück | 05242 404641 | Objekte in Rheda, Gütersloh und Rietberg, fester Ansprechpartner, Reaktion binnen 24 h (nur falls Mo nicht erreicht. Keine Bewertungen ansprechen) |
| 2 | L036 (C) | compassio Seniorenresidenz Verl | 05246 9060-200 | Wer entscheidet über Winterdienst und Außenanlagen, das Haus vor Ort oder die Zentrale? (Der Brief geht Mi in Etappe 2 raus, deshalb heute klären) |
| 3 | L051 (C) | Imran Immobilien, Rheda-Wiedenbrück | 05242 44754 (Siman Imran) | Halten Sie selbst Mehrfamilienhäuser in Rheda oder Gütersloh? Nach dem Ankauf übernehmen wir Treppenhaus, Tonnen und Winterdienst. |
| 4 | L017 (C) | HVG Verwaltungsgesellschaft, Rheda-Wiedenbrück | 05242 57248 | Verwalten Sie Objekte, für die Sie einen zuverlässigen Hausmeister aus der Region brauchen? |
| 5 | L010 (B) | Dari Immobilien, Gütersloh | 05241 6014999 (Simon Dari) | Von Inhaber zu Inhaber: Ihr Notfalldienst bis 20 Uhr, wir sind Mo–Sa 7–20 Uhr erreichbar (nur falls Mo nicht erreicht) |

Reserve: L011 Müller 05241 35507 / 0170 5521638. L018 E+S 05247 9256-250 nur bei Ja zu Frage 7 (Kooperation).

## Fragen an den Inhaber
1. **Anrufe vom Montag (L009, L010, L011):** Bitte die Ergebnisse in `akquise/anrufliste.md` eintragen. Sonst können wir den 2. Versuch nicht planen.
2. **Etappe 1 versendet?** Bitte das Versanddatum melden. Erst dann setzen wir den Status `angeschrieben`, und die Tag-7-Anrufe können ab 07.12. starten.
3. **L065 StadtBlick:** Ab wann gehört Rietberg zum Einsatzgebiet? Der Umkreis ist weiter `[OFFEN]`. Vor- und Nachname der Inhaberin bzw. des Inhabers erfragen wir beim Anruf.
4. **L063 Asset:** Ist der Brief an David Severins recht? Er steht als erster GF in der Leadliste. Wer für die Verwaltung zuständig ist, ist öffentlich nicht genannt.
