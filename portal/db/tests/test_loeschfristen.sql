-- Tests für die Erweiterung 0004 (Löschfristen: Bewerbungen nach Ablauf vollständig löschen).
-- Läuft nach schema.sql + erweiterungen/*.sql in einer Transaktion und wird zurückgerollt.
-- Nur Beispieldaten (example.org).
SET search_path = hh, public;
BEGIN;

CREATE FUNCTION pg_temp.muss_scheitern(sql text, erwarteter_code text, name text) RETURNS void LANGUAGE plpgsql AS $$
BEGIN
    BEGIN
        EXECUTE sql;
    EXCEPTION WHEN others THEN
        IF SQLSTATE = erwarteter_code THEN RAISE NOTICE 'OK   %', name; RETURN; END IF;
        RAISE EXCEPTION 'FEHLER %: falscher Fehlercode % (%), erwartet %', name, SQLSTATE, SQLERRM, erwarteter_code;
    END;
    RAISE EXCEPTION 'FEHLER %: Anweisung hätte scheitern müssen', name;
END $$;
CREATE FUNCTION pg_temp.pruefe(bedingung boolean, name text) RETURNS void LANGUAGE plpgsql AS $$
BEGIN IF bedingung THEN RAISE NOTICE 'OK   %', name; ELSE RAISE EXCEPTION 'FEHLER %', name; END IF; END $$;

-- ---------------------------------------------------------------- Testdaten: eine Bewerbung mit allem, was daran hängt
INSERT INTO benutzer (id, email, anzeigename, rolle) VALUES
  ('00000000-0000-0000-0000-0000000000a1', 'buero-loesch@example.org', 'Büro', 'buero');
INSERT INTO stellen (id, titel, beschaeftigung) VALUES
  ('c1000000-0000-0000-0000-000000000001', 'Aushilfe Reinigung', 'minijob');
INSERT INTO bewerbungen (id, stelle_id, vorname, nachname, email, wohnort, nachricht, datenschutz_ok_am, status) VALUES
  ('c2000000-0000-0000-0000-000000000001', 'c1000000-0000-0000-0000-000000000001', 'Erika', 'Loeschtest',
   'erika.loeschtest@example.org', 'Beispielstadt', 'Ich suche einen Minijob.', now(), 'eingegangen'),
  ('c2000000-0000-0000-0000-000000000002', 'c1000000-0000-0000-0000-000000000001', 'Max', 'Bleibtest',
   'max.bleibtest@example.org', 'Beispielstadt', 'Bleibt erhalten.', now(), 'eingegangen');
UPDATE bewerbungen SET status = 'absage', ki_zusammenfassung = 'Erika Loeschtest, Minijob' WHERE id = 'c2000000-0000-0000-0000-000000000001';
INSERT INTO dokumente (id, dateiname, mime_typ, groesse_bytes, sha256, speicher_schluessel, kategorie, bewerbung_id) VALUES
  ('c3000000-0000-0000-0000-000000000001', 'Lebenslauf_Erika_Loeschtest.pdf', 'application/pdf', 1000, 'abc',
   'bewerbungen/c2/lebenslauf.pdf', 'bewerbung', 'c2000000-0000-0000-0000-000000000001');
INSERT INTO email_protokolle (id, richtung, postfach, von, an, betreff, text_auszug, bewerbung_id) VALUES
  ('c4000000-0000-0000-0000-000000000001', 'eingang', 'info@example.org', 'erika.loeschtest@example.org',
   '{info@example.org}', 'Bewerbung Erika Loeschtest', 'Hallo, ich bin Erika.', 'c2000000-0000-0000-0000-000000000001'),
  ('c4000000-0000-0000-0000-000000000002', 'ausgang', 'info@example.org', 'info@example.org',
   '{erika.loeschtest@example.org}', 'Ihre Bewerbung', 'Guten Tag Erika Loeschtest', 'c2000000-0000-0000-0000-000000000001');
INSERT INTO agenten (code, name, beschreibung) VALUES ('hr_test', 'HR (Test)', 'Test');
INSERT INTO agenten_auftraege (id, agent, aufgabe, eingabe, ergebnis, status, ausgeloest_von, beendet_am) VALUES
  ('c5000000-0000-0000-0000-000000000001', 'hr_test', 'bewerbung_aufnehmen',
   '{"bewerbung_id": "c2000000-0000-0000-0000-000000000001"}', '{"hinweis": "Erika Loeschtest"}', 'erledigt', 'test', now()),
  ('c5000000-0000-0000-0000-000000000002', 'hr_test', 'email_einordnen',
   '{"email_id": "c4000000-0000-0000-0000-000000000001"}', '{"betreff": "Bewerbung Erika Loeschtest"}', 'erledigt', 'test', now()),
  ('c5000000-0000-0000-0000-000000000003', 'hr_test', 'bewerbung_aufnehmen',
   '{"bewerbung_id": "c2000000-0000-0000-0000-000000000002"}', '{"hinweis": "Max Bleibtest"}', 'erledigt', 'test', now());
INSERT INTO agenten_protokoll (auftrag_id, art, inhalt) VALUES
  ('c5000000-0000-0000-0000-000000000001', 'freigabe', '{"titel": "Eingangsbestätigung an Erika Loeschtest"}'),
  ('c5000000-0000-0000-0000-000000000003', 'freigabe', '{"titel": "Eingangsbestätigung an Max Bleibtest"}');
INSERT INTO freigaben (id, art, titel, vorschlag, bezug_tabelle, bezug_id, angefordert_von, agenten_auftrag_id) VALUES
  ('c6000000-0000-0000-0000-000000000001', 'email_versand', 'Eingangsbestätigung an Erika Loeschtest',
   '{"text": "Guten Tag Erika Loeschtest"}', 'email_protokolle', 'c4000000-0000-0000-0000-000000000002', 'agent:hr_test',
   'c5000000-0000-0000-0000-000000000001'),
  ('c6000000-0000-0000-0000-000000000002', 'sonstiges', 'Bewerbung per E-Mail von erika.loeschtest@example.org',
   '{"zusammenfassung": "Erika sucht Minijob"}', 'email_protokolle', 'c4000000-0000-0000-0000-000000000001', 'agent:hr_test', NULL);
UPDATE freigaben SET status = 'erledigt', entschieden_von = '00000000-0000-0000-0000-0000000000a1', entschieden_am = now(),
       kommentar = 'Erika übernommen' WHERE id = 'c6000000-0000-0000-0000-000000000002';

-- ---------------------------------------------------------------- 1 Protokoll bleibt ohne Löschlauf unveränderbar
SELECT pg_temp.muss_scheitern($$UPDATE agenten_protokoll SET inhalt = '{"anonymisiert": true}'$$, '42501',
    'Agenten-Protokoll ohne Löschlauf weiter nur anfügbar');
SELECT pg_temp.muss_scheitern($$SELECT set_config('hh.loeschlauf', 'an', true); UPDATE agenten_protokoll SET art = 'fehler'$$, '42501',
    'Auch im Löschlauf darf das Protokoll nur anonymisiert, nicht umgeschrieben werden');

-- ---------------------------------------------------------------- 2 Unbekannte Bewerbung
SELECT pg_temp.muss_scheitern($$SELECT bewerbung_loeschen('c2000000-0000-0000-0000-0000000000ff')$$, 'P0002',
    'Unbekannte Bewerbung wird gemeldet');

-- ---------------------------------------------------------------- 3 Löschen
CREATE TEMP TABLE erg AS SELECT bewerbung_loeschen('c2000000-0000-0000-0000-000000000001') AS r;
SELECT pg_temp.pruefe((SELECT r->>'bewerbungsnummer' ~ '^BW-' FROM erg), 'Ergebnis nennt die Bewerbungsnummer');
SELECT pg_temp.pruefe((SELECT r->'dateien' = '["bewerbungen/c2/lebenslauf.pdf"]'::jsonb FROM erg), 'Ergebnis nennt die zu entfernenden Dateien');
SELECT pg_temp.pruefe((SELECT (r->>'emails')::int = 2 AND (r->>'freigaben')::int = 2 FROM erg), 'Ergebnis zählt E-Mails und Freigaben');
SELECT pg_temp.pruefe(current_setting('hh.loeschlauf', true) IS DISTINCT FROM 'an', 'Löschlauf-Schalter ist danach wieder aus');

SELECT pg_temp.pruefe(NOT EXISTS (SELECT 1 FROM bewerbungen WHERE id = 'c2000000-0000-0000-0000-000000000001'), 'Bewerbung gelöscht');
SELECT pg_temp.pruefe(NOT EXISTS (SELECT 1 FROM dokumente WHERE bewerbung_id = 'c2000000-0000-0000-0000-000000000001'
                                  OR id = 'c3000000-0000-0000-0000-000000000001'), 'Bewerbungsunterlagen gelöscht');
SELECT pg_temp.pruefe(NOT EXISTS (SELECT 1 FROM email_protokolle WHERE id IN ('c4000000-0000-0000-0000-000000000001',
                                  'c4000000-0000-0000-0000-000000000002')), 'E-Mails zur Bewerbung gelöscht');
SELECT pg_temp.pruefe((SELECT bool_and(vorschlag = '{"anonymisiert": true}' AND begruendung IS NULL AND kommentar IS NULL
                                       AND titel NOT LIKE '%Erika%' AND titel NOT LIKE '%loeschtest%')
                       FROM freigaben WHERE id IN ('c6000000-0000-0000-0000-000000000001', 'c6000000-0000-0000-0000-000000000002')),
    'Freigaben zur Bewerbung anonymisiert');
SELECT pg_temp.pruefe((SELECT status = 'abgelaufen' FROM freigaben WHERE id = 'c6000000-0000-0000-0000-000000000001'),
    'Offene Freigabe zur Bewerbung ist abgelaufen');
SELECT pg_temp.pruefe((SELECT status = 'erledigt' FROM freigaben WHERE id = 'c6000000-0000-0000-0000-000000000002'),
    'Entschiedene Freigabe behält ihren Status');
SELECT pg_temp.pruefe((SELECT bool_and(ergebnis = '{"anonymisiert": true}') FROM agenten_auftraege
                       WHERE id IN ('c5000000-0000-0000-0000-000000000001', 'c5000000-0000-0000-0000-000000000002')),
    'Ergebnisse der Agentenaufträge anonymisiert');
SELECT pg_temp.pruefe((SELECT inhalt = '{"anonymisiert": true}' AND art = 'freigabe' FROM agenten_protokoll
                       WHERE auftrag_id = 'c5000000-0000-0000-0000-000000000001'),
    'Agenten-Protokoll anonymisiert, Eintrag selbst bleibt (lückenlos)');
SELECT pg_temp.pruefe(NOT EXISTS (SELECT 1 FROM ereignisse WHERE bezug_id = 'c4000000-0000-0000-0000-000000000001' AND daten <> '{}'),
    'Ereignis-Daten (Absender) geleert');
SELECT pg_temp.pruefe(NOT EXISTS (SELECT 1 FROM audit_log WHERE alt::text ILIKE '%loeschtest%' OR neu::text ILIKE '%loeschtest%'
                                  OR alt::text ILIKE '%Erika%' OR neu::text ILIKE '%Erika%'),
    'Audit-Log enthält keine personenbezogenen Daten der Bewerbung mehr');
SELECT pg_temp.pruefe(EXISTS (SELECT 1 FROM audit_log WHERE tabelle = 'bewerbungen' AND aktion = 'DELETE'
                              AND datensatz_id = 'c2000000-0000-0000-0000-000000000001'
                              AND alt->>'anonymisiert' = 'true' AND alt->>'bewerbungsnummer' ~ '^BW-'),
    'Löschung selbst bleibt im Audit-Log nachweisbar (ohne Personendaten)');

-- ---------------------------------------------------------------- 4 Andere Bewerbungen bleiben unberührt
SELECT pg_temp.pruefe(EXISTS (SELECT 1 FROM bewerbungen WHERE id = 'c2000000-0000-0000-0000-000000000002' AND nachname = 'Bleibtest'),
    'Andere Bewerbung bleibt erhalten');
SELECT pg_temp.pruefe((SELECT ergebnis->>'hinweis' = 'Max Bleibtest' FROM agenten_auftraege WHERE id = 'c5000000-0000-0000-0000-000000000003'),
    'Agentenauftrag einer anderen Bewerbung unverändert');
SELECT pg_temp.pruefe((SELECT inhalt->>'titel' LIKE '%Max Bleibtest' FROM agenten_protokoll WHERE auftrag_id = 'c5000000-0000-0000-0000-000000000003'),
    'Protokoll einer anderen Bewerbung unverändert');
SELECT pg_temp.pruefe(EXISTS (SELECT 1 FROM audit_log WHERE tabelle = 'bewerbungen' AND neu->>'nachname' = 'Bleibtest'),
    'Audit-Log anderer Bewerbungen unverändert');

DO $$ BEGIN RAISE NOTICE 'ALLE TESTS BESTANDEN'; END $$;
ROLLBACK;
