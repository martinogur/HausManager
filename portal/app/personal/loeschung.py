"""Löschfristen für Bewerbungen (DSGVO Art. 17, AGG-Frist: 6 Monate nach Eingang).

* ``loeschfristen_anwenden`` – täglicher Lauf (Automatisierung ``loeschfristen``, 03:30) und Befehl
  ``manage.py loeschfristen [--trocken]``.
* Fällige Bewerbungen in einem **abgeschlossenen oder liegengebliebenen** Status werden vollständig gelöscht
  (Datenbankfunktion ``bewerbung_loeschen``: Bewerbung, Unterlagen, E-Mails, Spuren in Freigaben,
  Agenten-Protokoll, Ereignissen und Audit-Log). Die Dateien im Speicher werden **erst nach dem Commit** entfernt.
* Fällige Bewerbungen in einem **laufenden Verfahren oder mit Zusage** werden nicht gelöscht, sondern einmalig
  als Hinweis in die Freigabe-Warteschlange gelegt (ohne Namen). Bei einer Einstellung gehören die nötigen
  Unterlagen in die Personalakte; danach Status auf „Absage“/„Zurückgezogen“ setzen oder einzeln löschen.
"""

import json
from pathlib import Path

from django.conf import settings
from django.db import connection, transaction
from django.utils import timezone

from .models import Bewerbung

#: Diese Status dürfen nach Fristablauf ohne Rückfrage gelöscht werden.
AUTOMATISCH_LOESCHBAR = ("eingegangen", "gesichtet", "absage", "zurueckgezogen")
HINWEIS_VON = "agent:hr"


def dateien_entfernen(schluessel: list[str]) -> int:
    """Entfernt Dateien aus dem Dateispeicher (MEDIA_ROOT). Pfade außerhalb werden nie angefasst."""
    wurzel = Path(settings.MEDIA_ROOT).resolve()
    entfernt = 0
    for s in schluessel:
        pfad = (wurzel / s).resolve()
        if not pfad.is_relative_to(wurzel) or pfad == wurzel:
            continue
        try:
            pfad.unlink()
            entfernt += 1
        except FileNotFoundError:
            pass
    return entfernt


def bewerbung_loeschen(bewerbung_id) -> dict:
    """Löscht eine Bewerbung vollständig (auch auf Wunsch vor Fristablauf). Dateien nach dem Commit."""
    with transaction.atomic():
        with connection.cursor() as c:
            c.execute("SELECT bewerbung_loeschen(%s)", [str(bewerbung_id)])
            ergebnis = c.fetchone()[0]
        if isinstance(ergebnis, str):   # Django liest jsonb aus Roh-SQL als Text
            ergebnis = json.loads(ergebnis)
        dateien = list(ergebnis.get("dateien") or [])
        ergebnis["dateien_entfernt"] = 0

        def _nach_commit():
            ergebnis["dateien_entfernt"] = dateien_entfernen(dateien)

        transaction.on_commit(_nach_commit)
    return ergebnis


def _hinweis_anlegen(b: Bewerbung) -> None:
    from agenten.models import Freigabe
    from agenten import freigaben

    if Freigabe.objects.filter(art="sonstiges", bezug_tabelle="bewerbungen", bezug_id=b.pk).exists():
        return   # genau ein Hinweis je Bewerbung, auch wenn er schon erledigt ist
    freigaben.anfordern(
        art="sonstiges", titel=f"Löschfrist erreicht: Bewerbung {b.bewerbungsnummer} ({b.get_status_display()}) prüfen",
        begruendung=("Die Aufbewahrungsfrist ist abgelaufen, das Verfahren ist aber nicht abgeschlossen bzw. es gibt "
                     "eine Zusage. Bei Einstellung nötige Unterlagen in die Personalakte übernehmen. Danach Status auf "
                     "„Absage“ oder „Zurückgezogen“ setzen – der nächste Löschlauf entfernt die Bewerbung."),
        angefordert_von=HINWEIS_VON, bezug=("bewerbungen", b.pk),
    )


def loeschfristen_anwenden(stichtag=None, trocken: bool = False) -> dict:
    """Wendet die Löschfristen an. ``trocken``: nur auflisten, nichts löschen, keine Hinweise anlegen."""
    stichtag = stichtag or timezone.localdate()
    faellig = Bewerbung.objects.loeschfaellig(stichtag).order_by("bewerbungsnummer")
    loeschen = list(faellig.filter(status__in=AUTOMATISCH_LOESCHBAR))
    pruefen = list(faellig.exclude(status__in=AUTOMATISCH_LOESCHBAR))
    ergebnis = {"stichtag": stichtag.isoformat(), "trocken": trocken,
                "geloescht": [b.bewerbungsnummer for b in loeschen],
                "zu_pruefen": [b.bewerbungsnummer for b in pruefen], "dateien_entfernt": 0}
    if trocken:
        return ergebnis

    einzel = []
    with transaction.atomic():
        for b in loeschen:
            einzel.append(bewerbung_loeschen(b.pk))
        ergebnis["dateien"] = sum(len(e["dateien"]) for e in einzel)
        for b in pruefen:
            _hinweis_anlegen(b)

        def _zaehlen():
            ergebnis["dateien_entfernt"] = sum(e["dateien_entfernt"] for e in einzel)

        transaction.on_commit(_zaehlen)
    return ergebnis
