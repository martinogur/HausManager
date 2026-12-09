-- Rückweg zu 0005_loeschfristen_leads_protokolle.sql (Migration kern.0005 rückwärts).
-- Bereits gelöschte Leads und Protokolle kommen dadurch nicht zurück (Löschung ist endgültig).
-- Sperrvermerke bleiben als gesperrte Leads ohne Personendaten erhalten.
SET search_path = hh, public;

DROP FUNCTION IF EXISTS protokolle_bereinigen(timestamptz, boolean);
DROP FUNCTION IF EXISTS lead_loeschen(uuid);
DROP FUNCTION IF EXISTS leads_loeschfaellig(timestamptz);
DROP TRIGGER IF EXISTS lead_kontakte_sperrvermerk ON lead_kontakte;
DROP FUNCTION IF EXISTS lead_kontakt_sperrvermerk_pruefen();
ALTER TABLE leads DROP CONSTRAINT IF EXISTS leads_sperrvermerk_ohne_personendaten;
ALTER TABLE leads DROP COLUMN IF EXISTS anonymisiert_am;
DELETE FROM firmenparameter WHERE schluessel IN ('loeschfrist_leads_monate', 'loeschfrist_protokolle_monate');
