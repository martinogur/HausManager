"""Löschfristen für Bewerbungen (DSGVO Art. 17, AGG-Frist 6 Monate).

Nur Beispieldaten (example.org). Keine externen Aufrufe.
"""

from datetime import timedelta

import pytest
from django.core.management import call_command
from django.db import connection
from django.utils import timezone

from agenten import automatisierung
from agenten.models import Automatisierung, Freigabe
from dokumente.models import Dokument
from kommunikation.models import EmailProtokoll
from personal import loeschung
from personal.models import Bewerbung, Stelle

pytestmark = pytest.mark.django_db

GESTERN = timezone.localdate() - timedelta(days=1)


@pytest.fixture
def stelle():
    return Stelle.objects.create(titel="Aushilfe (Pytest)", beschaeftigung="minijob")


@pytest.fixture
def speicher(settings, tmp_path):
    settings.MEDIA_ROOT = tmp_path
    return tmp_path


def _bewerbung(stelle, nachname, status="absage", faellig=True):
    b = Bewerbung.objects.create(stelle=stelle, vorname="Test", nachname=nachname, status=status,
                                 email=f"{nachname.lower()}@example.org", datenschutz_ok_am=timezone.now())
    if faellig:
        Bewerbung.objects.filter(pk=b.pk).update(loeschen_ab=GESTERN)
    return Bewerbung.objects.get(pk=b.pk)


def _unterlage(bewerbung, speicher, name="lebenslauf.pdf"):
    schluessel = f"bewerbungen/{bewerbung.pk}/{name}"
    datei = speicher / schluessel
    datei.parent.mkdir(parents=True, exist_ok=True)
    datei.write_bytes(b"%PDF-Beispiel")
    Dokument.objects.create(dateiname=name, mime_typ="application/pdf", groesse_bytes=13, sha256=str(bewerbung.pk),
                            speicher_schluessel=schluessel, kategorie="bewerbung", bewerbung=bewerbung)
    return datei


def test_faellige_abgesagte_bewerbung_wird_vollstaendig_geloescht(stelle, speicher, django_capture_on_commit_callbacks):
    b = _bewerbung(stelle, "Loeschmich")
    datei = _unterlage(b, speicher)
    EmailProtokoll.objects.create(richtung="eingang", postfach="info@example.org", von=b.email,
                                  an=["info@example.org"], betreff="Bewerbung", bewerbung=b)

    with django_capture_on_commit_callbacks(execute=True):
        ergebnis = loeschung.loeschfristen_anwenden()

    assert ergebnis["geloescht"] == [b.bewerbungsnummer]
    assert ergebnis["dateien_entfernt"] == 1
    assert not Bewerbung.objects.filter(pk=b.pk).exists()
    assert not Dokument.objects.filter(bewerbung_id=b.pk).exists()
    assert not EmailProtokoll.objects.filter(von=b.email).exists()
    assert not datei.exists()
    with connection.cursor() as c:
        c.execute("SELECT count(*) FROM audit_log WHERE alt::text ILIKE %s OR neu::text ILIKE %s",
                  ["%loeschmich%", "%loeschmich%"])
        assert c.fetchone()[0] == 0


def test_datei_wird_erst_nach_dem_commit_entfernt(stelle, speicher, django_capture_on_commit_callbacks):
    b = _bewerbung(stelle, "Spaeter")
    datei = _unterlage(b, speicher)
    with django_capture_on_commit_callbacks(execute=False) as rueckrufe:
        loeschung.loeschfristen_anwenden()
    assert datei.exists(), "Rollback muss die Datei unberührt lassen"
    for rueckruf in rueckrufe:
        rueckruf()
    assert not datei.exists()


def test_nicht_faellige_bewerbung_bleibt(stelle):
    b = _bewerbung(stelle, "Nochnicht", faellig=False)
    ergebnis = loeschung.loeschfristen_anwenden()
    assert ergebnis["geloescht"] == [] and Bewerbung.objects.filter(pk=b.pk).exists()


@pytest.mark.parametrize("status", ["eingegangen", "gesichtet", "absage", "zurueckgezogen"])
def test_abgeschlossene_oder_liegengebliebene_status_werden_geloescht(stelle, status):
    b = _bewerbung(stelle, f"Status{status}", status=status)
    assert loeschung.loeschfristen_anwenden()["geloescht"] == [b.bewerbungsnummer]


@pytest.mark.parametrize("status", ["gespraech", "probearbeit", "zusage"])
def test_laufende_oder_zugesagte_bewerbung_wird_nur_zur_pruefung_vorgelegt(stelle, status):
    b = _bewerbung(stelle, f"Pruef{status}", status=status)
    ergebnis = loeschung.loeschfristen_anwenden()
    assert ergebnis["geloescht"] == [] and ergebnis["zu_pruefen"] == [b.bewerbungsnummer]
    assert Bewerbung.objects.filter(pk=b.pk).exists()
    f = Freigabe.objects.get(bezug_tabelle="bewerbungen", bezug_id=b.pk)
    assert f.art == "sonstiges" and f.status == "offen" and b.bewerbungsnummer in f.titel
    assert b.nachname not in f.titel, "Hinweis ohne Namen (Datensparsamkeit)"

    # Täglicher Lauf: kein zweiter Hinweis – auch nicht, wenn der erste schon erledigt ist
    Freigabe.objects.filter(pk=f.pk).update(status="abgelaufen")
    loeschung.loeschfristen_anwenden()
    assert Freigabe.objects.filter(bezug_tabelle="bewerbungen", bezug_id=b.pk).count() == 1


def test_probelauf_loescht_nichts(stelle, speicher, django_capture_on_commit_callbacks):
    b = _bewerbung(stelle, "Probe")
    datei = _unterlage(b, speicher)
    z = _bewerbung(stelle, "Probezusage", status="zusage")
    with django_capture_on_commit_callbacks(execute=True):
        ergebnis = loeschung.loeschfristen_anwenden(trocken=True)
    assert ergebnis["trocken"] is True
    assert ergebnis["geloescht"] == [b.bewerbungsnummer] and ergebnis["zu_pruefen"] == [z.bewerbungsnummer]
    assert Bewerbung.objects.filter(pk=b.pk).exists() and datei.exists()
    assert not Freigabe.objects.filter(bezug_id=z.pk).exists()


def test_einzelne_bewerbung_auf_wunsch_loeschen(stelle):
    """Auskunfts-/Löschbegehren (Art. 17) vor Fristablauf: gezielt eine Bewerbung löschen."""
    b = _bewerbung(stelle, "Aufwunsch", status="gespraech", faellig=False)
    ergebnis = loeschung.bewerbung_loeschen(b.pk)
    assert ergebnis["bewerbungsnummer"] == b.bewerbungsnummer
    assert not Bewerbung.objects.filter(pk=b.pk).exists()


@pytest.mark.parametrize("schluessel", ["../ausserhalb.txt", "/etc/hostname", "bewerbungen/../../ausserhalb.txt"])
def test_dateien_ausserhalb_des_speichers_werden_nie_angefasst(speicher, schluessel):
    draussen = speicher.parent / "ausserhalb.txt"
    draussen.write_text("bleibt")
    assert loeschung.dateien_entfernen([schluessel]) == 0
    assert draussen.exists()


def test_fehlende_datei_ist_kein_fehler(speicher):
    assert loeschung.dateien_entfernen(["bewerbungen/gibt-es-nicht.pdf"]) == 0


def test_automatisierung_laeuft_taeglich_nachts(stelle):
    automatisierung.synchronisieren()
    d = automatisierung.AUTOMATISIERUNGEN["loeschfristen"]
    assert d.ausloeser == "zeitplan:taeglich 03:30"
    assert Automatisierung.objects.get(code="loeschfristen").aktiv
    b = _bewerbung(stelle, "Nachtlauf")
    jetzt = timezone.localtime().replace(hour=3, minute=31)
    assert "loeschfristen" in automatisierung.zeitplan_ausfuehren(jetzt)
    assert not Bewerbung.objects.filter(pk=b.pk).exists()


def test_befehl_mit_probelauf(stelle, capsys):
    b = _bewerbung(stelle, "Befehl")
    call_command("loeschfristen", "--trocken")
    ausgabe = capsys.readouterr().out
    assert "Probelauf" in ausgabe and b.bewerbungsnummer in ausgabe
    assert Bewerbung.objects.filter(pk=b.pk).exists()
    call_command("loeschfristen")
    assert not Bewerbung.objects.filter(pk=b.pk).exists()


def test_loeschen_im_admin_ist_vollstaendig(stelle, admin_benutzer):
    from django.contrib import admin
    from django.test import RequestFactory

    einzeln, mehrere = _bewerbung(stelle, "Admineinzeln"), _bewerbung(stelle, "Adminmehrere")
    request = RequestFactory().post("/")
    request.user = admin_benutzer
    modeladmin = admin.site._registry[Bewerbung]
    modeladmin.delete_model(request, einzeln)
    modeladmin.delete_queryset(request, Bewerbung.objects.filter(pk=mehrere.pk))
    assert not Bewerbung.objects.filter(pk__in=[einzeln.pk, mehrere.pk]).exists()
    with connection.cursor() as c:
        c.execute("SELECT count(*) FROM audit_log WHERE tabelle = 'bewerbungen' AND aktion = 'DELETE' "
                  "AND datensatz_id = ANY(%s) AND alt->>'anonymisiert' = 'true'", [[einzeln.pk, mehrere.pk]])
        assert c.fetchone()[0] == 2
