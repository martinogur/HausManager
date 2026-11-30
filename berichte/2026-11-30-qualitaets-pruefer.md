# Bericht qualitaets-pruefer – 30.11.2026

Geprüft: neue Akquise-Entwürfe L052–L062 (11 Briefe, 11 E-Mail-Vorlagen), `akquise/anrufliste.md` (Nr. 52–62),
`akquise/telefonleitfaden.md` (Version 2), `leads/leads.csv` (Zeilen L052–L062), `leads/ausschreibungen.md` (Nachtrag 30.11.).
Grundlage: `CLAUDE.md`, `firma/profil.md`, `portal/app/vertrieb/preisliste.json` (Stand 25.11.2026), gleiche Maßstäbe wie am 28.11.2026.
Nichts versendet und nichts committet.

## Ampel

| Bereich | Ampel | Kurz |
|---|---|---|
| Fakten/Preise | grün | Es gibt zwei Preisangaben. L053 nennt die Objektkontrolle mit Fotoprotokoll für 27 € (netto zzgl. 19 % MwSt. und Anfahrt). L055 und der Telefonleitfaden nennen beim Winterdienst 125 € Bereitstellung + 25 € je Streueinsatz bis 25 m (netto zzgl. MwSt.), die Saisonpauschale als Option. Beides stimmt mit der Preisliste überein. L056 (öffentlicher Auftraggeber) nennt bewusst keinen Preis. Keine erfundenen Referenzen, Zertifikate oder Versicherungen. Zahlen zu den Leads (150 Objekte, über 25 Jahre, 89/119/57 Plätze, 49 Wohnungen, 79 WE) sind mit Quelle in der Leadliste belegt. |
| Einheitliche Versprechen | grün (nach Korrektur) | Überall steht „Sichtkontrolle bei jedem Einsatz inklusive“. Das Fotoprotokoll gibt es nur als eigenen Termin. Reaktion innerhalb von 24 Stunden, Mo–Sa 7–20 Uhr. Kein „in 24 h vor Ort“, „kurzfristig“ oder „sofort“ an Empfänger. „sofort“ in der Anrufliste und der Leadliste ist nur eine interne Zeitangabe für den Anruf. Unterstützung in Spitzenzeiten und Vertretung immer „nach Absprache“ (L057, L059, L062). |
| Recht UWG/DSGVO | grün | Die E-Mails gibt es nur als Fassung A (nach dokumentierter Einwilligung im Telefonat) oder B (Antwort auf Brief), jeweils mit Hinweis auf § 7 UWG. Bei Fassung A steht ein Abmeldehinweis. Alle 11 Leads haben 16 Felder und eine Quelle mit Abrufdatum 30.11.2026. Es gibt nur geschäftliche Kontaktdaten aus Impressum oder Standortseiten. Die Pflichtangaben für das Einzelunternehmen (Martin Ogur + Auf der Benkert 68, 33330 Gütersloh) stehen in allen Briefköpfen und E-Mail-Signaturen. Für L056 gilt: sachlich, Bitte um Aufnahme in die Bieterliste, kein Angebot außerhalb des Vergabeverfahrens. |
| Sprache | grün (nach Korrektur) | Durchgehend „Sie“. Keine Rechtschreibfehler gefunden. Bei der Anrede mit Platzhalter fehlte das Komma (siehe unten). |
| Technik/PDF | grün | `brief_pdf.py`: 11 neue Briefe (`akquise/briefe/pdf/neue-briefe-2026-11-30.pdf`, 11 Seiten) und 62 Briefe insgesamt. Kein „ZU LANG“, keine Platzhalter im PDF. Die Briefe mit Variante A/B (L057, L060, L062) werden als Variante B gedruckt. `preise.py --pruefen`: Preise stimmen überein. |
| Ausschreibungen-Nachtrag | grün | Sachlich, mit TED-Nummern belegt, keine Empfehlung zur Bewerbung. Ob wir Piepenbrock wegen eines Subunternehmer-Auftrags ansprechen, muss der Inhaber entscheiden (siehe Fragen). |

## Direkt korrigiert
- **L053 (Brief + E-Mail Fassung A), L054 (Brief):** „Ich melde Ihnen Auffälligkeiten, bevor Mieter oder Eigentümer anrufen.“ war ein Ergebnis, das wir nicht zusagen können. Jetzt steht dort „Auffälligkeiten melde ich Ihnen direkt.“ Das ist dieselbe Formulierung wie in L055 und in der Nachfass-Serie.
- **L055 (Brief):** Aus „Sie sehen jederzeit, wann geräumt und gestreut wurde.“ (klingt nach Live-Zugriff) wurde „Sie können jederzeit nachweisen, wann geräumt und gestreut wurde.“ Das ist einheitlich mit L057–L061.
- **`akquise/telefonleitfaden.md`:**
  - Nutzen „Mieterbeschwerden“: Aus „Wir kontrollieren bei jedem Einsatz das Gebäude mit und melden Mängel, bevor die Mieter anrufen.“ wurde „Bei jedem Einsatz ist eine Sichtkontrolle inklusive. Auffälligkeiten melde ich Ihnen direkt.“
  - Verabschiedung: Aus „erreichen Sie mich jederzeit“ wurde „erreichen Sie mich Mo–Sa von 7 bis 20 Uhr“. Das sind die Geschäftszeiten laut Profil.
- **`leads/leads.csv` L058 (Spalte grund):** Der alte Text lautete „ein Betrieb aus dem Nachbarkreis kann Winterdienst früh am Morgen und kurzfristige Reparaturen vor Ort zuverlässig abdecken“. Er war falsch, weil Harsewinkel im Kreis Gütersloh liegt. Außerdem enthielt er ein Kapazitätsversprechen. Neu: „ein Betrieb aus der Nähe kann Winterdienst, Außenanlagen und Kleinreparaturen vor Ort übernehmen“. Die Zeile hat weiter 16 Felder.
- **E-Mails L058, L059, L062:**
  - Nach dem Anrede-Platzhalter fehlte das Komma. Es ist jetzt ergänzt.
  - In Fassung B (Antwort auf Brief, also ohne vorheriges Telefonat) stand „im Telefonat erfragen“. Jetzt steht dort „Name aus der Antwort übernehmen“.

## Offen / Fragen an den Inhaber
1. **Einsatzgebiet:** Der Umkreis im Profil ist weiter `[OFFEN]`. Viele neue Leads liegen in Bielefeld (L053 Gellershagen, L054 Brackwede, L055 Senne, L057 Brackwede/Sennestadt), dazu Werther (L061), Harsewinkel (L058, L060) und bei L052 die Standorte Bielefeld-Ummeln, Rietberg und Langenberg. Gellershagen liegt eher im Bielefelder Norden bzw. Westen. Für Fahrten über 25 km gibt es in der Preisliste keinen Anfahrtspreis. **Bitte entscheiden**, welche Orte dazugehören. Bis dahin L053 nur mit dem Fokus „Objekte im Bielefelder Süden/Westen“ versenden.
2. **„bevor Mieter anrufen“ in älteren Entwürfen:** Die Formulierung steht noch in 15 älteren Dateien und in Aufhängern der Anrufliste, z. B. in L001, L004, L008, L012, L013, L017, L025, L029, L034, L037, L039. Sie ist nicht falsch, verspricht aber ein Ergebnis. **Soll ich sie überall durch „Auffälligkeiten melde ich Ihnen direkt“ ersetzen?** Für L001–L021 gilt zusätzlich weiter die offene Frage zur Gebäudekontrolle aus dem Bericht vom 28.11.
3. **Vertretung und Unterstützung in Spitzenzeiten (L057, L059, L062):** Das steht nur „nach Absprache“ im Text. Bitte nur versenden, wenn im Winter wirklich Kapazität da ist. Die Kapazität im Profil ist `[OFFEN]`.
4. **L056 conceptGT (öffentlicher Auftraggeber):** Für die Bieterliste werden voraussichtlich Nachweise verlangt (Betriebshaftpflicht, Gewerbeanmeldung, ggf. Referenzen). Im Profil sind sie alle `[OFFEN]`. Den Brief kann man versenden, er verspricht keine Unterlagen. Vor der E-Mail-Fassung bzw. einer Nachreichung muss aber geklärt sein, was vorliegt.
5. **Piepenbrock / LWL-Klinikum (Ausschreibungen-Nachtrag):** Sollen wir Piepenbrock wegen eines Subunternehmer-Auftrags für Außenanlagen und Winterdienst ansprechen? Nur per Brief oder Telefon, keine Kalt-E-Mail.
6. **Fehlende Namen:** Bei L058, L059 und L062 ist die Einrichtungs- bzw. Hausleitung nicht bekannt. Die Briefe sind deshalb an „z. Hd. Einrichtungsleitung/Hausleitung“ mit „Sehr geehrte Damen und Herren“ adressiert. Das ist zulässig. Den Namen am besten beim ersten Anruf erfragen.

## Zur Freigabe
- Briefe L052–L062 (PDF: `akquise/briefe/pdf/neue-briefe-2026-11-30.pdf`, 11 Seiten).
  - Vorbehalte: Frage 1 (Einsatzgebiet) und Frage 3 (L057, L059, L062).
  - L057, L060 und L062 erst nach dem Anruf (Kanal laut Leadliste) und dann ggf. als Variante A.
- E-Mail-Vorlagen L052–L062: nur nach dokumentierter Einwilligung (Fassung A) oder Antwort auf den Brief (Fassung B).
- Telefonleitfaden Version 2 (mit den Korrekturen oben).
