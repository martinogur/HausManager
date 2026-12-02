-- Rückweg zu 0004_loeschfristen.sql (Migration kern.0004 rückwärts).
-- Bereits gelöschte Bewerbungen kommen dadurch nicht zurück (Löschung ist endgültig).
SET search_path = hh, public;

DROP FUNCTION IF EXISTS bewerbung_loeschen(uuid);
DROP TRIGGER IF EXISTS agenten_protokoll_nur_anfuegen ON agenten_protokoll;
CREATE TRIGGER agenten_protokoll_nur_anfuegen BEFORE UPDATE ON agenten_protokoll
    FOR EACH ROW EXECUTE FUNCTION nur_anfuegen();
DROP FUNCTION IF EXISTS agenten_protokoll_schuetzen();
