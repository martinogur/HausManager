# Webseiten-Bauer – 03.12.2026

## Umgesetzt (Inhaber-Entscheidungen 03.12.2026)
1. **Privatpreise entfernt** (gleiche Preise wie Gewerbe, nur mit MwSt.):
   - Leistungskarten (Start, Hausverwaltungen): Zeile „privat … inkl. 19 % MwSt.“ weg.
   - Leistungsseiten: Absatz „Für Privatkunden (inkl. 19 % MwSt.)“ und Brutto-Zeile im Seitenkasten weg (Kasten jetzt „Für Gewerbe, netto zzgl. MwSt.“).
   - Preisrechner (`static/app.js`): Winterdienst-Zeile „privat inkl. 19 % MwSt.“ und Summe „inkl. 19 % MwSt.“ entfernt; Kleinreparatur-Hinweis ohne Brutto.
   - PAngV: Hinweis „Alle Preise für Hausverwaltungen, Vermieter und Gewerbe, netto zzgl. 19 % MwSt. Privatkunden erhalten ein individuelles Angebot.“ (`PREIS_HINWEIS` in `build.py`) bei den Leistungskarten auf Start- und Verwaltungsseite, auf allen Leistungsseiten und im Preisrechner.
   - `brutto()` bleibt in `build.py`, wird nirgends mehr ausgegeben. Nettopreise unverändert, Kontrollpreis und Anfahrt bleiben weg.
2. **Karriereseite**: gewerbliche Stellen 15–20 €/Std. je nach Erfahrung; „Aushilfe Treppenhausreinigung (m/w/d)“, Minijob, Gleitzeit, kein Winterdienst; Hausmeister/in und Allrounder mit Gleitzeit/flexibel, Winterdienst-Bereitschaft nur im Winter (werktags bis 7 Uhr, wetterabhängig Wochenende/Feiertage); Allrounder + „kleine Reparaturen und kleine Ausbesserungsarbeiten“; Infokarten und Meta-Description angepasst.
3. **Abgleich mit Live-Version**: Dieser Arbeitsstand enthielt die zwei bereits live geschalteten Webseiten-Commits (Microsoft Clarity nur nach Einwilligung, Search-Console-Datei, Datenschutz 4a) noch nicht. Diese Änderungen (nur `webseite/build.py`, `webseite/static/`) wurden übernommen, damit die neue Version nichts Live-Geschaltetes zurücknimmt. Beim Commit die neue Datei `webseite/static/google16000fab744ae7ec.html` mit aufnehmen.

## Prüfung
- `python3 webseite/build.py`: 15 Seiten gebaut.
- `grep -rn "inkl. 19" webseite/public`: keine Treffer.
- `python3 werkzeuge/preise.py --pruefen`: Preise stimmen überein (Warnung zu einem veralteten Preis nur in `marketing/seo/konkurrenz.md` – Konkurrenzpreis, nicht Webseite).
- Playwright, alle 15 Seiten auf Desktop 1366 px und iPhone 13: keine Konsolenfehler, kein horizontales Scrollen (innerWidth 390), Bilder/Schriften geladen, alle 13 internen Links erreichbar. Preisrechner zeigt nur Nettozeilen.
- `python3 webseite/freigabe.py`: 0 neu, 15 geändert, Prüfung ok (viele Seiten nur wegen neuer Versionsnummer von app.js).

## Freigabe nötig
- Freigabe-Übersicht `webseite/freigabe/index.html` – Inhaber schreibt „Webseite freigeben“. Nicht committet.

## Fragen / Hinweise an den Inhaber
- `firma/profil.md` ist bereits auf 15–20 €/h aktualisiert (parallel durch Hauptsitzung); Webseite passt dazu.
- Stellenanzeigen in `personal/stellen/` und Social-Media-Entwürfe werden parallel angepasst – bitte auf gleichen Stand achten (15–20 €, Aushilfe ohne Winterdienst, Gleitzeit).
- Aushilfe: Aufgaben jetzt nur Treppenhaus/Flure/Gemeinschaftsräume/Eingang – Mülltonnen und Außenanlagen sind dort nicht mehr genannt. Falls doch gewünscht, kurz Bescheid geben.
- Bitte rechtlich prüfen lassen, ob die Kennzeichnung „für Hausverwaltungen, Vermieter und Gewerbe“ für Ihre Zielgruppe (private Vermieter) ausreicht.

---

## Nachtrag 03.12.2026: Preise wieder mit MwSt. (Inhaber hat umentschieden)
Inhaber: „Dann lass die Preise mit MwSt., damit rechtlich alles sauber ist.“
- **Rückgängig gemacht** (Punkt 1 oben ist damit hinfällig): Die Preisdarstellung ist wieder genau wie auf der Live-Seite. Auf Leistungskarten, Seitenkästen und Leistungsseiten steht wieder „privat … inkl. 19 % MwSt.“ bzw. „Für Privatkunden (inkl. 19 % MwSt.)“. Im Preisrechner stehen wieder die Winterdienst-Zeile „privat inkl. 19 % MwSt.“ und die Summe inkl. MwSt. Der Hinweis „Alle Preise für Hausverwaltungen, Vermieter und Gewerbe … Privatkunden erhalten ein individuelles Angebot.“ ist entfernt. Kontrollpreis und Anfahrt bleiben weg (wie live).
  - Technisch: `webseite/static/app.js` = Stand `origin/webseite-live`; in `webseite/build.py` ist alles vor dem Karriere-Abschnitt = Stand `origin/webseite-live`, der Karriere-Abschnitt ist unverändert vom heutigen Stand übernommen.
- **Bleibt**: Karriereseite (15–20 €/h, Aushilfe Treppenhausreinigung ohne Winterdienst, Gleitzeit/flexibel, Winterdienst-Bereitschaft nur bei Hausmeister/in und Allrounder, Allrounder „kleine Reparaturen und kleine Ausbesserungsarbeiten“) sowie die Live-Teile (Clarity nur nach Einwilligung, Search-Console-Datei, Datenschutz 4a, Klick-Ereignisse, Mail-Hilfe).
- **Kleine Korrektur an `webseite/freigabe.py`**: Der Vergleich mit der Live-Version zählte jede Seite als „geändert“ (Zeilenende am Dateiende). Jetzt korrekt.

### Prüfung
- `python3 webseite/build.py`: 15 Seiten gebaut.
- `python3 werkzeuge/preise.py --pruefen`: Preise stimmen überein (nur die bekannte Warnung in `marketing/seo/konkurrenz.md`).
- Playwright, 15 Seiten auf Desktop 1366 px und iPhone 13: keine Konsolenfehler, kein horizontales Scrollen, Bilder/Schriften geladen, interne Links erreichbar. Preisrechner zeigt wieder „inkl. 19 % MwSt.“ mit Summe.
- `git diff origin/webseite-live --stat -- webseite/public`: nur `karriere.html` (27+/28−). Außerdem wird `google16000fab744ae7ec.html` als „gelöscht“ angezeigt, weil die Datei lokal noch nicht eingecheckt ist. Sie ist vorhanden und muss beim Commit mit aufgenommen werden (`webseite/static/` und `webseite/public/`).
- `python3 webseite/freigabe.py`: 0 neu, 1 geändert (karriere.html), Prüfung ok. `webseite/freigabe/aenderungen.md` beschreibt nur noch die Karriereseite.

### Freigabe nötig
- Freigabe-Übersicht `webseite/freigabe/index.html` (nur Karriereseite). Nicht committet.
