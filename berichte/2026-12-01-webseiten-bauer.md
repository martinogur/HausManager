# Bericht webseiten-bauer – 01.12.2026 (Dienstag, Pflege ohne neuen Ratgeber)

## Was wurde gemacht
Gelesen: `CLAUDE.md`, `firma/profil.md`, `portal/app/vertrieb/preisliste.json`, `akquise/angebote/preisrechner.md`, Berichte 28.11. (webseiten-bauer), 30.11. (qualitaets-pruefer, angebots-profi, whatsapp-business), 01.12. (qualitaets-pruefer, Briefing).

**Abgleich:** Telefon, Zeiten (Mo–Sa 7–20 Uhr), Adresse, Leistungen, Orte und alle Nettopreise in `webseite/build.py` stimmen mit Profil und Preisliste überein. `python3 werkzeuge/preise.py --pruefen`: „Preise stimmen überein“.

**Saison:** Der Banner im Dezember lautet „Winterdienst-Saison November bis März – jetzt für diesen Winter anfragen.“ Er enthält kein Kapazitätsversprechen. Winterdienst steht bei den Leistungen an erster Stelle. Die Reaktionszeit heißt überall „Rückmeldung innerhalb von 24 Stunden“. Nichts geändert.

**Änderungen in `webseite/build.py`, `static/style.css`, `static/app.js`:**
1. **Bruttopreise für Privatkunden (PAngV):** Neue Hilfsfunktion `brutto()` mit kaufmännischer Rundung auf volle Cent, Werte kommen aus der Preisliste. Auf jeder Leistungskarte steht unter dem Preis „privat … inkl. 19 % MwSt.“, ebenso im Seitenkasten der Leistungsseiten. Jede Leistungsseite hat den Absatz „Für Privatkunden (inkl. 19 % MwSt.)“. Der Preisrechner zeigt beim Winterdienst eine zusätzliche Zeile mit Bereitstellung und Streueinsatz brutto. Die Werte stimmen mit den Kanälen überein, die der QA-Bericht vom 30.11. nachgerechnet hat: 148,75 / 29,75 / 63,07 / 261,80 / 11,31 / 63,67 / 17,26 / 32,13 € und ca. 186 €/Monat.
2. **Garten-Faustregel 0,30–0,40 €/m²/Monat** ist als „Richtwert“ gekennzeichnet (Karte, Preistext: „kein Festpreis, das genaue Angebot erhalten Sie nach der Besichtigung“, Hinweis im Preisrechner). Sie ist nicht gelöscht, weil der Inhaber noch entscheidet.
3. **Kontrolle:** Die Formulierung war bereits überall einheitlich: „Sichtkontrolle bei jedem Einsatz inklusive, Objektkontrolle mit Fotoprotokoll als eigener Termin“. Der Kartenpreis „27 €“ war fest im Text eingetragen und kommt jetzt aus der Preisliste.
4. **Versprechen:** Bei Kleinreparaturen stand „vereinbaren kurzfristig einen Termin“. Jetzt steht dort „Rückmeldung innerhalb von 24 Stunden, dann stimmen wir den Termin mit Ihnen ab“. Bei Treppenhausreinigung stand „Schäden sofort mit Foto“. Jetzt steht dort „Wir melden Ihnen Schäden mit Foto“.
5. **Anfahrt: nicht geändert.** Die Preisliste regelt nicht, wann die Anfahrt anfällt. Dazu widersprechen sich drei Quellen: `preisrechner.md` sagt „Einzelaufträge“, WhatsApp `/preis` sagt „jeweils“, die Briefe nennen die Objektkontrolle „zzgl. Anfahrt“. Die Webseite nennt die Anfahrt nur bei Kleinreparaturen. Diese Frage steht in `aenderungen.md` und in `OFFENE_PUNKTE` von `webseite/freigabe.py`.

**Bauen und prüfen:** `python3 webseite/build.py` baut 15 Seiten. Mit Playwright alle 15 Seiten auf Desktop (1366 px) und iPhone 13 geprüft: keine Konsolenfehler, kein horizontales Scrollen (innerWidth 390), Bilder und Schriften laden, alle 15 internen Links liefern 200. Die Screenshots von Startseite, Leistungskarten, Preisrechner und Winterdienst-Seitenkasten (Handy und Desktop) habe ich angesehen.

**Freigabe:** Gegenüber `webseite-live` gibt es Änderungen (18 Dateien in `webseite/public`). `webseite/freigabe/aenderungen.md` ist neu geschrieben. `python3 webseite/freigabe.py` ergibt: 0 neu, 15 geändert, Prüfung ok. `webseite/freigabe/index.html` und `dateien.json` sind erzeugt. Nichts committet, nichts gepusht, kein Artifact veröffentlicht.

## Was braucht Freigabe
- Die Webseiten-Version über die Freigabe-Übersicht, danach „Webseite freigeben“.

## Fragen an den Inhaber
1. **Anfahrt:** Fällt sie bei laufenden Verträgen an (Treppenhaus, Winterdienst, Mülltonnen)? Und bei Einzelaufträgen wie Objektkontrolle, einmaliger Gartenarbeit oder Winterdienst-Einzeleinsatz? Falls ja, sind die Privatpreise dort ohne Anfahrt keine vollständigen Endpreise. Dann ergänze ich die Anfahrt.
2. **Garten-Richtwert** 0,30–0,40 €/m²/Monat: auf der Webseite behalten (jetzt als Richtwert gekennzeichnet) oder streichen? Ähnlich: Mülltonnen „für ein typisches Mehrfamilienhaus meist 70–100 € im Monat“ ist aus der Preisliste abgeleitet, steht aber nicht selbst darin.
3. **§ 19 UStG:** Alle Bruttopreise rechnen mit 19 % MwSt. Bitte mit dem Steuerberater bestätigen.
4. Weiter offen: echte Fotos, Google-Bewertungslink, USt-IdNr. im Impressum, Lohn auf der Jobseite, Datenschutz-Abschnitt „Bewerbungen“ rechtlich prüfen. Hinweis: Im Kopfbereich steht „Jetzt in Gütersloh & Umgebung verfügbar“. Das verspricht keine Kapazität, sollte aber angepasst werden, falls keine neuen Objekte mehr angenommen werden.
