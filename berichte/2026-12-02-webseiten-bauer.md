# Bericht webseiten-bauer – 02.12.2026 (Korrektur Karriereseite)

Anlass: Hinweis des `personal-recruiter` (`berichte/2026-12-02-personal-recruiter.md`). Auf der Live-Seite `karriere.html` standen Zusagen, die der Inhaber nicht bestätigt hat.
Nichts committet, nichts gepusht, nichts veröffentlicht.

## Was geändert wurde (`webseite/build.py`, STELLEN und `karriereseite()`)
**Entfernt** (ohne `[OFFEN]` auf der Seite, einfach weggelassen):
- „Arbeitskleidung, Werkzeug und Reinigungsmittel bekommen Sie von uns“ (Karte „Ausrüstung gestellt“), „Arbeitskleidung, Reinigungsmittel und Geräte stellen wir“, „Arbeitskleidung, Werkzeug und Material werden gestellt“
- „Bezahlte Einarbeitung und bezahltes Probearbeiten“, „Bezahlte Einarbeitung“ (Teilzeit) und „auf Wunsch mit bezahltem Probearbeiten“ (Bewerbungsschritt)
- „Ein kleines, persönliches Team“
- „Feste Einsatzzeiten nach Absprache“ und „Zeiten nach Absprache“ (Karte „Planbare Einsätze“)
- In der Google-Beschreibung (Meta) „Arbeitskleidung gestellt, bezahlte Einarbeitung“

**Geändert / ergänzt** (nur Inhalte aus den Stellenanzeigen, die dort nicht `[OFFEN]` sind):
- Neuer Abschnitt „Arbeitszeiten – ehrlich gesagt“ je Stelle: im Winter früh morgens, wetterabhängig und kurzfristig, auch am Wochenende und an Feiertagen. Außerhalb des Winters Einsätze nach Plan zu üblichen Tageszeiten (Minijob) bzw. überwiegend werktags (Teilzeit)
- Winterdienst steht jetzt als erste Aufgabe. Der Minijob-Titel lautet wie in der Anzeige „Aushilfe Treppenhausreinigung, Außenanlagen & Winterdienst (m/w/d)“
- „Was wir bieten“ enthält nur noch: Schutzausrüstung (gesetzliche Pflicht des Arbeitgebers), Reinigungsmittel und Streugut, Einsatzplan (im Winter wetterabhängig), Einarbeitung ohne „bezahlt“, gesetzlichen Urlaub und Lohnfortzahlung, den Inhaber als festen Ansprechpartner (laut Profil) und beim Minijob die gesetzliche Verdienstgrenze ohne Betrag
- Karten „Sicher arbeiten“ und „Einsätze nach Plan – und nach Wetter“, Karte „Ehrlich gesagt“ mit Wochenende und Feiertagen
- Weiterhin keine Lohnangaben, AGG (m/w/d) und Diskriminierungsfreiheit-Satz unverändert

## Prüfung
- `python3 webseite/build.py`: 15 Seiten gebaut. `python3 werkzeuge/preise.py --pruefen`: Preise stimmen überein
- Playwright `karriere.html` Desktop 1366 px und iPhone 13 (Details aufgeklappt): keine Konsolenfehler, innerWidth 390 bzw. 1366 ohne horizontales Scrollen, Schriften geladen, keine defekten Bilder, alle 11 internen Links 200. Screenshots angesehen
- `webseite/freigabe/aenderungen.md` ergänzt. `python3 webseite/freigabe.py`: 0 neu, 15 geändert, Prüfung ok

## Was braucht Freigabe
- Die Webseiten-Version über die Freigabe-Übersicht (enthält auch die Änderungen vom 01.12.). Die Korrektur ist dringend, weil die falschen Zusagen schon live sind.

## Fragen an den Inhaber
1. Was wird wirklich gestellt (Arbeitskleidung, Winterschuhe, Werkzeug, Diensthandy, Fahrzeug)? Nach Bestätigung trage ich es wieder ein.
2. Sind Einarbeitung und Probearbeit bezahlt?
3. Bitte bestätigen, dass so auf der Seite stehen bleiben darf: „Die ersten Einsätze machen wir gemeinsam“ / „Einarbeitung durch den Inhaber“ und „Reinigungsmittel und Streugut stellen wir“. Das steht in den Anzeigen ohne `[OFFEN]`.
4. Winterdienst-Uhrzeit (z. B. „ab ca. 5 Uhr“), Stundenlohn und Wochenstunden: sobald entschieden, ergänze ich sie.

---

# Nachtrag 02.12.2026 – Karriereseite mit den vier freigegebenen Stellen

Anlass: Inhaber hat am 02.12.2026 „Stellen freigeben“ geschrieben. Nichts committet, nichts gepusht, nichts veröffentlicht.

## Was geändert wurde (`webseite/build.py`, STELLEN und `karriereseite()`)
- Vier aufklappbare Karten nach den Langfassungen in `personal/stellen/`: Aushilfe Treppenhausreinigung, Außenanlagen & Winterdienst (Minijob, 2 Stellen), Hausmeister/Hausmeisterin (Teilzeit, 1 Stelle), Allrounder für Hausmeisterservice (Minijob/Teilzeit/Vollzeit, ca. 25 km um Gütersloh), Mitarbeiter Vertrieb & Kundenbetreuung (Minijob/Teilzeit/Vollzeit, 1 Stelle, vor Ort in Gütersloh). Alle (m/w/d)
- Je Karte: Modell, Ort und Vergütung als Schlagwort. Darunter Aufgaben, Arbeitszeiten, Was Sie mitbringen, Was wir bieten, bei Allrounder/Vertrieb Hinweis zum Minijob, und „So bewerben Sie sich“ (WhatsApp/Telefon/E-Mail, kein Anschreiben nötig, Unterlagen per E-Mail, Link `datenschutz.html#bewerbung`)
- Vergütung: gewerbliche Stellen „15–16 € pro Stunde, je nach Erfahrung“, Vertrieb „Grundgehalt plus Provision für jeden gewonnenen Auftrag“ ohne Beträge. Der Satz „Stundenlohn und Wochenstunden besprechen wir im ersten Gespräch“ ist entfernt, die Karte „Offen über Geld reden“ heißt jetzt „Klare Bezahlung“
- Arbeitszeiten der drei gewerblichen Stellen: „werktags bis 7 Uhr geräumt und gestreut“ (Profil), wetterabhängig auch am Wochenende und an Feiertagen. Beim Vertrieb gibt es keinen Winterdienst-Hinweis
- Datenschutz-Absatz um den WhatsApp/Meta-Hinweis aus den Anzeigen ergänzt. AGG-Satz unverändert
- Seitentitel und Meta-Description nennen alle vier Jobs und die Bezahlung. JSON-LD JobPosting gab es bisher nicht, deshalb wurde keins ergänzt (siehe Frage 3)
- Bewusst weggelassen, weil `[OFFEN]`: Wochenstunden, Uhrzeiten, Arbeitskleidung/Werkzeug/Fahrzeug/Diensthandy, bezahlte Einarbeitung/Probearbeit, Zuschläge, Befristung/Urlaubstage, Provisionshöhe, Führerschein bei Minijob/Teilzeit. Auf der Seite steht 0× „OFFEN“

## Prüfung
- `python3 webseite/build.py`: 15 Seiten. `python3 werkzeuge/preise.py --pruefen`: Preise stimmen überein
- Playwright, Desktop 1366 px und iPhone 13 (karriere.html und index.html): 4 von 4 Karten lassen sich aufklappen, keine Konsolenfehler, innerWidth 390 bzw. 1366 ohne horizontales Scrollen, Archivo und Inter geladen, keine defekten Bilder, alle internen Links 200. Screenshots angesehen
- Gegenüber `origin/webseite-live` ist laut git-diff nur `karriere.html` geändert. `python3 webseite/freigabe.py`: Prüfung ok. Das Skript meldet „0 neu, 15 geändert“, weil es den lokalen Branch `webseite-live` sucht und der nicht existiert (nur `origin/webseite-live`). Die Zahl ist deshalb zu hoch, inhaltlich hat sich nur die Karriereseite geändert

## Was braucht Freigabe
- Diese Webseiten-Version über die Freigabe-Übersicht („Webseite freigeben“)

## Fragen an den Inhaber
1. Wochenstunden, Uhrzeit für den Winterdienst-Beginn, Arbeitskleidung/Werkzeug, bezahlte Einarbeitung: Sobald Sie das entschieden haben, trage ich es ein
2. Höhe von Grundgehalt und Provision im Vertrieb: Soll eine Zahl auf die Seite?
3. Sollen die Stellen als strukturierte Daten (JobPosting) für „Google for Jobs“ ausgezeichnet werden? Dann bräuchte jede Stelle ein Ablaufdatum, und die Daten müssen gepflegt werden, sobald eine Stelle besetzt ist
