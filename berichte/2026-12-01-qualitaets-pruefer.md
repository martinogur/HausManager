# Bericht qualitaets-pruefer – 01.12.2026

Geprüft: neue Akquise-Entwürfe L063–L065 (3 Briefe, 3 E-Mail-Vorlagen), `akquise/anrufliste.md` (Nr. 63–65),
`leads/leads.csv` (Zeilen L063–L065). Grundlage: `CLAUDE.md`, `firma/profil.md`, `portal/app/vertrieb/preisliste.json`
(Stand 25.11.2026), gleiche Maßstäbe wie am 30.11.2026. Die Quellen der Leads (Impressum, Startseite, Projekt- bzw.
Hausverwaltungsseite) habe ich heute selbst abgerufen und mit den Angaben verglichen.
Nichts versendet und nichts committet.

## Ampel

| Bereich | Ampel | Kurz |
|---|---|---|
| Fakten/Preise | grün (nach Korrektur) | Es gibt zwei Preisangaben. L063 nennt den Winterdienst mit 125 € Bereitstellung + 25 € je Streueinsatz bis 25 m (netto zzgl. 19 % MwSt.). L064 nennt die Objektkontrolle mit Fotoprotokoll für 27 € (netto zzgl. MwSt. und Anfahrt). L065 nennt das Treppenhaus-Beispiel mit ca. 156 €/Monat netto. Alle drei Angaben stimmen mit der Preisliste überein. Es gibt keine erfundenen Referenzen, Zertifikate oder Versicherungen. Die Lead-Fakten sind mit der Quelle belegt: Asset „seit 2001“, „erwerben, entwickeln und verwalten“, Kökerstraße 6–8 mit 28 Wohnungen und Gewerbe, Callwey Award 2025. Bei Trialog stehen „Wechsel zum Jahresende möglich“, Neubau bis Regelbetrieb, „klare Fristen … dokumentiert“ und die Geschäftsführer im Impressum. Bei StadtBlick stehen „Inhaber: Böttger“, Einzelunternehmen und die Orte auf der Webseite. In L063 habe ich „sitzt ebenfalls in Gütersloh“ korrigiert, weil die Asset Gruppe in Rheda-Wiedenbrück sitzt. |
| Einheitliche Versprechen | grün | Überall steht „Sichtkontrolle bei jedem Einsatz inklusive, Auffälligkeiten melde ich Ihnen direkt“. Das Fotoprotokoll gibt es nur als eigenen Termin. Überall steht „Reaktion innerhalb von 24 Stunden“ und Mo–Sa 7–20 Uhr. Beim Winterdienst steht „Sie können jederzeit nachweisen …“. Es gibt kein „bevor Mieter anrufen“, kein „sofort“ und kein „in 24 h vor Ort“. |
| Recht UWG/DSGVO | grün (nach Korrektur) | Die E-Mails gibt es nur als Fassung A (nach dokumentierter Einwilligung, mit Abmeldehinweis) oder als Fassung B (Antwort auf den Brief), jeweils mit Hinweis auf § 7 UWG. Alle drei Leads haben 16 Felder. Es gibt nur geschäftliche Kontaktdaten aus Impressum oder Webseite. Bei L063 hatte die Gelbe-Seiten-/JACASA-Quelle kein Abrufdatum, das ist ergänzt. Die Pflichtangaben (Martin Ogur und Anschrift) stehen in allen Briefköpfen und Signaturen. Bei L063 wird der Award bewusst nicht im Brief genannt, das ist in Ordnung. |
| Begründungen (Spalte grund) | grün (nach Korrektur) | Bei L065 stand „wächst gezielt … – genau unser Einsatzgebiet“. Die Webseite sagt nur „streben wir an“, und Rietberg ist beim Einsatzgebiet offen. Der Text ist jetzt sachlich formuliert. Bei L065 stand außerdem im Feld position „Inhaberin laut Impressum“. Im Impressum steht aber nur „Inhaber: Böttger“, ohne Geschlecht. Das Feld ist jetzt richtiggestellt. L063 und L064 sind belegt. |
| Sprache | grün | Durchgehend „Sie“. Keine Rechtschreibfehler gefunden. Bei L064 und L065 steht „Sehr geehrte Damen und Herren“, weil kein namentlicher Ansprechpartner bzw. keine gesicherte Anrede bekannt ist. Bei L063 steht „Sehr geehrter Herr Severins“, das ist im Impressum belegt. |
| Technik/PDF | grün | `brief_pdf.py`: 3 neue Briefe in `akquise/briefe/pdf/neue-briefe-2026-12-01.pdf` (3 Seiten), 65 Briefe insgesamt. Kein „ZU LANG“ und keine Platzhalter im PDF, das Datum wird eingesetzt. `preise.py --pruefen`: Preise stimmen überein. Die Anrufliste Nr. 63–65 passt zu Prio, Telefon und Kanal in der Leadliste. |

## Direkt korrigiert
- **Brief L063:** „Hausmeister Helden sitzt ebenfalls in Gütersloh“ ist jetzt „Hausmeister Helden sitzt in Gütersloh“. Grund: Der Empfänger sitzt in Rheda-Wiedenbrück, nur das Objekt liegt in Gütersloh.
- **`leads/leads.csv` L063 (quelle):** Das Abrufdatum gilt jetzt für alle Quellen, also auch für Gelbe Seiten/JACASA: „… (alle abgerufen 01.12.2026)“.
- **`leads/leads.csv` L065 (position):**
  - Alt: „Inhaberin laut Impressum (Böttger)“.
  - Neu: „Inhaber/in laut Impressum („Inhaber: Böttger“), L. Böttger laut Startseite zertifizierte Immobilienverwalterin“.
- **`leads/leads.csv` L065 (grund):**
  - Alt: „… gezielt … wächst … – genau unser Einsatzgebiet“.
  - Neu: „laut Webseite tätig in … nennt dort keinen Hausmeister- oder Dienstleisterpartner – bis auf Rietberg (Einsatzgebiet offen) alles im Kreis Gütersloh in unserer Nähe“.
- Alle Zeilen der Leadliste haben weiter 16 Felder. Die PDFs habe ich danach neu erzeugt.

## Offen / Fragen an den Inhaber
1. **Einsatzgebiet (weiter offen):** L065 nennt im Brief Gütersloh, Verl, Rheda-Wiedenbrück, Harsewinkel und Herzebrock-Clarholz. Rietberg ist bewusst weggelassen. Alle diese Orte stehen im Vorschlag des Profils, der Umkreis ist aber weiter `[OFFEN]`. Bitte mit der Frage 1 vom 30.11. entscheiden.
2. **L063 Asset Gruppe:** Der Brief geht davon aus, dass die Gruppe die Kökerstraße selbst verwaltet. Die Webseite sagt das allgemein („erwerben, entwickeln und verwalten“), aber nicht ausdrücklich für dieses Objekt. Wenn beim Anruf eine externe Verwaltung genannt wird, soll der Brief an diese Verwaltung gehen. Sonst bleibt alles wie geplant. Kein Handlungsbedarf vor dem Versand.
3. **L064 Trialog:** Trialog ist zugleich Makler- und Versicherungsgruppe. Im Brief steht „Bereich Hausverwaltung“ ohne Namen. Bitte beim Anruf die zuständige Person erfragen.
4. **L065 StadtBlick:** Vorname und Anrede der Inhaberin bzw. des Inhabers sind nicht gesichert. Deshalb steht dort „Sehr geehrte Damen und Herren“. Bitte beim Anruf erfragen.

## Zur Freigabe
- Briefe L063–L065 (PDF: `akquise/briefe/pdf/neue-briefe-2026-12-01.pdf`, 3 Seiten). Vorbehalt: Frage 1 (Einsatzgebiet) für L065.
- E-Mail-Vorlagen L063–L065: nur nach dokumentierter Einwilligung (Fassung A) oder Antwort auf den Brief (Fassung B).
- LinkedIn-Kurztexte in den Briefdateien: nur nach Freigabe und nur an geschäftliche Profile.
