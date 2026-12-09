-- Tests für die Erweiterung 0005 (Löschfristen Leads 24 Monate ohne Aktivität, Protokolle 12 Monate).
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

-- ---------------------------------------------------------------- Testdaten
-- d1: alt, ohne Aktivität (wird gelöscht)        d2: alt, aber Kontakt vor 3 Monaten (bleibt)
-- d3: alt, mit Widerspruch (wird Sperrvermerk)    d4: alt, gewonnen (bleibt, Kunde)     d5: neu (bleibt)
-- d6: alt, aber Wiedervorlage in der Zukunft (bleibt)
INSERT INTO benutzer (id, email, anzeigename, rolle) VALUES
  ('00000000-0000-0000-0000-0000000000d0', 'buero-leads@example.org', 'Büro', 'buero');
INSERT INTO kunden (id, name, typ, plz, ort) VALUES
  ('d0000000-0000-0000-0000-0000000000c1', 'Gewonnen Verwaltung Test', 'hausverwaltung', '33330', 'Beispielstadt');
INSERT INTO leads (id, externe_ref, firma, zielgruppe, strasse, plz, ort, telefon, email, ansprechpartner, position,
                   quelle, notizen, status, kunde_id) VALUES
  ('d1000000-0000-0000-0000-000000000001', 'T001', 'Altverwaltung Test', 'hausverwaltung', 'Teststraße 1', '33330',
   'Beispielstadt', '05241 000001', 'info@altverwaltung.example.org', 'Anna Altlead', 'Inhaberin',
   'https://altverwaltung.example.org/impressum', 'Anna Altlead mag Briefe', 'kontaktiert', NULL),
  ('d1000000-0000-0000-0000-000000000002', 'T002', 'Aktivverwaltung Test', 'hausverwaltung', 'Teststraße 2', '33330',
   'Beispielstadt', NULL, NULL, 'Bernd Aktiv', NULL, 'https://aktiv.example.org/impressum', NULL, 'kontaktiert', NULL),
  ('d1000000-0000-0000-0000-000000000003', 'T003', 'Sperrverwaltung Test', 'hausverwaltung', 'Teststraße 3', '33330',
   'Beispielstadt', '05241 000003', 'info@sperr.example.org', 'Clara Sperrlead', 'Geschäftsführerin',
   'https://sperr.example.org/impressum', 'Clara Sperrlead: bitte keine Werbung', 'kontaktiert', NULL),
  ('d1000000-0000-0000-0000-000000000004', 'T004', 'Gewonnen Verwaltung Test', 'hausverwaltung', NULL, '33330',
   'Beispielstadt', NULL, NULL, 'Dora Kundin', NULL, 'https://gewonnen.example.org/impressum', NULL, 'gewonnen',
   'd0000000-0000-0000-0000-0000000000c1'),
  ('d1000000-0000-0000-0000-000000000005', 'T005', 'Neuverwaltung Test', 'hausverwaltung', NULL, '33330',
   'Beispielstadt', NULL, NULL, 'Emil Neulead', NULL, 'https://neu.example.org/impressum', NULL, 'neu', NULL),
  ('d1000000-0000-0000-0000-000000000006', 'T006', 'Wiedervorlage Verwaltung Test', 'hausverwaltung', NULL, '33330',
   'Beispielstadt', NULL, NULL, 'Fritz Spaeter', NULL, 'https://spaeter.example.org/impressum', NULL, 'kontaktiert', NULL);
UPDATE leads SET wiedervorlage_am = current_date + 30 WHERE id = 'd1000000-0000-0000-0000-000000000006';
INSERT INTO lead_kontakte (id, lead_id, kanal, richtung, zeitpunkt, zusammenfassung, durch) VALUES
  ('d2000000-0000-0000-0000-000000000001', 'd1000000-0000-0000-0000-000000000001', 'brief', 'ausgehend',
   now() - interval '30 months', 'Brief an Anna Altlead', 'buero-leads@example.org'),
  ('d2000000-0000-0000-0000-000000000002', 'd1000000-0000-0000-0000-000000000002', 'telefon', 'ausgehend',
   now() - interval '3 months', 'Telefonat mit Bernd Aktiv', 'buero-leads@example.org'),
  ('d2000000-0000-0000-0000-000000000003', 'd1000000-0000-0000-0000-000000000003', 'brief', 'ausgehend',
   now() - interval '30 months', 'Brief an Clara Sperrlead', 'buero-leads@example.org');
-- Widerspruch (Art. 21 DSGVO) für d3
UPDATE leads SET status = 'gesperrt', widerspruch_am = now() - interval '29 months',
       notizen = notizen || E'\nWiderspruch per Telefon (Clara Sperrlead)'
 WHERE id = 'd1000000-0000-0000-0000-000000000003';
-- Alle außer d5 sind seit über 24 Monaten unverändert (geaendert_am für den Test festhalten)
ALTER TABLE leads DISABLE TRIGGER leads_geaendert;
UPDATE leads SET erstellt_am = now() - interval '36 months', geaendert_am = now() - interval '25 months'
 WHERE id <> 'd1000000-0000-0000-0000-000000000005';
ALTER TABLE leads ENABLE TRIGGER leads_geaendert;

INSERT INTO agenten (code, name, beschreibung) VALUES ('sales_test', 'Sales (Test)', 'Test');
INSERT INTO agenten_auftraege (id, agent, aufgabe, eingabe, ergebnis, status, ausgeloest_von, beendet_am) VALUES
  ('d3000000-0000-0000-0000-000000000001', 'sales_test', 'lead_bewerten',
   '{"lead_id": "d1000000-0000-0000-0000-000000000001"}', '{"hinweis": "Anna Altlead anschreiben"}', 'erledigt', 'test', now()),
  ('d3000000-0000-0000-0000-000000000003', 'sales_test', 'lead_bewerten',
   '{"lead_id": "d1000000-0000-0000-0000-000000000003"}', '{"hinweis": "Clara Sperrlead anschreiben"}', 'erledigt', 'test', now()),
  ('d3000000-0000-0000-0000-000000000002', 'sales_test', 'lead_bewerten',
   '{"lead_id": "d1000000-0000-0000-0000-000000000002"}', '{"hinweis": "Bernd Aktiv anrufen"}', 'erledigt', 'test', now());
INSERT INTO agenten_protokoll (auftrag_id, art, inhalt) VALUES
  ('d3000000-0000-0000-0000-000000000001', 'freigabe', '{"titel": "Brief an Anna Altlead"}'),
  ('d3000000-0000-0000-0000-000000000003', 'freigabe', '{"titel": "Brief an Clara Sperrlead"}'),
  ('d3000000-0000-0000-0000-000000000002', 'freigabe', '{"titel": "Anruf bei Bernd Aktiv"}');
INSERT INTO freigaben (id, art, titel, vorschlag, bezug_tabelle, bezug_id, angefordert_von, agenten_auftrag_id) VALUES
  ('d4000000-0000-0000-0000-000000000001', 'lead_kontakt', 'Brief an Anna Altlead',
   '{"text": "Sehr geehrte Frau Altlead"}', 'leads', 'd1000000-0000-0000-0000-000000000001', 'agent:sales_test',
   'd3000000-0000-0000-0000-000000000001'),
  ('d4000000-0000-0000-0000-000000000003', 'lead_kontakt', 'Brief an Clara Sperrlead',
   '{"text": "Sehr geehrte Frau Sperrlead"}', 'leads', 'd1000000-0000-0000-0000-000000000003', 'agent:sales_test',
   'd3000000-0000-0000-0000-000000000003');
UPDATE ereignisse SET daten = '{"firma": "Altverwaltung Test"}' WHERE bezug_tabelle = 'leads'
   AND bezug_id = 'd1000000-0000-0000-0000-000000000001';

-- ---------------------------------------------------------------- 1 Parameter und Auswahl
SELECT pg_temp.pruefe((SELECT wert::text = '24' FROM firmenparameter WHERE schluessel = 'loeschfrist_leads_monate'),
    'Firmenparameter Löschfrist Leads = 24 Monate');
SELECT pg_temp.pruefe((SELECT wert::text = '12' FROM firmenparameter WHERE schluessel = 'loeschfrist_protokolle_monate'),
    'Firmenparameter Löschfrist Protokolle = 12 Monate');

CREATE TEMP TABLE faellig AS SELECT * FROM leads_loeschfaellig(now() - interval '24 months');
SELECT pg_temp.pruefe((SELECT array_agg(id ORDER BY id) FROM faellig)
    = ARRAY['d1000000-0000-0000-0000-000000000001', 'd1000000-0000-0000-0000-000000000003']::uuid[],
    'Fällig: nur Leads ohne Aktivität seit 24 Monaten (nicht gewonnen, kein jüngerer Kontakt, keine Wiedervorlage)');
SELECT pg_temp.pruefe((SELECT sperrvermerk FROM faellig WHERE id = 'd1000000-0000-0000-0000-000000000003')
    AND NOT (SELECT sperrvermerk FROM faellig WHERE id = 'd1000000-0000-0000-0000-000000000001'),
    'Lead mit Widerspruch wird als Sperrvermerk erkannt');

-- ---------------------------------------------------------------- 2 Unbekannter Lead
SELECT pg_temp.muss_scheitern($$SELECT lead_loeschen('d1000000-0000-0000-0000-0000000000ff')$$, 'P0002',
    'Unbekannter Lead wird gemeldet');

-- ---------------------------------------------------------------- 3 Lead ohne Sperre: vollständig löschen
CREATE TEMP TABLE erg1 AS SELECT lead_loeschen('d1000000-0000-0000-0000-000000000001') AS r;
SELECT pg_temp.pruefe((SELECT r->>'aktion' = 'geloescht' AND r->>'leadnummer' ~ '^LD-' FROM erg1), 'Ergebnis: gelöscht, mit Lead-Nummer');
SELECT pg_temp.pruefe((SELECT (r->>'kontakte')::int = 1 AND (r->>'freigaben')::int = 1 AND (r->>'agentenauftraege')::int = 1 FROM erg1),
    'Ergebnis zählt Kontakte, Freigaben und Agentenaufträge');
SELECT pg_temp.pruefe(current_setting('hh.loeschlauf', true) IS DISTINCT FROM 'an', 'Löschlauf-Schalter ist danach wieder aus');
SELECT pg_temp.pruefe(NOT EXISTS (SELECT 1 FROM leads WHERE id = 'd1000000-0000-0000-0000-000000000001'), 'Lead gelöscht');
SELECT pg_temp.pruefe(NOT EXISTS (SELECT 1 FROM lead_kontakte WHERE id = 'd2000000-0000-0000-0000-000000000001'), 'Kontakte gelöscht');
SELECT pg_temp.pruefe((SELECT status = 'abgelaufen' AND titel NOT LIKE '%Altlead%' AND vorschlag = '{"anonymisiert": true}'
                       FROM freigaben WHERE id = 'd4000000-0000-0000-0000-000000000001'), 'Freigabe anonymisiert und abgelaufen');
SELECT pg_temp.pruefe((SELECT ergebnis = '{"anonymisiert": true}' FROM agenten_auftraege WHERE id = 'd3000000-0000-0000-0000-000000000001'),
    'Agentenauftrag anonymisiert');
SELECT pg_temp.pruefe((SELECT bool_and(inhalt = '{"anonymisiert": true}') FROM agenten_protokoll
                       WHERE auftrag_id = 'd3000000-0000-0000-0000-000000000001'), 'Agenten-Protokoll anonymisiert');
SELECT pg_temp.pruefe(NOT EXISTS (SELECT 1 FROM ereignisse WHERE bezug_id = 'd1000000-0000-0000-0000-000000000001' AND daten <> '{}'),
    'Ereignis-Daten geleert');
SELECT pg_temp.pruefe(NOT EXISTS (SELECT 1 FROM audit_log WHERE alt::text ILIKE '%altlead%' OR neu::text ILIKE '%altlead%'
                                  OR alt::text ILIKE '%altverwaltung%' OR neu::text ILIKE '%altverwaltung%'),
    'Audit-Log enthält keine Daten des gelöschten Leads mehr');
SELECT pg_temp.pruefe(EXISTS (SELECT 1 FROM audit_log WHERE tabelle = 'leads' AND aktion = 'DELETE'
                              AND datensatz_id = 'd1000000-0000-0000-0000-000000000001' AND alt->>'leadnummer' ~ '^LD-'),
    'Löschung bleibt im Audit-Log nachweisbar (nur Lead-Nummer)');

-- ---------------------------------------------------------------- 4 Lead mit Widerspruch: Sperrvermerk ohne Personendaten
CREATE TEMP TABLE erg3 AS SELECT lead_loeschen('d1000000-0000-0000-0000-000000000003') AS r;
SELECT pg_temp.pruefe((SELECT r->>'aktion' = 'sperrvermerk' FROM erg3), 'Ergebnis: Sperrvermerk');
SELECT pg_temp.pruefe((SELECT firma = 'Sperrverwaltung Test' AND plz = '33330' AND externe_ref = 'T003' AND status = 'gesperrt'
                              AND widerspruch_am IS NOT NULL AND anonymisiert_am IS NOT NULL
                       FROM leads WHERE id = 'd1000000-0000-0000-0000-000000000003'),
    'Sperrvermerk behält Firma, PLZ, CSV-Ref., Status und Widerspruchsdatum');
SELECT pg_temp.pruefe((SELECT num_nulls(strasse, ort, telefon, email, ansprechpartner, position, notizen, webseite) = 8
                              AND quelle NOT LIKE '%sperr.example.org%'
                       FROM leads WHERE id = 'd1000000-0000-0000-0000-000000000003'),
    'Sperrvermerk ohne Anschrift, Telefon, E-Mail, Ansprechpartner und Notizen');
SELECT pg_temp.pruefe(NOT EXISTS (SELECT 1 FROM lead_kontakte WHERE lead_id = 'd1000000-0000-0000-0000-000000000003'),
    'Kontakte zum Sperrvermerk gelöscht');
SELECT pg_temp.pruefe(NOT EXISTS (SELECT 1 FROM audit_log WHERE alt::text ILIKE '%sperrlead%' OR neu::text ILIKE '%sperrlead%'),
    'Audit-Log enthält keine Personendaten des Sperrvermerks mehr');
SELECT pg_temp.pruefe(NOT EXISTS (SELECT 1 FROM freigaben WHERE titel ILIKE '%sperrlead%' OR vorschlag::text ILIKE '%sperrlead%'),
    'Freigaben zum Sperrvermerk anonymisiert');
SELECT pg_temp.muss_scheitern($$UPDATE leads SET ansprechpartner = 'Clara Sperrlead' WHERE id = 'd1000000-0000-0000-0000-000000000003'$$,
    '23514', 'Sperrvermerk kann nicht wieder mit Personendaten gefüllt werden');
SELECT pg_temp.muss_scheitern($$UPDATE leads SET status = 'neu', widerspruch_am = NULL WHERE id = 'd1000000-0000-0000-0000-000000000003'$$,
    '23514', 'Sperrvermerk bleibt gesperrt');
SELECT pg_temp.muss_scheitern($$INSERT INTO lead_kontakte (lead_id, kanal, richtung, zusammenfassung, durch)
    VALUES ('d1000000-0000-0000-0000-000000000003', 'telefon', 'eingehend', 'Rückruf', 'buero-leads@example.org')$$,
    '23514', 'Zum Sperrvermerk werden keine Kontakte mehr erfasst');
SELECT pg_temp.muss_scheitern($$INSERT INTO leads (firma, zielgruppe, plz, quelle)
    VALUES ('Sperrverwaltung  Test', 'hausverwaltung', '33330', 'https://example.org')$$,
    '23505', 'Sperrvermerk verhindert erneutes Anlegen derselben Firma (Firma + PLZ)');
SELECT pg_temp.pruefe((SELECT count(*) = 0 FROM leads_loeschfaellig(now()) WHERE id = 'd1000000-0000-0000-0000-000000000003'),
    'Sperrvermerk wird nicht erneut bearbeitet');
CREATE TEMP TABLE erg3b AS SELECT lead_loeschen('d1000000-0000-0000-0000-000000000003') AS r;
SELECT pg_temp.pruefe((SELECT r->>'aktion' = 'unveraendert' FROM erg3b)
    AND EXISTS (SELECT 1 FROM leads WHERE id = 'd1000000-0000-0000-0000-000000000003'),
    'Erneuter Aufruf lässt den Sperrvermerk stehen');

-- ---------------------------------------------------------------- 5 Andere Leads bleiben unberührt
SELECT pg_temp.pruefe((SELECT count(*) = 4 FROM leads WHERE id IN ('d1000000-0000-0000-0000-000000000002',
    'd1000000-0000-0000-0000-000000000004', 'd1000000-0000-0000-0000-000000000005', 'd1000000-0000-0000-0000-000000000006')
    AND ansprechpartner IS NOT NULL), 'Aktive, gewonnene, neue und wiedervorgelegte Leads bleiben erhalten');
SELECT pg_temp.pruefe((SELECT inhalt->>'titel' = 'Anruf bei Bernd Aktiv' FROM agenten_protokoll WHERE auftrag_id = 'd3000000-0000-0000-0000-000000000002'),
    'Protokoll eines anderen Leads unverändert');

-- ---------------------------------------------------------------- 6 Protokolle älter als 12 Monate
INSERT INTO agenten_auftraege (id, agent, aufgabe, eingabe, status, ausgeloest_von, beendet_am) VALUES
  ('d5000000-0000-0000-0000-000000000001', 'sales_test', 'alt_erledigt', '{}', 'erledigt', 'test', now() - interval '13 months'),
  ('d5000000-0000-0000-0000-000000000002', 'sales_test', 'alt_offen', '{}', 'wartend', 'test', NULL),
  ('d5000000-0000-0000-0000-000000000003', 'sales_test', 'alt_freigabe', '{}', 'erledigt', 'test', now() - interval '13 months'),
  ('d5000000-0000-0000-0000-000000000004', 'sales_test', 'jung_erledigt', '{}', 'erledigt', 'test', now() - interval '11 months');
UPDATE agenten_auftraege SET erstellt_am = now() - interval '14 months' WHERE id::text LIKE 'd5%';
INSERT INTO agenten_protokoll (auftrag_id, art, inhalt, zeitpunkt) VALUES
  ('d5000000-0000-0000-0000-000000000001', 'start', '{}', now() - interval '13 months'),
  ('d5000000-0000-0000-0000-000000000004', 'start', '{}', now() - interval '11 months');
INSERT INTO freigaben (id, art, titel, angefordert_von, agenten_auftrag_id) VALUES
  ('d4000000-0000-0000-0000-000000000009', 'sonstiges', 'Noch offen', 'agent:sales_test', 'd5000000-0000-0000-0000-000000000003');
INSERT INTO ki_aufrufe (zweck, modell, erfolgreich, erstellt_am) VALUES
  ('test_alt', 'test', true, now() - interval '13 months'), ('test_jung', 'test', true, now() - interval '11 months');
INSERT INTO automatisierungen (code, name, beschreibung, ausloeser) VALUES ('test_auto', 'Test', 'Test', 'zeitplan:test');
INSERT INTO automatisierungs_laeufe (automatisierung, gestartet_am, beendet_am, erfolgreich) VALUES
  ('test_auto', now() - interval '13 months', now() - interval '13 months', true),
  ('test_auto', now() - interval '11 months', now() - interval '11 months', true);
INSERT INTO ereignisse (typ, daten, erstellt_am, verarbeitet_am) VALUES
  ('test.alt', '{}', now() - interval '13 months', now() - interval '13 months'),
  ('test.unverarbeitet', '{}', now() - interval '13 months', NULL);

CREATE TEMP TABLE vorher AS SELECT
  (SELECT count(*) FROM agenten_auftraege) AS auftr, (SELECT count(*) FROM ki_aufrufe) AS ki,
  (SELECT count(*) FROM automatisierungs_laeufe) AS laeufe, (SELECT count(*) FROM ereignisse) AS ereig;
CREATE TEMP TABLE probe AS SELECT protokolle_bereinigen(now() - interval '12 months', true) AS r;
SELECT pg_temp.pruefe((SELECT (r->>'agentenauftraege')::int = 1 AND (r->>'ki_aufrufe')::int = 1
                              AND (r->>'automatisierungs_laeufe')::int = 1 AND (r->>'ereignisse')::int = 1 FROM probe),
    'Probelauf zählt die fälligen Protokolle');
SELECT pg_temp.pruefe((SELECT auftr = (SELECT count(*) FROM agenten_auftraege) AND ki = (SELECT count(*) FROM ki_aufrufe)
                              AND laeufe = (SELECT count(*) FROM automatisierungs_laeufe) AND ereig = (SELECT count(*) FROM ereignisse)
                       FROM vorher), 'Probelauf löscht nichts');

CREATE TEMP TABLE lauf AS SELECT protokolle_bereinigen(now() - interval '12 months') AS r;
SELECT pg_temp.pruefe((SELECT (r->>'agentenauftraege')::int = 1 AND (r->>'agenten_protokoll')::int = 1 FROM lauf),
    'Ergebnis zählt Aufträge und Protokolleinträge');
SELECT pg_temp.pruefe(NOT EXISTS (SELECT 1 FROM agenten_auftraege WHERE id = 'd5000000-0000-0000-0000-000000000001')
    AND NOT EXISTS (SELECT 1 FROM agenten_protokoll WHERE auftrag_id = 'd5000000-0000-0000-0000-000000000001'),
    'Abgeschlossener Auftrag älter als 12 Monate samt Protokoll gelöscht');
SELECT pg_temp.pruefe((SELECT count(*) = 3 FROM agenten_auftraege WHERE id IN ('d5000000-0000-0000-0000-000000000002',
    'd5000000-0000-0000-0000-000000000003', 'd5000000-0000-0000-0000-000000000004')),
    'Offene Aufträge, Aufträge mit offener Freigabe und jüngere Aufträge bleiben');
SELECT pg_temp.pruefe(NOT EXISTS (SELECT 1 FROM ki_aufrufe WHERE zweck = 'test_alt') AND EXISTS (SELECT 1 FROM ki_aufrufe WHERE zweck = 'test_jung'),
    'KI-Aufrufe älter als 12 Monate gelöscht, jüngere bleiben');
SELECT pg_temp.pruefe((SELECT count(*) = 1 FROM automatisierungs_laeufe WHERE automatisierung = 'test_auto'),
    'Automatisierungsläufe älter als 12 Monate gelöscht');
SELECT pg_temp.pruefe(NOT EXISTS (SELECT 1 FROM ereignisse WHERE typ = 'test.alt') AND EXISTS (SELECT 1 FROM ereignisse WHERE typ = 'test.unverarbeitet'),
    'Verarbeitete Ereignisse gelöscht, unverarbeitete bleiben');
SELECT pg_temp.muss_scheitern($$UPDATE agenten_protokoll SET inhalt = '{}'$$, '42501',
    'Agenten-Protokoll bleibt außerhalb der Löschläufe nur anfügbar');

DO $$ BEGIN RAISE NOTICE 'ALLE TESTS BESTANDEN'; END $$;
ROLLBACK;
