"""Löschfrist Protokolle (12 Monate): Agentenaufträge + Agenten-Protokoll, KI-Aufrufe, Automatisierungsläufe, Ereignisse.

Nur Beispieldaten. Keine externen Aufrufe.
"""

from datetime import timedelta

import pytest
from django.core.management import call_command
from django.utils import timezone

from agenten import automatisierung, loeschung
from agenten.models import (Agent, AgentenAuftrag, AgentenProtokoll, Automatisierung, AutomatisierungsLauf, Ereignis,
                            Freigabe)
from ki.models import KiAufruf

pytestmark = pytest.mark.django_db


def _vor(monate):
    return timezone.now() - timedelta(days=31 * monate)


@pytest.fixture
def agent():
    return Agent.objects.get_or_create(code="test_loesch", defaults={"name": "Test", "beschreibung": "Test"})[0]


def _auftrag(agent, aufgabe, monate, status="erledigt"):
    a = AgentenAuftrag.objects.create(agent=agent, aufgabe=aufgabe, status=status, ausgeloest_von="test",
                                      beendet_am=_vor(monate) if status != "wartend" else None)
    AgentenProtokoll.objects.create(auftrag=a, art="start", inhalt={"hinweis": "Beispiel"})
    return a


@pytest.fixture
def bestand(agent):
    alt = _auftrag(agent, "alt_erledigt", 13)
    alt_fehler = _auftrag(agent, "alt_fehler", 13, status="fehlgeschlagen")
    jung = _auftrag(agent, "jung_erledigt", 11)
    offen = _auftrag(agent, "alt_wartend", 13, status="wartend")
    mit_freigabe = _auftrag(agent, "alt_freigabe", 13)
    Freigabe.objects.create(art="sonstiges", titel="Noch offen", angefordert_von="agent:test_loesch",
                            agenten_auftrag=mit_freigabe)
    KiAufruf.objects.create(zweck="test_alt", modell="test", erfolgreich=True)
    KiAufruf.objects.create(zweck="test_jung", modell="test", erfolgreich=True)
    KiAufruf.objects.filter(zweck="test_alt").update(erstellt_am=_vor(13))
    auto = Automatisierung.objects.create(code="test_auto_loesch", name="Test", beschreibung="Test", ausloeser="zeitplan:test")
    AutomatisierungsLauf.objects.create(automatisierung=auto, beendet_am=_vor(13), erfolgreich=True)
    AutomatisierungsLauf.objects.create(automatisierung=auto, beendet_am=_vor(11), erfolgreich=True)
    AutomatisierungsLauf.objects.filter(automatisierung=auto, beendet_am__lt=_vor(12)).update(gestartet_am=_vor(13))
    Ereignis.objects.create(typ="test.alt", verarbeitet_am=_vor(13))
    Ereignis.objects.create(typ="test.offen")
    return dict(alt=alt, alt_fehler=alt_fehler, jung=jung, offen=offen, mit_freigabe=mit_freigabe, auto=auto)


def test_protokolle_aelter_als_12_monate_werden_geloescht(bestand):
    ergebnis = loeschung.protokolle_bereinigen()

    assert ergebnis["monate"] == 12 and ergebnis["agentenauftraege"] == 2 and ergebnis["agenten_protokoll"] == 2
    assert not AgentenAuftrag.objects.filter(pk__in=[bestand["alt"].pk, bestand["alt_fehler"].pk]).exists()
    assert not AgentenProtokoll.objects.filter(auftrag_id__in=[bestand["alt"].pk, bestand["alt_fehler"].pk]).exists()
    assert AgentenAuftrag.objects.filter(pk__in=[bestand[k].pk for k in ("jung", "offen", "mit_freigabe")]).count() == 3
    assert list(KiAufruf.objects.filter(zweck__startswith="test_").values_list("zweck", flat=True)) == ["test_jung"]
    assert AutomatisierungsLauf.objects.filter(automatisierung=bestand["auto"]).count() == 1
    assert list(Ereignis.objects.filter(typ__startswith="test.").values_list("typ", flat=True)) == ["test.offen"]


def test_probelauf_loescht_nichts(bestand):
    ergebnis = loeschung.protokolle_bereinigen(trocken=True)
    assert ergebnis["trocken"] is True and ergebnis["agentenauftraege"] == 2 and ergebnis["ki_aufrufe"] >= 1
    assert AgentenAuftrag.objects.filter(pk=bestand["alt"].pk).exists()
    assert KiAufruf.objects.filter(zweck="test_alt").exists()


def test_automatisierung_laeuft_taeglich_nachts(bestand):
    automatisierung.synchronisieren()
    assert automatisierung.AUTOMATISIERUNGEN["loeschfristen_protokolle"].ausloeser == "zeitplan:taeglich 03:50"
    assert Automatisierung.objects.get(code="loeschfristen_protokolle").aktiv
    jetzt = timezone.localtime().replace(hour=3, minute=51)
    assert "loeschfristen_protokolle" in automatisierung.zeitplan_ausfuehren(jetzt)
    assert not AgentenAuftrag.objects.filter(pk=bestand["alt"].pk).exists()


def test_befehl_zeigt_protokolle_im_probelauf(bestand, capsys):
    call_command("loeschfristen", "--trocken")
    ausgabe = capsys.readouterr().out
    assert "Protokolle" in ausgabe and "Agentenaufträge: 2" in ausgabe
    assert AgentenAuftrag.objects.filter(pk=bestand["alt"].pk).exists()
