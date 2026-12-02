# Bericht qualitaets-pruefer – 02.12.2026

Geprüft habe ich die heute geänderten Dateien:
- Akquise: Briefe L057 (ergänzt), L066, L067; E-Mail-Vorlagen L066, L067; `akquise/anrufliste.md` (Nr. 31, 54, 66, 67); `leads/leads.csv` (L066, L067, dazu L032 und L057).
- Personal: `personal/stellen/aushilfe-minijob.md`, `personal/stellen/hausmeister-teilzeit.md`, `personal/kanaele.md`, `personal/pflichten.md`, `personal/entscheidungen-vor-veroeffentlichung.md`.
- Webseite: `webseite/public/karriere.html`.

Grundlage sind `CLAUDE.md`, `firma/profil.md` (neu: Anfahrtskosten werden in Kundentexten nie genannt, Randorte nur bei mehreren Aufträgen) und `preisliste.json` (Stand 01.12.2026). Ich habe dieselben Maßstäbe angelegt wie am 30.11.2026. Nichts wurde versendet, veröffentlicht oder committet. Die Webseite habe ich nicht geändert.

## Ampel

| Bereich | Ampel | Kurz |
|---|---|---|
| Fakten/Preise | grün (nach Korrektur) | Die einzige Preisangabe steht in L066: Objektkontrolle mit Fotoprotokoll 27 € netto zzgl. 19 % MwSt. Sie stimmt mit der Preisliste überein und nennt keine Anfahrt. L067 nennt bewusst keinen Preis. Es gibt keine Referenzen, Zertifikate oder Versicherungen. Die Angaben zu den Leads haben eine Quelle (13 Standorte Schenke, 17 Kitas davon 7 in Gütersloh). Die nicht bestätigte Angabe „1.500 qm“ habe ich aus der Leadliste entfernt (siehe unten). `preise.py --pruefen`: Preise stimmen überein. |
| Anfahrt (neue Regel) | grün (nach Korrektur) | In keinem Kundentext, keiner Anzeige und nicht auf der Karriereseite stehen Anfahrtskosten. Den letzten Rest habe ich bereinigt: In leads.csv stand bei L032 noch „kurze Anfahrt (Tarif bis 10 km)“. In der Anrufliste war Nr. 31 schon korrigiert. In `entscheidungen-vor-veroeffentlichung.md` A9 steht „Anfahrt“ nur im Sinn von Arbeitsweg bzw. Fahrtzeit. Das ist in Ordnung. |
| Einheitliche Versprechen | grün (nach Korrektur) | Überall stehen „Sichtkontrolle bei jedem Einsatz inklusive“, „Fotoprotokoll als eigener Termin“, „Reaktion innerhalb von 24 Stunden“ und „Mo–Sa 7–20 Uhr“. Uhrzeiten werden keinem Empfänger zugesagt. Für Schenke wird kein Winterdienst auf großen Parkplätzen angeboten. L067 sagte als einziger Brief „Verkehrssicherung jederzeit nachweisen“. Das ist jetzt angeglichen. In der Leadliste standen bei L066 und L067 noch „vor Ladenöffnung“ bzw. „vor Kita-Öffnung“. Das ist entfernt, damit nichts über den Portal-Import in Texte gelangt. |
| Recht UWG/DSGVO | grün | Die E-Mails gibt es nur als Fassung A (dokumentierte Einwilligung im Telefonat, mit Abmeldehinweis) oder Fassung B (Antwort auf den Brief), jeweils mit dem Hinweis auf § 7 UWG. Bei L067 ist bewusst keine E-Mail-Adresse hinterlegt, weil die Adressen auf der Webseite personenbezogen sind. Beide Leads haben 16 Felder, eine Quelle und das Abrufdatum 02.12.2026. Die Pflichtangaben für das Einzelunternehmen (Martin Ogur, Auf der Benkert 68, 33330 Gütersloh) stehen im Briefkopf und in der Signatur. |
| Personal: AGG | grün (nach Korrektur) | Titel mit „(m/w/d)“ bzw. „Hausmeister/Hausmeisterin“. Keine Altersangaben. Deutschkenntnisse sind nur in dem Umfang verlangt, den die Arbeit braucht. Der Führerschein wird nicht pauschal verlangt. Die JArbSchG-Regel steht nur intern. Die Zielgruppe bezahlter Werbung wird nicht eingegrenzt. Korrigiert habe ich in der Teilzeit-Anzeige eine unbelegte Kundenaussage (siehe unten). |
| Personal: MiLoG/Minijob-Werte | grün | Mindestlohn 13,90 €/h (2026) und 14,60 €/h (2027). Minijob-Grenze 603 €/Monat bzw. 7.236 €/Jahr; 2027 voraussichtlich 633 €, die Formel 14,60 × 130 ÷ 3 = 632,67 ist richtig gerechnet und als „vor Jahreswechsel bestätigen“ markiert. Übergangsbereich 603,01–2.000 €. Branchenmindestlohn Gebäudereinigung LG 1 15,00 € bis 31.12.2026, die Nachfolge ist ehrlich als „nicht belegt“ markiert. Urlaub mindestens 20 Tage bei 5-Tage-Woche. Für Sofortmeldung, Ausweispflicht und Nachweis auf Papier gilt der Hinweis „falls Gebäudereinigung“. Alle Werte haben eine Quelle (DRV, Bundesregierung, MiLoV5, TV Mindestlohn, TK) und sind plausibel. |
| Personal: Benefits | grün | Nicht bestätigte Leistungen sind `[OFFEN]` markiert: Arbeitskleidung, Werkzeug, Diensthandy, bezahlte Einarbeitung und Probearbeit. Als Zusage stehen nur Schutzausrüstung (Pflicht des Arbeitgebers), Reinigungsmittel und Streugut sowie Urlaub und Lohnfortzahlung (gesetzlich). Die Kosten der Kanäle haben eine Quelle oder sind als „nicht belegt“ markiert. |
| Karriereseite | grün | Es gibt keine unbestätigten Zusagen mehr. Arbeitskleidung, „bezahlte Einarbeitung“, „bezahltes Probearbeiten“ und „feste Einsatzzeiten“ sind entfernt. Frühe Wintereinsätze, Wochenenden und Feiertage sind ehrlich genannt. Der AGG-Satz und der Datenschutzhinweis (Löschung nach spätestens 6 Monaten) sind vorhanden. Den Lohn nennt die Seite bewusst nicht. Ich habe nichts geändert, deshalb gab es keinen Neubau und keinen Lauf von `freigabe.py`. |
| Sprache | grün (nach Korrektur) | Durchgehend „Sie“. Korrigiert habe ich in L057 „damit Wege frei und der Park nutzbar bleibt“ (Numerus) zu „damit die Wege frei bleiben und der Park nutzbar bleibt“. |
| Technik/PDF | grün | `brief_pdf.py`: L057, L066 und L067 haben je 1 Seite. Neu ist `akquise/briefe/pdf/neue-briefe-2026-12-02.pdf` mit 2 Seiten (L066, L067), insgesamt gibt es 67 Briefe. Kein „ZU LANG“, keine `[OFFEN]` im PDF. L057 wird als Variante B gedruckt. Die Platzhalter `[Datum bei Versand]` und `[Termin …]` in den Entwürfen werden beim Versand ausgefüllt. |

## Direkt korrigiert
- **`leads/leads.csv`** (alle Zeilen weiter mit 16 Feldern):
  - **L032 grund:** Aus „kurze Anfahrt (Tarif bis 10 km)“ wurde „kurze Wege“. Grund: Anfahrtskosten werden nie genannt, und der Tarif gilt nicht mehr.
  - **L066 grund:** Entfernt habe ich „mit 1.500 qm Verkaufsfläche“ (laut akquise-texter auf der Standortseite nicht bestätigt), „viele Parkplätze“ und „ideal für Winterdienst vor Ladenöffnung“. Neu steht dort „passend für Winterdienst an Eingängen und Wegen (keine großen Parkplätze)“.
  - **L067 grund:** Aus „Winterdienst vor Kita-Öffnung“ wurde „Winterdienst an Zugängen“. Grund: Uhrzeiten sagen wir nicht zu.
- **Brief L067 und E-Mail L067 (Fassung A):** Aus „So können Sie Ihre Verkehrssicherung jederzeit nachweisen“ wurde „… jederzeit nachweisen, wann geräumt und gestreut wurde“. Das Protokoll belegt die Einsätze, nicht die gesamte Verkehrssicherung. Der Wortlaut ist jetzt derselbe wie in L055, L057 und L066.
- **Brief L057:** Satzbau in der Zeile zur Gartenpflege korrigiert (siehe Sprache).
- **`personal/stellen/hausmeister-teilzeit.md`:** Aus „Unsere Kunden schätzen, dass wir schnell reagieren …“ wurde „Unser Anspruch: schnell reagieren und Dinge sehen, bevor sie zum Problem werden.“ Grund: Es gibt keine belegten Kundenstimmen, die Referenzen sind `[OFFEN]`. Die Karriereseite enthält den Satz nicht.

## Offen / Fragen an den Inhaber
1. **L057 Kita-Satz:** Der Brief geht an die Einrichtungsleitung des Seniorenzentrums Rosenhöhe. Für die AWO-Kitas in Rheda-Wiedenbrück ist sie vermutlich nicht zuständig. Dass die AWO der Träger ist, stützt sich nur auf Stellenanzeigen. **Vorschlag:** Den Satz nur stehen lassen, wenn der Anruf (Nr. 54) ergibt, dass der Bezirksverband zentral beauftragt und der Brief deshalb an die Detmolder Str. geht. Sonst den Satz streichen und die Kitas getrennt ansprechen. Bitte entscheiden. Weiter offen ist die Kapazität im Winter (Profil `[OFFEN]`). Brackwede und Sennestadt liegen in Bielefeld-Süd. Laut Profil sind Randorte nur möglich, wenn mehrere Aufträge zusammenkommen.
2. **L066 Schenke:** Können wir Winterdienst auf großen Supermarktparkplätzen leisten (Technik, frühe Uhrzeit)? Bis zur Antwort steht er bewusst nicht im Brief. Den Brief kann man so versenden. Er nennt ein Pilotprojekt an einem Markt und keine Uhrzeiten.
3. **L067 TfK:** Den Brief kann man versenden. Wer beauftragt (Trägergemeinschaft, Kirchengemeinde oder Kreiskirchenamt), wird im Anruf geklärt. Die Bielefelder Kitas werden bewusst nicht angesprochen.
4. **Stellenanzeigen:** Die Anzeigen haben noch viele `[OFFEN]`, z. B. Lohn, Stunden, Winter-Uhrzeit, Zuschläge, Führerschein, Arbeitskleidung, bezahlte Einarbeitung und Führungszeugnis. Bitte die Checkliste `personal/entscheidungen-vor-veroeffentlichung.md` (A1–A14) ausfüllen. Vorher kann keine Anzeige, kein Reel, keine Story und kein Facebook-Beitrag zu den Stellen raus.
5. **Lohnuntergrenze:** Ob der Betrieb unter den Branchenmindestlohn der Gebäudereinigung fällt (15,00 €/h, dazu Sofortmeldung, Ausweispflicht, Nachweis auf Papier), muss der Steuerberater klären. Ab 01.01.2027 sind mindestens 14,60 €/h nötig.
6. **Datenschutz Bewerber:** Der Abschnitt der Datenschutzerklärung ist live, aber noch nicht rechtlich geprüft (wie bisher).
7. **Webseite (Hinweis, nicht Teil dieses Laufs):** Im Footer stehen als Einsatzgebiet auch Steinhagen und Halle (Westf.). Der Umkreis im Profil ist aber weiter `[OFFEN]`. Bitte beim nächsten Webseiten-Lauf abgleichen.

## Zur Freigabe
- Briefe L066 und L067: `akquise/briefe/pdf/neue-briefe-2026-12-02.pdf` (2 Seiten). L066 darf wegen der Wintersaison vorgezogen werden.
- Brief L057 (`akquise/briefe/pdf/L057-awo-seniorenzentren.pdf`): erst nach dem Anruf Nr. 54. Vorbehalt Frage 1.
- E-Mail-Vorlagen L066 und L067: nur nach dokumentierter Einwilligung (Fassung A) oder nach einer Antwort auf den Brief (Fassung B).
- Stellenanzeigen (Winterfassung) und Kanalplan: inhaltlich geprüft, freigeben erst nach Frage 4.
- Karriereseite: inhaltlich in Ordnung, der Stand vom 02.12. ist bereits in der Freigabe-Übersicht des webseiten-bauers.
