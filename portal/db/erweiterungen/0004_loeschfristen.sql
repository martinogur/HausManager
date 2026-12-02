-- =============================================================================
-- Hausmeister Helden AI OS – Erweiterung 0004 „Löschfristen“ (DSGVO Art. 17, AGG-Frist)
--
-- Bewerbungen haben eine Löschfrist (bewerbungen.loeschen_ab, 6 Monate nach Eingang).
-- Diese Erweiterung liefert die Funktion, die eine Bewerbung VOLLSTÄNDIG entfernt –
-- also auch die Spuren, die Agenten und Protokolle hinterlassen haben:
--   * Bewerbung und Bewerbungsunterlagen (dokumente, per CASCADE)
--   * E-Mails zur Bewerbung (Eingang und Antwortentwürfe)
--   * Freigaben dazu: Titel/Vorschlag/Kommentar anonymisiert, offene → „abgelaufen“
--   * Agentenaufträge dazu: Ergebnis/Fehler anonymisiert; Agenten-Protokoll anonymisiert
--     (Einträge bleiben, damit das Protokoll lückenlos bleibt)
--   * Ereignis-Daten (z. B. Absenderadresse) geleert
--   * Audit-Log: alte/neue Werte durch {"anonymisiert": true, "id": …} ersetzt.
--     Der DELETE-Eintrag bleibt als Nachweis der Löschung (mit Bewerbungsnummer, ohne Personendaten).
--
-- Welche Bewerbungen gelöscht werden, entscheidet die Anwendung (personal/loeschung.py).
-- Die Dateien im Dateispeicher entfernt ebenfalls die Anwendung (Rückgabe „dateien“).
-- Nicht erfasst: verschlüsselte Backups – sie laufen nach ihrer Aufbewahrung (max. 12 Monate) aus.
--
-- Wird von der Migration kern.0004_loeschfristen ausgeführt (Rückweg: 0004_loeschfristen_zurueck.sql).
-- =============================================================================

SET search_path = hh, public;

-- ---------------------------------------------------------------- Agenten-Protokoll: nur anfügen – außer Anonymisierung
-- Im Löschlauf (Schalter hh.loeschlauf, nur innerhalb von bewerbung_loeschen gesetzt) darf ausschließlich
-- der Inhalt durch die Anonymisierungs-Markierung ersetzt werden. Alles andere bleibt verboten.
CREATE FUNCTION agenten_protokoll_schuetzen() RETURNS trigger LANGUAGE plpgsql AS $$
BEGIN
    IF current_setting('hh.loeschlauf', true) = 'an'
       AND NEW.id = OLD.id AND NEW.auftrag_id = OLD.auftrag_id AND NEW.art = OLD.art AND NEW.zeitpunkt = OLD.zeitpunkt
       AND NEW.inhalt = '{"anonymisiert": true}'::jsonb THEN
        RETURN NEW;
    END IF;
    RAISE EXCEPTION '% ist nur anfügbar', TG_TABLE_NAME USING ERRCODE = 'insufficient_privilege';
END $$;
DROP TRIGGER agenten_protokoll_nur_anfuegen ON agenten_protokoll;
CREATE TRIGGER agenten_protokoll_nur_anfuegen BEFORE UPDATE ON agenten_protokoll
    FOR EACH ROW EXECUTE FUNCTION agenten_protokoll_schuetzen();

-- ---------------------------------------------------------------- Bewerbung vollständig löschen
CREATE FUNCTION bewerbung_loeschen(p_id uuid) RETURNS jsonb
LANGUAGE plpgsql SECURITY DEFINER
SET search_path = hh, public
SET hh.loeschlauf = 'an'
AS $$
DECLARE
    nummer   text;
    mails    uuid[];
    doks     uuid[];
    dateien  text[];
    auftr    uuid[];
    fgs      uuid[];
    marke    constant jsonb := '{"anonymisiert": true}';
BEGIN
    SELECT bewerbungsnummer INTO nummer FROM bewerbungen WHERE id = p_id FOR UPDATE;
    IF NOT FOUND THEN
        RAISE EXCEPTION 'Bewerbung % nicht gefunden', p_id USING ERRCODE = 'no_data_found';
    END IF;

    SELECT coalesce(array_agg(id), '{}') INTO mails FROM email_protokolle WHERE bewerbung_id = p_id;
    SELECT coalesce(array_agg(id), '{}'), coalesce(array_agg(speicher_schluessel ORDER BY speicher_schluessel), '{}')
      INTO doks, dateien FROM dokumente WHERE bewerbung_id = p_id;
    SELECT coalesce(array_agg(id), '{}') INTO auftr FROM agenten_auftraege
     WHERE eingabe->>'bewerbung_id' = p_id::text OR eingabe->>'email_id' = ANY (mails::text[]);
    SELECT coalesce(array_agg(id), '{}') INTO fgs FROM freigaben
     WHERE (bezug_tabelle = 'bewerbungen' AND bezug_id = p_id)
        OR (bezug_tabelle = 'email_protokolle' AND bezug_id = ANY (mails))
        OR agenten_auftrag_id = ANY (auftr);

    UPDATE freigaben
       SET titel = 'Bewerbung ' || nummer || ' gelöscht (Datenschutz)', begruendung = NULL, kommentar = NULL,
           vorschlag = marke, status = CASE WHEN status = 'offen' THEN 'abgelaufen'::freigabestatus ELSE status END
     WHERE id = ANY (fgs);
    UPDATE agenten_auftraege
       SET ergebnis = CASE WHEN ergebnis IS NULL THEN NULL ELSE marke END,
           fehler   = CASE WHEN fehler IS NULL THEN NULL ELSE 'anonymisiert' END
     WHERE id = ANY (auftr);
    UPDATE agenten_protokoll SET inhalt = marke WHERE auftrag_id = ANY (auftr) AND inhalt <> marke;
    UPDATE ereignisse SET daten = '{}'
     WHERE (bezug_tabelle = 'email_protokolle' AND bezug_id = ANY (mails))
        OR (bezug_tabelle = 'bewerbungen' AND bezug_id = p_id);

    DELETE FROM email_protokolle WHERE id = ANY (mails);
    DELETE FROM bewerbungen WHERE id = p_id;          -- Unterlagen (dokumente) fallen per CASCADE weg

    UPDATE audit_log
       SET alt = CASE WHEN alt IS NULL THEN NULL ELSE jsonb_strip_nulls(marke || jsonb_build_object('id', datensatz_id,
                     'bewerbungsnummer', CASE WHEN tabelle = 'bewerbungen' THEN nummer END)) END,
           neu = CASE WHEN neu IS NULL THEN NULL ELSE jsonb_strip_nulls(marke || jsonb_build_object('id', datensatz_id,
                     'bewerbungsnummer', CASE WHEN tabelle = 'bewerbungen' THEN nummer END)) END
     WHERE (tabelle = 'bewerbungen' AND datensatz_id = p_id)
        OR (tabelle = 'email_protokolle' AND datensatz_id = ANY (mails))
        OR (tabelle = 'dokumente' AND datensatz_id = ANY (doks))
        OR (tabelle = 'freigaben' AND datensatz_id = ANY (fgs));

    RETURN jsonb_build_object('bewerbungsnummer', nummer, 'dateien', to_jsonb(dateien),
                              'emails', cardinality(mails), 'freigaben', cardinality(fgs),
                              'agentenauftraege', cardinality(auftr));
END $$;
-- Nur der Eigentümer (Anwendungsrolle) darf löschen; die Funktion ändert auch das Audit-Log.
REVOKE ALL ON FUNCTION bewerbung_loeschen(uuid) FROM PUBLIC;
