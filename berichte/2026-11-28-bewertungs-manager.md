# Bewertungs-Manager – 28.11.2026 (nachgeholter Wochenlauf)

## Kennzahlen
| Kennzahl | Wert |
|---|---|
| Kunden mit erledigtem Auftrag | 0 |
| Bewertungsbitten gefragt / Entwürfe | 0 |
| Erinnerungen fällig | 0 |
| Eingegangene Bewertungen | 0 |
| Durchschnitt | – |
| Entwürfe zur Freigabe | keine |

## Was geprüft wurde
- `marketing/bewertungen/anfragen.csv`: nur Kopfzeile, keine Anfragen.
- `leads/leads.csv`: 52 Leads, alle im Status `entwurf_fertig`. Das sind Interessenten ohne Auftrag, also kein Kunde.
- `berichte/` (24.–25.11.): kein Bericht nennt einen erteilten oder erledigten Auftrag.
- Portal: Phase 4 (Einsätze „erledigt“) gibt es noch nicht.
- `webseite/build.py`: `"google_bewertung": ""` ist weiterhin leer.

Deshalb gibt es diese Woche keine Entwürfe. Es wurde nichts erfunden, und es werden keine Bewertungen von Bekannten, Familie oder Mitarbeitern angeregt.

## Prüfung der Vorlagen (Google-Richtlinien, UWG)
| Punkt | Ergebnis |
|---|---|
| Kein Gating (jeder Kunde wird gefragt, kein „Waren Sie zufrieden? Dann …“) | erfüllt (`vorlagen.md`, Grundregeln und Vorlagen 1–3) |
| Weiterleitungsseite `bewertung.html` | erfüllt: leitet alle direkt zu Google weiter, ohne Abfrage der Zufriedenheit vorher (`bewertungsseite()` in `build.py`) |
| Keine Gegenleistung | erfüllt, nirgends Rabatt, Geschenk oder Verlosung |
| Höchstens eine Erinnerung | erfüllt (Vorlage 3, Grundregel) |
| Daueraufträge nicht übermäßig fragen | erfüllt (Vorlage 4) |
| Antworten bei 1–3 Sternen sachlich, ohne Kundendaten | erfüllt (Vorlage 5) |
| Druckkarten (`karten.py`) | erfüllt: „Wie zufrieden waren Sie …? Ihre ehrliche Bewertung bei Google …“ geht an alle und führt nicht auf einen anderen Weg. |

Hinweise, kein Verstoß:
1. Vorlage 2 bietet zusätzlich an: „Falls etwas nicht gepasst hat, sagen Sie es mir bitte auch direkt.“ Das ist zulässig, weil der Google-Link vorher für alle dasteht. Der Satz darf aber nie den Link ersetzen und darf nicht als Alternative zur Bewertung formuliert werden. So bleibt er stehen.
2. Solange der Google-Link fehlt, bietet `bewertung.html` als Ersatz WhatsApp oder E-Mail an. Das ist kein Gating, aber diese Rückmeldungen sind keine Google-Bewertungen und dürfen später nicht als solche auf Google oder der Webseite eingestellt werden.
3. Vorlage 1 enthält ein Emoji. Das ist für WhatsApp in Ordnung, rechtlich ohne Belang.

## Schritte für den Inhaber (nach Priorität)
1. **Google-Unternehmensprofil anlegen und bestätigen lassen** (business.google.com, Kategorie z. B. „Hausmeisterdienst“, Adresse Auf der Benkert 68, Gütersloh, Telefon 05241 3389748). Die Bestätigung dauert oft mehrere Tage, deshalb jetzt beginnen. Abstimmung mit `seo-reichweite`.
2. **Bewertungslink schicken:** Im Profil auf „Bewertungen erhalten“ gehen, Link kopieren und an Claude senden. Danach wird `FIRMA["google_bewertung"]` gesetzt, die Seite wird gebaut, und nach „Webseite freigeben“ geht sie live.
3. **Prüfen, ob `https://www.haus-meister-helden.de/bewertung.html` wirklich aufrufbar ist.** Die Domain liegt laut Profil bei IONOS. Die Karten funktionieren nur, wenn die neue Seite unter dieser Domain live ist. [OFFEN: Ist die neue Webseite schon auf der Domain live?]
4. **Karten drucken:** `marketing/bewertungen/druck/karte-a6.pdf` und `visitenkarte.pdf`. Weil der QR-Code auf die Weiterleitungsseite zeigt, kann schon jetzt gedruckt werden. Verteilt werden sollten sie aber erst, wenn Schritt 2 und 3 erledigt sind.
5. **Nach jedem erledigten Auftrag kurz melden** (Kunde, Leistung, Ort, Kanal WhatsApp oder E-Mail). Dann wird am nächsten Tag ein persönlicher Bitte-Entwurf erstellt. Gefragt werden alle Kunden, nicht nur zufriedene.
6. Neue Bewertungen in den Chat kopieren. Dann folgt innerhalb von 48 Stunden ein Antwortentwurf.

## Fragen an den Inhaber
- Gibt es schon ein Google-Unternehmensprofil? Falls ja: Wie lautet der Link „Bewertungen erhalten“?
- Ist die neue Webseite samt `bewertung.html` unter www.haus-meister-helden.de live?
- Gab es seit dem 24.11. schon einen ersten erledigten Auftrag (auch Kleinaufträge oder Privatkunden)?
