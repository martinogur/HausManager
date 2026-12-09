"""Löschfrist Leads (Vorschlag SECURITY.md: 24 Monate nach der letzten Aktivität).

* ``lead_loeschfristen_anwenden`` – täglicher Lauf (Automatisierung ``loeschfristen_leads``, 03:40) und Befehl
  ``manage.py loeschfristen [--trocken]``.
* Fällig sind Leads, bei denen seit ``loeschfrist_leads_monate`` (Firmenparameter, Standard 24) nichts passiert ist:
  keine Änderung, kein Kontakt, keine Wiedervorlage. Gewonnene Leads (Kunde) bleiben.
* Datenbankfunktion ``lead_loeschen`` (Erweiterung 0005): normale Leads werden vollständig gelöscht.
  Leads mit Status „gesperrt“ oder Werbewiderspruch bleiben als **Sperrvermerk** (Firma, PLZ, CSV-Referenz,
  Widerspruchsdatum) ohne Personendaten, damit die Firma nicht erneut angeschrieben wird.
  Spuren in Freigaben, Agenten-Protokoll, Ereignissen und Audit-Log werden anonymisiert.
"""

import json

from django.db import connection, transaction
from django.utils import timezone

from agenten.loeschung import frist_monate, grenze_berechnen


def lead_loeschen(lead_id) -> dict:
    """Löscht einen Lead vollständig bzw. macht ihn zum Sperrvermerk (auch auf Wunsch vor Fristablauf)."""
    with transaction.atomic(), connection.cursor() as c:
        c.execute("SELECT lead_loeschen(%s)", [str(lead_id)])
        ergebnis = c.fetchone()[0]
    return json.loads(ergebnis) if isinstance(ergebnis, str) else ergebnis


def lead_loeschfristen_anwenden(stichtag=None, trocken: bool = False) -> dict:
    """Wendet die Löschfrist an. ``trocken``: nur auflisten, nichts ändern."""
    stichtag = stichtag or timezone.localdate()
    monate = frist_monate("loeschfrist_leads_monate", 24)
    grenze = grenze_berechnen(stichtag, monate)
    with connection.cursor() as c:
        c.execute("SELECT id, leadnummer, sperrvermerk FROM leads_loeschfaellig(%s)", [grenze])
        faellig = c.fetchall()
    ergebnis = {"stichtag": stichtag.isoformat(), "monate": monate, "trocken": trocken,
                "geloescht": [n for _, n, sperre in faellig if not sperre],
                "sperrvermerk": [n for _, n, sperre in faellig if sperre]}
    if not trocken:
        with transaction.atomic():
            for lead_id, _, _ in faellig:
                lead_loeschen(lead_id)
    return ergebnis
