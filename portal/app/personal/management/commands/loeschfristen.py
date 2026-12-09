"""Löschfristen anwenden (läuft sonst täglich als Automatisierungen ``loeschfristen`` 03:30,
``loeschfristen_leads`` 03:40 und ``loeschfristen_protokolle`` 03:50):

    manage.py loeschfristen --trocken   # nur anzeigen, was gelöscht würde
    manage.py loeschfristen             # Bewerbungen, Leads und Protokolle nach Ablauf der Fristen löschen
"""

from django.core.management.base import BaseCommand

from agenten import loeschung as protokolle
from personal import loeschung
from vertrieb import loeschung as leads


def _liste(werte) -> str:
    return ", ".join(werte) or "–"


class Command(BaseCommand):
    help = "Löscht Bewerbungen, Leads und Protokolle nach Ablauf der Aufbewahrungsfristen (mit --trocken nur Vorschau)."

    def add_arguments(self, parser):
        parser.add_argument("--trocken", action="store_true", help="Probelauf: nichts löschen")

    def handle(self, *args, **o):
        trocken = o["trocken"]
        e = loeschung.loeschfristen_anwenden(trocken=trocken)
        self.stdout.write("Probelauf – es wird nichts gelöscht." if trocken else "Löschlauf abgeschlossen.")
        self.stdout.write(f"Stichtag: {e['stichtag']}")
        self.stdout.write("Bewerbungen (6 Monate):")
        self.stdout.write(f"  {'Würde löschen' if trocken else 'Gelöscht'}: {_liste(e['geloescht'])}")
        self.stdout.write(f"  Zur Prüfung (laufendes Verfahren/Zusage): {_liste(e['zu_pruefen'])}")
        if not trocken:
            self.stdout.write(f"  Dateien entfernt: {e['dateien_entfernt']}")

        l = leads.lead_loeschfristen_anwenden(trocken=trocken)
        self.stdout.write(f"Leads ({l['monate']} Monate ohne Aktivität):")
        self.stdout.write(f"  {'Würde löschen' if trocken else 'Gelöscht'}: {_liste(l['geloescht'])}")
        self.stdout.write(f"  {'Würde Sperrvermerk' if trocken else 'Sperrvermerk'} (ohne Personendaten): "
                          f"{_liste(l['sperrvermerk'])}")

        p = protokolle.protokolle_bereinigen(trocken=trocken)
        self.stdout.write(f"Protokolle (älter als {p['monate']} Monate){' – würde löschen' if trocken else ' – gelöscht'}:")
        self.stdout.write(f"  Agentenaufträge: {p['agentenauftraege']} (Protokolleinträge: {p['agenten_protokoll']})")
        self.stdout.write(f"  KI-Aufrufe: {p['ki_aufrufe']} · Automatisierungsläufe: {p['automatisierungs_laeufe']}"
                          f" · Ereignisse: {p['ereignisse']}")
