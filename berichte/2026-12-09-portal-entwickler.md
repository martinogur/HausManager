# Portal-Entwickler – Wochenlauf 09.12.2026

## Paket: Löschfristen für Leads (24 Monate) und Protokolle (12 Monate)
Aus TASKS.md P1 („Löschjobs vor Produktivsetzung“), Teil 2. Teil 1 waren die Bewerbungen am 02.12.
Ich habe dasselbe Muster wie bei Erweiterung 0004 verwendet: Datenbankfunktion, Löschlauf in der Anwendung,
Automatisierung und Probelauf. Die Tests habe ich zuerst geschrieben.

### Was gebaut wurde
- **Datenbank-Erweiterung 0005**: `portal/db/erweiterungen/0005_loeschfristen_leads_protokolle.sql`, mit Rückweg `…_zurueck.sql`
  und Migration `kern.0005`.
  - Neue Firmenparameter: `loeschfrist_leads_monate` = 24 und `loeschfrist_protokolle_monate` = 12. Beide lassen sich im Portal ändern.
  - `leads_loeschfaellig(grenze)` findet die fälligen Leads. Fällig ist ein Lead, wenn seit der Frist nichts mehr passiert ist:
    keine Änderung, kein Kontakt, keine Wiedervorlage. **Gewonnene Leads bleiben**, weil daraus ein Kunde geworden ist.
  - `lead_loeschen(id)` behandelt zwei Fälle:
    - Ein normaler Lead wird vollständig gelöscht, einschließlich seiner Kontakte.
    - Ein Lead mit Status *gesperrt* oder mit Werbewiderspruch wird zum **Sperrvermerk**. Erhalten bleiben nur Firma, PLZ,
      Zielgruppe, CSV-Referenz, Lead-Nummer und Widerspruchsdatum. Ansprechpartner, Anschrift, Telefon, E-Mail, Notizen und Kontakte werden entfernt.
    - In beiden Fällen werden Freigaben, Agentenaufträge, Agenten-Protokoll, Ereignisse und Audit-Log anonymisiert.
      Die Löschung bleibt mit der Lead-Nummer nachweisbar.
  - Die Datenbank schützt den Sperrvermerk:
    - Er bleibt gesperrt und lässt sich nicht wieder mit Personendaten füllen (CHECK-Regel).
    - Es lassen sich keine Kontakte mehr dazu erfassen.
    - Wird dieselbe Firma mit derselben PLZ erneut angelegt, greift wie bisher der Dublettenschutz. Beim CSV-Import wird sie über `externe_ref` übersprungen.
  - `protokolle_bereinigen(grenze, trocken)` löscht nach 12 Monaten:
    - abgeschlossene Agentenaufträge samt Agenten-Protokoll, außer es ist noch eine Freigabe dazu offen,
    - KI-Aufrufe,
    - abgeschlossene Automatisierungsläufe,
    - verarbeitete Ereignisse.
    - Audit-Log und `sync_protokoll` fasst der Lauf nicht an.
- **Anwendung**:
  - `vertrieb/loeschung.py` und `agenten/loeschung.py`.
  - Zwei neue Automatisierungen: `loeschfristen_leads` (täglich 03:40) und `loeschfristen_protokolle` (täglich 03:50). Insgesamt sind es jetzt 21.
  - Der Befehl `manage.py loeschfristen [--trocken]` zeigt jetzt Bewerbungen, Leads und Protokolle in einem Lauf an.
  - Löschen im Django-Admin nutzt bei Leads dieselbe Funktion. Ein gesperrter Lead bleibt dabei als Sperrvermerk erhalten.
  - Neues Feld „Sperrvermerk seit“ im Admin, nur lesbar.
- **Doku**: AUTOMATION_MAP.md, SECURITY.md (Löschregeln), TASKS.md, README.md, ROADMAP.md, 02-datenmodell.md.
- Die Inhaber-Entscheidungen in `firma/profil.md` (Anfahrt, Kontrolle) habe ich nicht angefasst.

### Tests
- pytest: **259 bestanden**, 17 davon sind neu:
  - 13 in `vertrieb/tests/test_loeschung.py`, darunter ein Test, ob die Akquise-Ansicht mit einem Sperrvermerk funktioniert,
  - 4 in `agenten/tests/test_loeschung_protokolle.py`.
  - Der Migrationstest geht jetzt zusätzlich einzeln von 0005 auf 0004 zurück.
- Datenbank-Tests `portal/db/tests/run.sh`: **119 × OK**, 39 davon neu in `test_loeschfristen_leads.sql`.
- `makemigrations --check`: keine Änderungen. `check --deploy`: ohne Befund.
- Der Probelauf `manage.py loeschfristen --trocken` läuft auf der lokalen Entwicklungsdatenbank. Dort ist die Migration 0005 jetzt angewendet.
- Screenshots: entfallen. Die Oberfläche ist unverändert, nur ein zusätzliches Admin-Feld.

## Braucht Freigabe
- Live-Schaltung über `portal-live`. Das macht die Hauptsitzung.
- Nach dem Abgleich sind beide Automatisierungen **aktiv** und löschen endgültig. Wer vorher prüfen möchte: im Portal abschalten
  und `manage.py loeschfristen --trocken` ansehen. Heute wäre nichts fällig, denn die importierten Leads stammen vom 25.11.2026.

## Fragen an den Inhaber
1. Sind die Fristen richtig? Leads werden **24 Monate** nach der letzten Aktivität gelöscht, Protokolle nach **12 Monaten**.
   Beides stand in SECURITY.md bisher nur als „Vorschlag“.
2. Sperrvermerk: Firma, **PLZ** und CSV-Referenz bleiben zusätzlich zu Firma und Datum erhalten. Sonst würde der Dublettenschutz nicht greifen. Ist das so in Ordnung?
3. Gewonnene Leads werden nie automatisch gelöscht, weil ihre Daten zum Kunden gehören. Soll für sie eine eigene Frist gelten, z. B. nach Vertragsende?
4. Die Quelle `leads/leads.csv` im Repository enthält die Lead-Daten weiterhin. Löscht das Portal einen nicht gesperrten Lead,
   kann ein erneuter Import ihn wieder anlegen. Soll der `lead-finder` gelöschte Leads auch aus der CSV entfernen?
   Alternativ könnte das Portal eine Liste gelöschter Referenzen ohne Personendaten führen.
5. Bei Leads mit HubSpot-ID bleibt der Eintrag in HubSpot bestehen, falls HubSpot genutzt wird (D6). Er müsste dort separat gelöscht werden.
6. Audit-Log und `sync_protokoll` haben noch keine Frist. Vorschlag: Audit-Log 3 Jahre, `sync_protokoll` 12 Monate.
   Bitte mit dem Datenschutz-Ansprechpartner klären.

## Vorgemerkt (nächste Pakete)
- Worker-Herzschlag in `/gesund` und Rate-Limit `/api/`.
- Rolle „Vertrieb“ (Hinweis aus `berichte/2026-12-02-personal-recruiter.md`). Sie darf Angebote und Verträge nur aus der Preisliste erstellen und keine Preise ändern.
  Abweichungen gehen in die Freigaben, und es wird protokolliert, wer was erstellt hat. Das ist die Grundlage für die Provision.
  Notiert in TASKS.md P1, nicht umgesetzt.
