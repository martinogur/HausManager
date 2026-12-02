# Portal-Entwickler – Wochenlauf 02.12.2026

## Paket: Löschfristen für Bewerbungen (DSGVO/AGG)
Aus TASKS.md P1 („Löschjobs vor Produktivsetzung“), Teil 1: Bewerbungen.
Bisher wurde die Frist `bewerbungen.loeschen_ab` (6 Monate) nur angezeigt, es löschte aber nichts.
Ein normales `DELETE` hätte außerdem Namen und E-Mail-Adressen im Audit-Log, in Freigaben, im
Agenten-Protokoll und in Ereignissen zurückgelassen.

### Was gebaut wurde (zuerst die Tests)
- **Datenbank-Erweiterung 0004** (`portal/db/erweiterungen/0004_loeschfristen.sql` + Rückweg):
  Funktion `bewerbung_loeschen(uuid)` löscht die Bewerbung, ihre Unterlagen und die E-Mails zur Bewerbung.
  Freigaben, Agentenaufträge, Agenten-Protokoll, Ereignisse und Audit-Log werden anonymisiert.
  Die Löschung selbst bleibt im Audit-Log nachweisbar: Bewerbungsnummer, Zeitpunkt und Benutzer, ohne Personendaten.
  Das Agenten-Protokoll bleibt „nur anfügbar“. Ausnahme ist nur das Anonymisieren innerhalb dieser Funktion.
- **Löschlauf** `personal/loeschung.py`: Gelöscht werden fällige Bewerbungen mit dem Status *eingegangen,
  gesichtet, Absage* oder *zurückgezogen*. Bewerbungen in *Gespräch*, *Probearbeit* oder mit *Zusage* werden
  **nicht** gelöscht. Für sie entsteht einmalig ein Hinweis in den Freigaben, ohne Namen.
  Die Dateien werden erst nach dem Commit aus dem Speicher entfernt. Pfade außerhalb des Speichers werden nie angefasst.
- **Automatisierung** `loeschfristen` (täglich 03:30) und **Befehl** `manage.py loeschfristen [--trocken]` (Probelauf).
- **Django-Admin:** „Löschen“ einer Bewerbung nutzt jetzt dieselbe vollständige Löschung.
  Damit lassen sich auch Löschwünsche nach Art. 17 vor Ablauf der Frist erfüllen.
- Doku: AUTOMATION_MAP.md, TASKS.md, README.md, ROADMAP.md (19 Automatisierungen).

### Tests
- pytest: **241 bestanden**, davon 19 neu in `personal/test_loeschung.py`. Enthalten ist der Migrationstest
  „vor und zurück“ auf einer leeren Datenbank.
- Datenbank-Tests `portal/db/tests/run.sh`: **80 × OK**, davon 22 neu in `test_loeschfristen.sql`.
- `makemigrations --check`: keine Änderungen. `check --deploy`: ohne Befund.
- Screenshots: entfallen, weil sich die Oberfläche nicht ändert (neuer Freigabe-Hinweis in der bestehenden Liste).

## Braucht Freigabe
- Live-Schaltung über `portal-live` (macht die Hauptsitzung).
- Die Automatisierung ist nach dem Abgleich **aktiv** und löscht endgültig. Wer zuerst prüfen möchte:
  im Portal unter „Automatisierungen“ abschalten und `manage.py loeschfristen --trocken` ansehen.

## Fragen an den Inhaber
1. Ist die Regel so richtig? Nach 6 Monaten automatisch löschen bei *eingegangen/gesichtet/Absage/zurückgezogen*.
   Bei *Gespräch/Probearbeit/Zusage* nur ein Hinweis.
2. Sollen E-Mails, die zu einer Bewerbung gehören (Eingang und Antworten), mitgelöscht werden? So ist es jetzt umgesetzt.
3. Bewerbungsdaten können in den verschlüsselten Backups bis zu 12 Monate erhalten bleiben (Aufbewahrung 7 Tage/4 Wochen/12 Monate).
   Das gehört so ins Löschkonzept bzw. VVT. Bitte mit dem Datenschutz-Ansprechpartner bestätigen.

## Vorgemerkt (nächste Pakete)
- Löschjobs Leads (24 Monate ohne Aktivität) und Protokolle (12 Monate).
- Worker-Herzschlag in `/gesund`, Rate-Limit `/api/`.
