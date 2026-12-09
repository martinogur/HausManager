"""
Erweiterung „Löschfristen Leads und Protokolle“: ``leads_loeschfaellig``, ``lead_loeschen`` (Löschen bzw.
Sperrvermerk ohne Personendaten), ``protokolle_bereinigen`` (12 Monate), Spalte ``leads.anonymisiert_am``.

SQL-Quelle: ``portal/db/erweiterungen/0005_loeschfristen_leads_protokolle.sql`` (zur Laufzeit gelesen).
Rückweg: ``0005_loeschfristen_leads_protokolle_zurueck.sql``.
"""

from pathlib import Path

from django.db import migrations

ORDNER = (Path(__file__).resolve().parent / "../../../db/erweiterungen").resolve()


def _sql(name: str) -> str:
    return (ORDNER / name).read_text(encoding="utf-8")


class Migration(migrations.Migration):
    dependencies = [("kern", "0004_loeschfristen")]

    operations = [
        migrations.RunSQL(
            sql=[_sql("0005_loeschfristen_leads_protokolle.sql")],
            reverse_sql=[_sql("0005_loeschfristen_leads_protokolle_zurueck.sql")],
        ),
    ]
