"""Löschfristen anwenden (läuft sonst täglich um 03:30 als Automatisierung ``loeschfristen``):

    manage.py loeschfristen --trocken   # nur anzeigen, was gelöscht würde
    manage.py loeschfristen             # fällige Bewerbungen vollständig löschen
"""

from django.core.management.base import BaseCommand

from personal import loeschung


class Command(BaseCommand):
    help = "Löscht Bewerbungen nach Ablauf der Aufbewahrungsfrist (mit --trocken nur Vorschau)."

    def add_arguments(self, parser):
        parser.add_argument("--trocken", action="store_true", help="Probelauf: nichts löschen")

    def handle(self, *args, **o):
        e = loeschung.loeschfristen_anwenden(trocken=o["trocken"])
        kopf = "Probelauf – es wird nichts gelöscht." if e["trocken"] else "Löschlauf abgeschlossen."
        self.stdout.write(kopf)
        self.stdout.write(f"Stichtag: {e['stichtag']}")
        self.stdout.write(f"{'Würde löschen' if e['trocken'] else 'Gelöscht'}: {', '.join(e['geloescht']) or '–'}")
        self.stdout.write(f"Zur Prüfung (laufendes Verfahren/Zusage): {', '.join(e['zu_pruefen']) or '–'}")
        if not e["trocken"]:
            self.stdout.write(f"Dateien entfernt: {e['dateien_entfernt']}")
