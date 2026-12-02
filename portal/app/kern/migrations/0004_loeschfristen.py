"""
Erweiterung „Löschfristen“: ``bewerbung_loeschen(uuid)`` entfernt eine Bewerbung samt Unterlagen, E-Mails
und personenbezogenen Spuren in Freigaben, Agenten-Protokoll, Ereignissen und Audit-Log.

SQL-Quelle: ``portal/db/erweiterungen/0004_loeschfristen.sql`` (zur Laufzeit gelesen, wie 0001/0003).
Rückweg: ``0004_loeschfristen_zurueck.sql``.
"""

from pathlib import Path

from django.db import migrations

ORDNER = (Path(__file__).resolve().parent / "../../../db/erweiterungen").resolve()


def _sql(name: str) -> str:
    return (ORDNER / name).read_text(encoding="utf-8")


class Migration(migrations.Migration):
    dependencies = [("kern", "0003_betriebssystem")]

    operations = [
        migrations.RunSQL(
            sql=[_sql("0004_loeschfristen.sql")],
            reverse_sql=[_sql("0004_loeschfristen_zurueck.sql")],
        ),
    ]
