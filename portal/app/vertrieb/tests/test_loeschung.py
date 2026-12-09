"""Löschfristen für Leads (24 Monate ohne Aktivität) – Sperrvermerk bei Widerspruch/gesperrt.

Nur Beispieldaten (example.org). Keine externen Aufrufe.
"""

from datetime import timedelta

import pytest
from django.core.management import call_command
from django.db import IntegrityError, connection, transaction
from django.utils import timezone

from agenten import automatisierung
from agenten.models import Automatisierung, Freigabe
from vertrieb import dienste, loeschung
from vertrieb.models import Lead, LeadKontakt

pytestmark = pytest.mark.django_db


def _lead(firma, status="kontaktiert", **kw):
    basis = dict(firma=firma, zielgruppe="hausverwaltung", plz="33330", ort="Beispielstadt", strasse="Teststraße 1",
                 telefon="05241 000000", email="info@verwaltung.example.org", ansprechpartner=f"Ansprech {firma}",
                 quelle="https://verwaltung.example.org/impressum", status=status)
    return Lead.objects.create(**{**basis, **kw})


def _altern(lead, monate=25):
    """Setzt Anlage und letzte Änderung zurück (Trigger geaendert_am kurz aus, nur in der Test-Transaktion)."""
    with connection.cursor() as c:
        c.execute("ALTER TABLE leads DISABLE TRIGGER leads_geaendert")
        c.execute("UPDATE leads SET erstellt_am = now() - make_interval(months => %s), "
                  "geaendert_am = now() - make_interval(months => %s) WHERE id = %s", [monate + 1, monate, lead.pk])
        c.execute("ALTER TABLE leads ENABLE TRIGGER leads_geaendert")
    lead.refresh_from_db()
    return lead


def _kontakt(lead, vor_monaten, text="Brief an die Verwaltung"):
    return LeadKontakt.objects.create(lead=lead, kanal="brief", richtung="ausgehend", durch="buero@example.org",
                                      zusammenfassung=text, zeitpunkt=timezone.now() - timedelta(days=30 * vor_monaten))


def test_lead_ohne_aktivitaet_wird_vollstaendig_geloescht():
    lead = _altern(_lead("Altlead Verwaltung"))
    _kontakt(lead, 30, "Brief an Ansprech Altlead")
    nummer = lead.leadnummer

    ergebnis = loeschung.lead_loeschfristen_anwenden()

    assert ergebnis["geloescht"] == [nummer] and ergebnis["sperrvermerk"] == []
    assert not Lead.objects.filter(pk=lead.pk).exists()
    assert not LeadKontakt.objects.filter(lead_id=lead.pk).exists()
    with connection.cursor() as c:
        c.execute("SELECT count(*) FROM audit_log WHERE alt::text ILIKE %s OR neu::text ILIKE %s", ["%altlead%", "%altlead%"])
        assert c.fetchone()[0] == 0


def test_kontakt_innerhalb_der_frist_haelt_lead_aktiv():
    lead = _altern(_lead("Aktiv Verwaltung"))
    _kontakt(lead, 3)
    assert loeschung.lead_loeschfristen_anwenden()["geloescht"] == []
    assert Lead.objects.filter(pk=lead.pk).exists()


def test_junger_lead_und_gewonnener_lead_bleiben():
    jung = _lead("Jung Verwaltung")
    gewonnen = _lead("Gewonnen Verwaltung", status="qualifiziert")
    dienste.in_kunden_umwandeln(gewonnen)
    _altern(gewonnen)
    ergebnis = loeschung.lead_loeschfristen_anwenden()
    assert ergebnis["geloescht"] == [] and ergebnis["sperrvermerk"] == []
    assert Lead.objects.filter(pk__in=[jung.pk, gewonnen.pk]).count() == 2


def test_widerspruch_wird_sperrvermerk_ohne_personendaten():
    lead = _lead("Sperr Verwaltung", externe_ref="T903", notizen="Ansprech Sperr mag keine Werbung")
    dienste.widerspruch_erfassen(lead, "Telefon, Ansprech Sperr")
    lead = _altern(lead)

    ergebnis = loeschung.lead_loeschfristen_anwenden()

    assert ergebnis["sperrvermerk"] == [lead.leadnummer] and ergebnis["geloescht"] == []
    lead.refresh_from_db()
    assert (lead.firma, lead.plz, lead.externe_ref, lead.status) == ("Sperr Verwaltung", "33330", "T903", "gesperrt")
    assert lead.widerspruch_am is not None and lead.anonymisiert_am is not None
    assert lead.ansprechpartner is None and lead.telefon is None and lead.email is None
    assert lead.strasse is None and lead.notizen is None
    with connection.cursor() as c:
        c.execute("SELECT count(*) FROM audit_log WHERE alt::text ILIKE %s OR neu::text ILIKE %s",
                  ["%ansprech sperr%", "%ansprech sperr%"])
        assert c.fetchone()[0] == 0

    # Der Sperrvermerk verhindert erneutes Anlegen und Anschreiben
    with pytest.raises(IntegrityError), transaction.atomic():
        _lead("Sperr  Verwaltung")
    with pytest.raises(IntegrityError), transaction.atomic():
        _kontakt(lead, 0)
    # Nächster Lauf: nichts mehr zu tun
    assert loeschung.lead_loeschfristen_anwenden()["sperrvermerk"] == []


def test_gesperrter_lead_ohne_widerspruchsdatum_wird_ebenfalls_sperrvermerk():
    lead = _altern(_lead("Gesperrt Verwaltung", status="gesperrt"))
    assert loeschung.lead_loeschfristen_anwenden()["sperrvermerk"] == [lead.leadnummer]
    assert Lead.objects.get(pk=lead.pk).anonymisiert_am is not None


def test_freigabe_zum_lead_wird_anonymisiert():
    from agenten import freigaben

    lead = _lead("Freigabe Verwaltung")
    f = freigaben.anfordern(art="lead_kontakt", titel="Brief an Ansprech Freigabe", begruendung="Test",
                            angefordert_von="agent:sales", bezug=("leads", lead.pk))
    _altern(lead)
    loeschung.lead_loeschfristen_anwenden()
    f = Freigabe.objects.get(pk=f.pk)
    assert f.status == "abgelaufen" and "Ansprech" not in f.titel and f.vorschlag == {"anonymisiert": True}


def test_probelauf_loescht_nichts():
    alt = _altern(_lead("Probe Verwaltung"))
    sperr = _altern(_lead("Probesperr Verwaltung", status="gesperrt"))
    ergebnis = loeschung.lead_loeschfristen_anwenden(trocken=True)
    assert ergebnis["trocken"] is True and ergebnis["monate"] == 24
    assert ergebnis["geloescht"] == [alt.leadnummer] and ergebnis["sperrvermerk"] == [sperr.leadnummer]
    assert Lead.objects.get(pk=alt.pk).ansprechpartner and Lead.objects.get(pk=sperr.pk).anonymisiert_am is None


def test_frist_kommt_aus_den_firmenparametern():
    from agenten.models import Firmenparameter

    lead = _altern(_lead("Kurzfrist Verwaltung"), monate=7)
    assert loeschung.lead_loeschfristen_anwenden(trocken=True)["geloescht"] == []
    Firmenparameter.objects.filter(schluessel="loeschfrist_leads_monate").update(wert=6)
    assert loeschung.lead_loeschfristen_anwenden(trocken=True)["geloescht"] == [lead.leadnummer]


def test_einzelnen_lead_auf_wunsch_loeschen():
    """Löschbegehren (Art. 17) vor Fristablauf."""
    lead = _lead("Wunsch Verwaltung")
    assert loeschung.lead_loeschen(lead.pk)["aktion"] == "geloescht"
    assert not Lead.objects.filter(pk=lead.pk).exists()


def test_loeschen_im_admin_behaelt_sperrvermerk(admin_benutzer):
    from django.contrib import admin
    from django.test import RequestFactory

    normal, sperr = _lead("Admin Verwaltung"), _lead("Adminsperr Verwaltung", status="gesperrt")
    request = RequestFactory().post("/")
    request.user = admin_benutzer
    modeladmin = admin.site._registry[Lead]
    modeladmin.delete_model(request, normal)
    modeladmin.delete_queryset(request, Lead.objects.filter(pk=sperr.pk))
    assert not Lead.objects.filter(pk=normal.pk).exists()
    rest = Lead.objects.get(pk=sperr.pk)
    assert rest.anonymisiert_am is not None and rest.ansprechpartner is None


def test_automatisierung_laeuft_taeglich_nachts():
    automatisierung.synchronisieren()
    d = automatisierung.AUTOMATISIERUNGEN["loeschfristen_leads"]
    assert d.ausloeser == "zeitplan:taeglich 03:40"
    assert Automatisierung.objects.get(code="loeschfristen_leads").aktiv
    lead = _altern(_lead("Nachtlauf Verwaltung"))
    jetzt = timezone.localtime().replace(hour=3, minute=41)
    assert "loeschfristen_leads" in automatisierung.zeitplan_ausfuehren(jetzt)
    assert not Lead.objects.filter(pk=lead.pk).exists()


def test_befehl_mit_probelauf(capsys):
    lead = _altern(_lead("Befehl Verwaltung"))
    call_command("loeschfristen", "--trocken")
    ausgabe = capsys.readouterr().out
    assert "Probelauf" in ausgabe and "Leads" in ausgabe and lead.leadnummer in ausgabe
    assert Lead.objects.filter(pk=lead.pk).exists()
    call_command("loeschfristen")
    assert not Lead.objects.filter(pk=lead.pk).exists()


def test_sperrvermerk_in_der_akquise_ansicht(client, buero_benutzer, angemeldet):
    from django.urls import reverse

    lead = _lead("Ansicht Verwaltung", status="gesperrt")
    loeschung.lead_loeschen(lead.pk)
    angemeldet(client, buero_benutzer)
    url = reverse("cockpit:akquise_lead", args=[lead.pk])
    antwort = client.get(url)
    assert antwort.status_code == 200 and "Ansicht Verwaltung" in antwort.content.decode()
    # Kontakt erfassen wird abgelehnt (Datenbankregel), die Seite bleibt bedienbar
    antwort = client.post(url, {"aktion": "kontakt", "kanal": "brief", "zusammenfassung": "Brief"}, follow=True)
    assert antwort.status_code == 200 and "Nicht zulässig" in antwort.content.decode()
    assert not LeadKontakt.objects.filter(lead_id=lead.pk).exists()
