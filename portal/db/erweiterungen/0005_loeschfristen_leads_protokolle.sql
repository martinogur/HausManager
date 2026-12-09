-- =============================================================================
-- Hausmeister Helden AI OS – Erweiterung 0005 „Löschfristen Leads und Protokolle“ (DSGVO Art. 5 Abs. 1 e, Art. 17)
--
-- Leads (SECURITY.md, Lösch- und Aufbewahrungsregeln):
--   * Leads ohne Aktivität seit 24 Monaten (Firmenparameter loeschfrist_leads_monate) werden vollständig gelöscht.
--     Aktivität = Anlage, letzte Änderung, letzter Kontakt (lead_kontakte) oder Wiedervorlage-Datum.
--     Gewonnene Leads (Kunde) bleiben unberührt.
--   * Leads mit Status „gesperrt“ oder Werbewiderspruch werden NICHT gelöscht, sondern zum Sperrvermerk:
--     Firma, PLZ, Zielgruppe, CSV-Referenz, Lead-Nummer und Widerspruchsdatum bleiben, damit niemand die Firma
--     erneut anschreibt (Dublettenschutz Firma + PLZ, Import über externe_ref). Alle Personendaten werden entfernt.
--   * Spuren wie bei 0004: Freigaben, Agentenaufträge, Agenten-Protokoll, Ereignisse und Audit-Log werden anonymisiert.
--     Die Löschung bleibt im Audit-Log mit Lead-Nummer nachweisbar.
--
-- Protokolle (12 Monate, Firmenparameter loeschfrist_protokolle_monate):
--   * abgeschlossene Agentenaufträge samt Agenten-Protokoll (ohne offene Freigabe), KI-Aufrufe,
--     abgeschlossene Automatisierungsläufe, verarbeitete Ereignisse.
--   * Nicht erfasst: audit_log und sync_protokoll (eigene Frist offen), verschlüsselte Backups (max. 12 Monate).
--
-- Welche Leads fällig sind, liefert leads_loeschfaellig(); den Lauf steuert die Anwendung (vertrieb/loeschung.py,
-- agenten/loeschung.py, Automatisierungen loeschfristen_leads / loeschfristen_protokolle).
-- Wird von der Migration kern.0005_loeschfristen_leads_protokolle ausgeführt
-- (Rückweg: 0005_loeschfristen_leads_protokolle_zurueck.sql).
-- =============================================================================

SET search_path = hh, public;

INSERT INTO firmenparameter (schluessel, wert, beschreibung) VALUES
  ('loeschfrist_leads_monate',      '24', 'Löschfrist Leads: Monate ohne Aktivität (gesperrte Leads/Widerspruch bleiben als Sperrvermerk ohne Personendaten)'),
  ('loeschfrist_protokolle_monate', '12', 'Löschfrist Protokolle: Agentenaufträge/-Protokoll, KI-Aufrufe, Automatisierungsläufe, verarbeitete Ereignisse');

-- ---------------------------------------------------------------- Sperrvermerk
ALTER TABLE leads ADD COLUMN anonymisiert_am timestamptz;
-- Ein Sperrvermerk bleibt gesperrt und ohne Personendaten – auch wenn ein Programmteil etwas anderes versucht.
ALTER TABLE leads ADD CONSTRAINT leads_sperrvermerk_ohne_personendaten CHECK (
    anonymisiert_am IS NULL OR (
        status = 'gesperrt'
        AND num_nulls(strasse, ort, webseite, telefon, email, ansprechpartner, position, notizen, naechste_aktion,
                      wiedervorlage_am, email_einwilligung, einwilligung_quelle, einladung_beleg, objekte_geschaetzt,
                      leistungsinteresse, score_begruendung, hubspot_company_id, kunde_id) = 18));

CREATE FUNCTION lead_kontakt_sperrvermerk_pruefen() RETURNS trigger LANGUAGE plpgsql AS $$
BEGIN
    IF EXISTS (SELECT 1 FROM leads WHERE id = NEW.lead_id AND anonymisiert_am IS NOT NULL) THEN
        RAISE EXCEPTION 'Lead ist nur noch Sperrvermerk – keine Kontakte erfassen' USING ERRCODE = 'check_violation';
    END IF;
    RETURN NEW;
END $$;
CREATE TRIGGER lead_kontakte_sperrvermerk BEFORE INSERT OR UPDATE ON lead_kontakte
    FOR EACH ROW EXECUTE FUNCTION lead_kontakt_sperrvermerk_pruefen();

-- ---------------------------------------------------------------- Fällige Leads
CREATE FUNCTION leads_loeschfaellig(p_grenze timestamptz)
RETURNS TABLE (id uuid, leadnummer text, sperrvermerk boolean, letzte_aktivitaet timestamptz)
LANGUAGE sql STABLE SET search_path = hh, public AS $$
    SELECT l.id, l.leadnummer, (l.status = 'gesperrt' OR l.widerspruch_am IS NOT NULL),
           greatest(l.erstellt_am, l.geaendert_am, k.letzter, l.wiedervorlage_am::timestamptz)
    FROM leads l
    LEFT JOIN LATERAL (SELECT max(zeitpunkt) AS letzter FROM lead_kontakte WHERE lead_id = l.id) k ON true
    WHERE l.anonymisiert_am IS NULL
      AND l.status <> 'gewonnen'
      AND greatest(l.erstellt_am, l.geaendert_am, k.letzter, l.wiedervorlage_am::timestamptz) < p_grenze
    ORDER BY l.leadnummer;
$$;

-- ---------------------------------------------------------------- Lead löschen bzw. zum Sperrvermerk machen
CREATE FUNCTION lead_loeschen(p_id uuid) RETURNS jsonb
LANGUAGE plpgsql SECURITY DEFINER
SET search_path = hh, public
SET hh.loeschlauf = 'an'
AS $$
DECLARE
    l         leads;
    sperre    boolean;
    kontakte  uuid[];
    auftr     uuid[];
    fgs       uuid[];
    aktion    text;
    marke     constant jsonb := '{"anonymisiert": true}';
BEGIN
    SELECT * INTO l FROM leads WHERE id = p_id FOR UPDATE;
    IF NOT FOUND THEN
        RAISE EXCEPTION 'Lead % nicht gefunden', p_id USING ERRCODE = 'no_data_found';
    END IF;
    IF l.anonymisiert_am IS NOT NULL THEN
        RETURN jsonb_build_object('leadnummer', l.leadnummer, 'aktion', 'unveraendert',
                                  'kontakte', 0, 'freigaben', 0, 'agentenauftraege', 0);
    END IF;
    sperre := l.status = 'gesperrt' OR l.widerspruch_am IS NOT NULL;

    SELECT coalesce(array_agg(k.id), '{}') INTO kontakte FROM lead_kontakte k WHERE k.lead_id = p_id;
    SELECT coalesce(array_agg(a.id), '{}') INTO auftr FROM agenten_auftraege a WHERE a.eingabe->>'lead_id' = p_id::text;
    SELECT coalesce(array_agg(f.id), '{}') INTO fgs FROM freigaben f
     WHERE (f.bezug_tabelle = 'leads' AND f.bezug_id = p_id)
        OR f.agenten_auftrag_id = ANY (auftr)
        OR f.id IN (SELECT k.freigabe_id FROM lead_kontakte k WHERE k.lead_id = p_id AND k.freigabe_id IS NOT NULL);

    UPDATE freigaben
       SET titel = 'Lead ' || l.leadnummer || CASE WHEN sperre THEN ' anonymisiert (Sperrvermerk)' ELSE ' gelöscht (Datenschutz)' END,
           begruendung = NULL, kommentar = NULL, vorschlag = marke,
           status = CASE WHEN status = 'offen' THEN 'abgelaufen'::freigabestatus ELSE status END
     WHERE id = ANY (fgs);
    UPDATE agenten_auftraege
       SET ergebnis = CASE WHEN ergebnis IS NULL THEN NULL ELSE marke END,
           fehler   = CASE WHEN fehler IS NULL THEN NULL ELSE 'anonymisiert' END
     WHERE id = ANY (auftr);
    UPDATE agenten_protokoll SET inhalt = marke WHERE auftrag_id = ANY (auftr) AND inhalt <> marke;
    UPDATE ereignisse SET daten = '{}'
     WHERE (bezug_tabelle = 'leads' AND bezug_id = p_id)
        OR (bezug_tabelle = 'lead_kontakte' AND bezug_id = ANY (kontakte));

    DELETE FROM lead_kontakte WHERE id = ANY (kontakte);
    IF sperre THEN
        UPDATE leads
           SET status = 'gesperrt', anonymisiert_am = now(),
               quelle = 'Sperrvermerk: nicht kontaktieren (Personendaten nach Löschfrist entfernt)',
               strasse = NULL, ort = NULL, entfernung_km = NULL, im_einsatzgebiet = NULL, webseite = NULL,
               telefon = NULL, email = NULL, ansprechpartner = NULL, position = NULL, objekte_geschaetzt = NULL,
               regelmaessiger_bedarf = NULL, geschaetzter_monatsumsatz_cent = NULL, leistungsinteresse = NULL,
               score = NULL, prioritaet = NULL, score_begruendung = NULL, naechste_aktion = NULL,
               wiedervorlage_am = NULL, email_einwilligung = NULL, einwilligung_quelle = NULL,
               einladung_beleg = NULL, kunde_id = NULL, hubspot_company_id = NULL, notizen = NULL
         WHERE id = p_id;
        aktion := 'sperrvermerk';
    ELSE
        DELETE FROM leads WHERE id = p_id;
        aktion := 'geloescht';
    END IF;

    UPDATE audit_log
       SET alt = CASE WHEN alt IS NULL THEN NULL ELSE jsonb_strip_nulls(marke || jsonb_build_object('id', datensatz_id,
                     'leadnummer', CASE WHEN tabelle = 'leads' THEN l.leadnummer END)) END,
           neu = CASE WHEN neu IS NULL THEN NULL ELSE jsonb_strip_nulls(marke || jsonb_build_object('id', datensatz_id,
                     'leadnummer', CASE WHEN tabelle = 'leads' THEN l.leadnummer END)) END
     WHERE (tabelle = 'leads' AND datensatz_id = p_id)
        OR (tabelle = 'lead_kontakte' AND datensatz_id = ANY (kontakte))
        OR (tabelle = 'freigaben' AND datensatz_id = ANY (fgs));

    RETURN jsonb_build_object('leadnummer', l.leadnummer, 'aktion', aktion, 'kontakte', cardinality(kontakte),
                              'freigaben', cardinality(fgs), 'agentenauftraege', cardinality(auftr));
END $$;
REVOKE ALL ON FUNCTION lead_loeschen(uuid) FROM PUBLIC;

-- ---------------------------------------------------------------- Protokolle bereinigen
CREATE FUNCTION protokolle_bereinigen(p_grenze timestamptz, p_trocken boolean DEFAULT false) RETURNS jsonb
LANGUAGE plpgsql
SET search_path = hh, public
AS $$
DECLARE
    auftr     uuid[];
    n_prot    bigint;
    n_ki      bigint;
    n_laeufe  bigint;
    n_ereig   bigint;
BEGIN
    SELECT coalesce(array_agg(a.id), '{}') INTO auftr FROM agenten_auftraege a
     WHERE a.status IN ('erledigt', 'fehlgeschlagen', 'abgebrochen', 'eskaliert') AND a.beendet_am < p_grenze
       AND NOT EXISTS (SELECT 1 FROM freigaben f WHERE f.agenten_auftrag_id = a.id AND f.status = 'offen');
    SELECT count(*) INTO n_prot   FROM agenten_protokoll WHERE auftrag_id = ANY (auftr);
    SELECT count(*) INTO n_ki     FROM ki_aufrufe WHERE erstellt_am < p_grenze;
    SELECT count(*) INTO n_laeufe FROM automatisierungs_laeufe WHERE beendet_am IS NOT NULL AND gestartet_am < p_grenze;
    SELECT count(*) INTO n_ereig  FROM ereignisse WHERE verarbeitet_am IS NOT NULL AND verarbeitet_am < p_grenze;

    IF NOT p_trocken THEN
        DELETE FROM agenten_auftraege WHERE id = ANY (auftr);          -- Agenten-Protokoll per CASCADE
        DELETE FROM ki_aufrufe WHERE erstellt_am < p_grenze;
        DELETE FROM automatisierungs_laeufe WHERE beendet_am IS NOT NULL AND gestartet_am < p_grenze;
        DELETE FROM ereignisse WHERE verarbeitet_am IS NOT NULL AND verarbeitet_am < p_grenze;
    END IF;

    RETURN jsonb_build_object('grenze', p_grenze, 'trocken', p_trocken, 'agentenauftraege', cardinality(auftr),
                              'agenten_protokoll', n_prot, 'ki_aufrufe', n_ki,
                              'automatisierungs_laeufe', n_laeufe, 'ereignisse', n_ereig);
END $$;
REVOKE ALL ON FUNCTION protokolle_bereinigen(timestamptz, boolean) FROM PUBLIC;
