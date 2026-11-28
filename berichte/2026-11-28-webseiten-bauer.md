# Bericht webseiten-bauer – 28.11.2026 (nachgeholte Pflege vom Fr 27.11.)

## Was wurde gemacht
Gelesen: `CLAUDE.md`, `firma/profil.md`, `marketing/seo/keywords.md`, `personal/karriere-webseite.md`, `personal/stellen/*.md`, `personal/pflichten.md` (Punkt 8), letzte Berichte.

**1. Abgleich mit dem Firmenprofil (`webseite/build.py`, Ratgeber)**
- Winterdienst-Saison überall auf **November bis März** (Leistungskarte, Leistungsumfang „Saisonvertrag“, Ratgeber Winterdienst). Telefon, Zeiten, Adresse und Preise stimmten bereits.
- Saison-Banner: Nov–Feb „Winterdienst-Saison November bis März – jetzt für diesen Winter anfragen.“ (das unbelegte „noch Plätze sichern“ ist raus); Sep–Okt Laub + Winterdienst vorverkaufen; Mär–Mai Frühjahr; Jun–Aug Sommer.
- Leistungen werden jetzt nach Saison sortiert (im Winter Winterdienst zuerst, Mär–Okt Garten zuerst; die Karte „Objektkontrolle“ bleibt am Ende).
- Reaktionszeit einheitlich „Rückmeldung innerhalb von 24 Stunden“ (vorher u. a. „Antwort in Stunden, nicht Tagen“).
- **Kontrolle/Protokoll neutral formuliert** (Inhaber-Entscheidung offen):
  - Karte „Gebäudekontrolle 0 € – bei jeder Leistung inklusive“ → „Objektkontrolle 27 € netto je Kontrolltermin mit Fotoprotokoll; Sichtkontrolle bei jedem Einsatz inklusive“.
  - Gestrichen: „Protokoll nach jedem Einsatz“ (Hero, Verwaltungs-Liste, Ablauf Schritt 4), „Die Gebäudekontrolle mit Protokoll ist immer inklusive“ (alle Leistungsseiten), „Protokoll inklusive“ (Seitenkasten), „Protokolle mit Fotos nach jedem Einsatz“ (Hausverwaltungsseite und Beschreibung), „regelmäßige Kontrollen und Protokolle“ (FAQ), Vergleichstabelle „Protokoll + Fotos“ und „Kontrollgänge inklusive“.
  - Ersetzt durch „Sichtkontrolle bei jedem Einsatz inklusive“ bzw. „Winterdienst mit Einsatzprotokoll“. Das Einsatzprotokoll beim Winterdienst bleibt (Teil der Preisliste).
  - Die Beispielgrafik im Kopfbereich heißt jetzt „Einsatzübersicht – Beispiel“ statt „Objektprotokoll“.

**2. Neuer Ratgeber** `webseite/inhalte/ratgeber/hausmeisterkosten-umlegen.md` (ca. 790 Wörter, Datum 27.11.2026): „Hausmeisterkosten umlegen: Was Vermieter und Verwaltungen wissen sollten“. Inhalt: § 2 Nr. 14 BetrKV (Wortlaut über dejure.org geprüft), umlegbar/nicht umlegbar, keine doppelte Abrechnung mit Nr. 8/9/10, BGH VIII ZR 62/19 (Notdienstpauschale nicht umlegbar), Wirtschaftlichkeitsgebot § 556 Abs. 3 BGB, Hinweis § 35a EStG für Mieter. Keine erfundenen Zahlen, Hinweis „keine Rechtsberatung“, endet mit Link `index.html#kontakt`. Thema passt zum Keyword-Ziel „Hausverwaltungen“ und zum Werbeargument „getrennt nach Betriebskostenarten“.

**3. Neue Seite `karriere.html` („Jobs & Karriere“)**, Link in der Fußzeile (Spalte Leistungen + Rechtszeile „Jobs“), in der Sitemap.
- Texte aus `personal/karriere-webseite.md` und den Anzeigentexten. Je Stelle aufklappbar: Aufgaben, Profil, Angebot.
- **Ohne Stundenlohn, ohne Wochenstunden, ohne Minijob-Verdienstgrenze**. Stattdessen: „Stundenlohn und Wochenstunden besprechen wir offen im ersten Gespräch.“ Alle `[OFFEN]`-Punkte (Uhrzeiten, Führerschein, Diensthandy, Urlaub, Befristung) sind weggelassen.
- Kontakt: WhatsApp (vorausgefüllt je Stelle), E-Mail (Betreff „Bewerbung“), Telefon. Noch kein Formular.
- AGG-Satz und Datenschutz-Hinweis mit Link auf `datenschutz.html#bewerbung`.
- Stellen stehen als Liste `STELLEN` in `build.py`: Eintrag löschen, wenn besetzt; ist die Liste leer, erscheint „Derzeit keine offenen Stellen – Initiativbewerbungen willkommen“.

**4. Datenschutzerklärung:** neuer Abschnitt „5. Bewerbungen“ (Zweck, Rechtsgrundlage Art. 6 Abs. 1 lit. b DSGVO / § 26 BDSG, keine Weitergabe, IONOS als Auftragsverarbeiter, Löschung spätestens 6 Monate nach Abschluss). Danach umnummeriert. **Bitte rechtlich prüfen lassen.** § 26 BDSG ist laut `personal/pflichten.md` seit dem EuGH-Urteil 2023 teilweise umstritten.

**5. Freigabe-Skript:** `OFFENE_PUNKTE` in `webseite/freigabe.py` aktualisiert (die Netto/Brutto-Frage war schon erledigt; neu: Kontroll-Entscheidung, Lohn Jobseite, Datenschutz-Abschnitt prüfen). Neuer Seitenname „Jobs & Karriere“.

**6. Bauen und prüfen:** `python3 webseite/build.py` ergibt 15 Seiten. Mit Playwright alle Seiten auf Desktop (1366 px) und iPhone 13 geprüft: keine Konsolenfehler, kein horizontales Scrollen (innerWidth 390, auch mit aufgeklappter Stelle), Schriften und Bilder laden, alle internen Links liefern 200. Screenshots der Startseite (Handy und Desktop) sowie der Jobseite angesehen. Die H1 der Jobseite wurde gekürzt, damit sie auf dem Handy nicht mehr getrennt wird.
- Bekannt, schon vorher so: In der Fußzeile folgen h4-Überschriften direkt auf h2. Das ist ein kleiner Barrierefreiheits-Punkt für einen späteren Lauf.

**7. Freigabe-Übersicht:** `webseite/freigabe/aenderungen.md` neu (6 Punkte), `python3 webseite/freigabe.py` ergibt **2 neu, 13 geändert, Prüfung ok**. `webseite/freigabe/index.html` und `dateien.json` (23 Dateien) sind erzeugt.

Nicht committet, nicht gepusht, kein Artifact veröffentlicht. Hinweis: Commit 934793a („Zwischenstand …“) der Hauptsitzung enthält bereits einen Teil dieser Arbeit.

## Was braucht Freigabe
- Die gesamte Webseiten-Version über die Freigabe-Übersicht (Artifact), danach „Webseite freigeben“.
- Datenschutz-Abschnitt „Bewerbungen“: bitte rechtlich prüfen.
- Jobseite: Die Stellenanzeigen selbst sind laut `personal/` noch Entwürfe. Mit der Freigabe der Webseite gehen sie online.

## Fragen an den Inhaber
1. **Gebäudekontrolle:** Soll wieder „Kontrolle mit Protokoll bei jeder Leistung kostenlos“ versprochen werden (so steht es noch in `firma/profil.md` unter Leistungen), oder gilt die Preisliste: Sichtkontrolle inklusive, Objektkontrolle mit Fotoprotokoll 27 €? Bitte das Profil danach vereinheitlichen.
2. **Stundenlohn und Wochenstunden** für Aushilfe und Hausmeister/in: Sobald sie feststehen, kommen sie auf die Jobseite.
3. Sollen Bewerbungen per WhatsApp angenommen werden? (Datenschutz-Frage aus `personal/pflichten.md`)
4. Weiter offen: echte Fotos, Google-Bewertungslink, USt-IdNr. fürs Impressum.
