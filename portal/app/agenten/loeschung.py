"""Löschfrist Protokolle (Vorschlag SECURITY.md: 12 Monate).

``protokolle_bereinigen`` – täglicher Lauf (Automatisierung ``loeschfristen_protokolle``, 03:50) und Befehl
``manage.py loeschfristen [--trocken]``. Gelöscht wird über die Datenbankfunktion ``protokolle_bereinigen``
(Erweiterung 0005), was älter ist als ``loeschfrist_protokolle_monate`` (Firmenparameter, Standard 12):

* abgeschlossene Agentenaufträge samt Agenten-Protokoll – nicht, solange eine Freigabe dazu offen ist,
* KI-Aufrufe, abgeschlossene Automatisierungsläufe, verarbeitete Ereignisse.

Audit-Log und Integrations-Protokoll (``sync_protokoll``) sind nicht betroffen.
"""

import json
from datetime import date, datetime, time

from django.db import connection, transaction
from django.utils import timezone

from .models import Firmenparameter


def frist_monate(schluessel: str, standard: int) -> int:
    """Löschfrist in Monaten aus den Firmenparametern (mindestens 1)."""
    try:
        wert = int(Firmenparameter.objects.get(schluessel=schluessel).wert)
    except (Firmenparameter.DoesNotExist, TypeError, ValueError):
        wert = standard
    return max(wert, 1)


def _monate_zurueck(tag: date, monate: int) -> date:
    jahr, monat = divmod(tag.year * 12 + tag.month - 1 - monate, 12)
    monat += 1
    for t in range(tag.day, 0, -1):   # 31.03. minus 1 Monat → 28./29.02.
        try:
            return date(jahr, monat, t)
        except ValueError:
            continue
    raise ValueError(tag)


def grenze_berechnen(stichtag: date, monate: int) -> datetime:
    """Beginn des Stichtags (Ortszeit) minus ``monate`` – alles davor ist fällig."""
    return timezone.make_aware(datetime.combine(_monate_zurueck(stichtag, monate), time.min))


def protokolle_bereinigen(stichtag=None, trocken: bool = False) -> dict:
    """Löscht Protokolle älter als die Frist. ``trocken``: nur zählen, nichts löschen."""
    stichtag = stichtag or timezone.localdate()
    monate = frist_monate("loeschfrist_protokolle_monate", 12)
    with transaction.atomic(), connection.cursor() as c:
        c.execute("SELECT protokolle_bereinigen(%s, %s)", [grenze_berechnen(stichtag, monate), trocken])
        ergebnis = c.fetchone()[0]
    if isinstance(ergebnis, str):   # Django liest jsonb aus Roh-SQL als Text
        ergebnis = json.loads(ergebnis)
    return {"stichtag": stichtag.isoformat(), "monate": monate, **ergebnis}
