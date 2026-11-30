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

---

## Wochenlauf KW49 (Prüflauf 30.11.2026, nachmittags)

Geprüft: `marketing/instagram/2026-KW49.md/.json`, alle Grafiken (Übersichtsbild) und die 11 KW49-Einträge in `plan.json`;
`marketing/facebook/2026-KW49.md/.json` mit Grafiken; `marketing/whatsapp/automatische-nachrichten.md` (Version 2);
`akquise/angebote/` (Vorlagen 01–05, `leistungsverzeichnisse.md`, `preisrechner.md/.csv`, `upsell-liste.md`,
`objekt_angebot.py`, `paket_angebot.py`); `berichte/wochenplan.md`. Grundlage: `preisliste.json` (Stand 25.11.2026).
Nichts gepostet, nichts committet.

### Ampel

| Bereich | Ampel | Kurz |
|---|---|---|
| Preise / Rechnung | grün | Alle Preise stimmen mit der Preisliste überein. Die Bruttowerte habe ich nachgerechnet: 148,75 / 29,75 / 63,07 / 42,84 / 49,27 / 261,80 / 11,31 / 63,67 / 17,26 / 32,13 €. Auch die Formeln S18–S22 und R15–R17 in `preisrechner.csv` beziehen sich auf die richtigen Zellen. `preise.py --pruefen`: Preise stimmen überein. |
| PAngV (Privatkunden) | grün (nach Korrektur) | Auf den Preisfolien im Instagram- und Facebook-Karussell standen nur Nettopreise. Brutto ist jetzt ergänzt. In der Story stand die Nettozahl als Überschrift („ab 125 €“), das ist geändert. In `paket_angebot.py` (du-Fassung für Privatkunden) stehen die Einzelpreise weiter nur netto, siehe Frage 4. |
| UWG / Ehrlichkeit | grün (nach Korrektur) | Keine erfundenen Zahlen, Referenzen oder Einsatzfotos, nur Text-Grafiken. Keine Kapazitätsversprechen. In WhatsApp `/winter` stand „Sie zahlen nur, wenn wir raus müssen“. Das war irreführend, weil die Bereitstellung immer anfällt. Der Satz ist korrigiert. |
| Rechtliche Aussagen in Ratgeber-Posts | grün (nach Korrektur) | Räumpflicht: Eigentümer zuständig, Übertragung auf Mieter nur per Mietvertrag, Kontrollpflicht bleibt, Nachweis. Das ist sachlich richtig. Nach § 2 Nr. 14 BetrKV sind nur laufende Arbeiten umlegbar, Instandsetzung und Verwaltung nicht. Auch die Aussagen zur Notdienstpauschale (BGH 18.12.2019, VIII ZR 62/19) und zur Doppelabrechnung stimmen. Gestrichen habe ich auf Facebook die unbelegte Aussage zu den Satzungen von Verl, Rheda-Wiedenbrück und Harsewinkel. |
| AGG / Stellen | grün | Überall „(m/w/d)“ und „Hausmeister/in“. Keine Anforderungen zu Alter oder Geschlecht. Keine Lohnangaben. Das Reel und der Facebook-Entwurf gehen erst raus, wenn die Stellenanzeigen freigegeben sind. |
| Ansprache / Sprache | grün | Instagram durchgehend „du“, Facebook durchgehend „Sie“. Auch die Facebook-Grafiken sind in der Sie-Fassung. Keine Rechtschreibfehler gefunden. |
| Einheitliche Versprechen | gelb | Reaktion 24 h, Mo–Sa 7–20 Uhr und „Sichtkontrolle bei jedem Einsatz inklusive“ sind überall gleich. Uneinheitlich ist die **Anfahrt**: Instagram und Facebook sagen „keine Anfahrt (nur bei Kleinreparaturen)“, WhatsApp `/preis` sagt „jeweils zzgl. Anfahrt“ (siehe Frage 1). |
| Angebotsvorlagen | gelb | Winterdienst (Standard + Option) und Hecke bis 1,5 m stimmen. § 39 BNatSchG ist richtig wiedergegeben. Es bleiben Entscheidungen des Inhabers offen (Fragen 2–4). |
| Wochenplan | grün (nach Korrektur) | Der Brief L022 aus Etappe 1 (Versand heute) nannte noch die Saisonpauschale als einziges Winterdienst-Modell. Das ist korrigiert, siehe unten. |
| Technik | grün | Grafiken neu gerendert, `posten.py --vorbereiten` gelaufen, Instagram-Tests: 18 bestanden. Trockenlauf: 11 KW49-Einträge auf `geplant`, Dateien lokal vorhanden. `brief_pdf.py`: 62 Briefe, kein „ZU LANG“. Die Bilder unter `raw.githubusercontent.com` sind noch die alten Fassungen. Nach der Freigabe die neuen JPEGs committen und pushen. |

### Direkt korrigiert
- **Instagram `2026-KW49.json` und Grafiken**
  - Preisfolie im Karussell Räumpflicht (folie-07): Zeile „Privat brutto: 148,75 € · 29,75 € · 63,07 €“ ergänzt.
  - Preisfolie im Karussell Advent (folie-07): Zeile „Privat brutto: 42,84 € · ≈ 185,64 €/Monat“ ergänzt.
  - Story 2: Die Überschrift „Winterdienst ab 125 €“ (Nettozahl als Blickfang) heißt jetzt „Winterdienst-Preise“. Aus „Bereitstellung 125 € je Saison“ wurde „… je Objekt und Saison“.
  - Neu gerendert, JPEGs mit `posten.py --vorbereiten` neu erzeugt, `2026-KW49-uebersicht.jpg` neu erstellt. Tabellen in `2026-KW49.md` angepasst. Die Captions in `plan.json` sind unverändert, sie enthielten Brutto schon.
- **Facebook `2026-KW49.json` und Grafiken**
  - Dieselben Brutto-Zeilen ergänzt (Räumpflicht folie-07, Advent folie-07 mit „ca. 186 €/Monat“ wie im Text) und neu gerendert.
  - Im Hinweis „05-stellen“ zu „04-stellen-entwurf“ korrigiert.
- **Facebook `2026-KW49.md`, Beitrag 1:** Der Satz „in Gütersloh genauso wie in Verl, Rheda-Wiedenbrück oder Harsewinkel“ ist nicht belegt, denn die Satzungen wurden nicht geprüft. Er heißt jetzt „… überträgt die Stadt oder Gemeinde die Räum- und Streupflicht meist per Satzung auf die Anlieger – was genau gilt, steht in der Satzung Ihres Ortes.“
- **WhatsApp `/winter`:** Aus „Sie zahlen also nur, wenn wir wirklich raus müssen.“ wurde „Die Einsätze zahlen Sie also nur, wenn wir wirklich raus müssen.“ Grund: Die Bereitstellung von 148,75 € fällt immer an.
- **Brief und E-Mail L022 (Etappe 1, Versand heute):** Statt „220 € Grundpauschale + 9,50 € je Meter“ steht jetzt das Standardmodell, mit demselben Wortlaut wie in L039 und L051: „125 € Bereitstellung je Objekt und Saison, dazu 25 € je Streueinsatz bis 25 m Gehweg (netto zzgl. 19 % MwSt.)“. Danach habe ich alle PDFs neu erzeugt (62 Seiten, kein „ZU LANG“).

### Offen / Fragen an den Inhaber
1. **Anfahrt bei Winterdienst und Treppenhaus?** Laut Preisrechner gibt es die Anfahrt nur bei Einzelaufträgen. WhatsApp `/preis` schreibt aber „jeweils zzgl. Anfahrt ab 17,26 €“, auch beim Winterdienst und beim Treppenhaus. Wenn bei Verträgen keine Anfahrt anfällt, streiche ich das „jeweils“ in WhatsApp. Wenn doch, sind die Preisbeispiele auf Instagram und Facebook keine Endpreise nach PAngV. Dann ergänze ich die Anfahrt dort.
2. **Winterdienst-Versicherung:** `objekt_angebot.py` schreibt Kunden die Übernahme der Räum- und Streupflicht zu. Laut Vorlage 02 nur mit Versicherungsnachweis, und die Betriebshaftpflicht ist `[OFFEN]`. Bis zur Bestätigung keine Angebote mit Winterdienst aus diesem Skript versenden.
3. **Bereitstellung bei Abschluss während der Saison:** Voll oder anteilig? Das ist in Vorlage 02 offen. In Instagram, Facebook und WhatsApp steht nur „je Objekt und Saison“.
4. **Privatkunden-Angebote (`paket_angebot.py`, du-Fassung):** Die Pakete stehen netto und brutto da, die Tabelle mit den Einzelpreisen nur netto. Soll für Privatkunden eine Brutto-Spalte dazu? Die Code-Änderung macht `angebots-profi`.
5. **L012 (Brief + E-Mail)** nennt noch „Winterdienst ab 220 € + 9,50 €/m“ und „Gebäudekontrolle mit Protokoll kostenlos“. Der Brief ist ohnehin bis zur Entscheidung zur Gebäudekontrolle gesperrt. Er wird mit L001–L021 angepasst.
6. **Instagram-Story 4 und Beitrag 2** verweisen auf den neuen Ratgeber. Laut Facebook-Bericht ist er seit 30.11. live. Bitte vor dem Posten kurz öffnen.
7. Weiter offen: § 19 UStG (alle Bruttowerte rechnen mit 19 %), Freigabe der Stellenanzeigen (Reel 03, Story 5, Facebook-Entwurf), Instagram-Konto/Handle, Facebook-Seite.

### Zur Freigabe
- Instagram KW49 („Instagram freigeben“): Übersicht `marketing/instagram/2026-KW49-uebersicht.jpg`. Reel 03 und Story 5 nur, wenn die Stellen freigegeben sind.
- Facebook KW49 („Facebook KW49 freigeben“): Beiträge 1–3. Der Stellen-Entwurf kommt erst nach Freigabe der Anzeigen.
- WhatsApp Version 2: erst nach Frage 1 (Anfahrt) und den Feiertags-`[OFFEN]`.
- Angebotsvorlagen: Entwürfe, vor der Verwendung rechtlich prüfen lassen (Fragen 2–4).
- Brief L022 (korrigiert) für Etappe 1.
