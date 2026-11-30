# Bericht whatsapp-business – 30.11.2026 (KW 49)

## Was wurde gemacht
`marketing/whatsapp/automatische-nachrichten.md` auf Version 2 (Winter 2026/27) gebracht:
- **Winterdienst-Modell aktualisiert:** Bereitstellung 125 € je Objekt/Saison + 25 € je Streueinsatz netto (Standard), Saisonpauschale 220 € + 9,50 €/m als Option. Der alte Text „ab 220 € je Saison“ in `/preis` und `/winter` ist ersetzt.
- **Brutto für Privatkunden (PAngV):** Alle Preise jetzt inkl. 19 % MwSt., Netto in Klammern für Firmen. 148,75 € Bereitstellung, 29,75 € je Streueinsatz, 63,07 € Räumen + Streuen, Pauschale 261,80 € + 11,31 €/m, 63,67 €/h, Anfahrt ab 17,26 €, Kontrolle 32,13 €, Treppenhaus-Beispiel 185,64 €/Monat.
- **Kontrolle einheitlich:** „Sichtkontrolle bei jedem Einsatz inklusive“, Objektkontrolle mit Fotoprotokoll als eigener Termin (27 € netto). Die Aussage „regelmäßige Kontrollgänge … alles mit Fotodokumentation“ ist entfernt.
- **Keine Kapazitätsversprechen:** „Kapazitäten werden knapp“ (Tag 7) und „gleich am nächsten Arbeitstag“ sind entfernt, überall steht jetzt „Rückmeldung innerhalb von 24 Stunden“.
- **Saison:** Abwesenheitsnachricht mit Winterbezug, Feiertags-Entwürfe für 24.–26.12. und 31.12./1.1., Gartenpflege-Text mit Ausblick auf die Saison ab März, Nachfassen an Tag 7 mit Bezug auf den Winterdienst-Start.
- **Neu:** Schnellantwort `/job` für Bewerber (Minijob/Teilzeit, ohne Lohnangaben, keine Unterlagen per WhatsApp), Katalog mit 6 Leistungen, Abschnitt „Regeln“, optionale Labels ❄️ Winterdienst-Saison und 👷 Bewerbung.
- Höchstens 2 Emojis je Text, jeder Text endet mit einer Frage. In der Begrüßung standen 1️⃣2️⃣3️⃣ plus 👋, das waren zu viele Emojis. Jetzt ist es eine normale nummerierte Liste.
- Am Hinweis zur API: Anbieterbeispiele und Kostenaufbau ergänzt (ohne konkrete Beträge, die vor einer Entscheidung geprüft werden müssen).

## Einrichtung in der App (nach Freigabe)
1. WhatsApp Business → Einstellungen → Unternehmenstools → **Profil**: Beschreibung, Kategorie, Zeiten Mo–Sa 7–20 Uhr, Adresse, Webseite, E-Mail aus Abschnitt 6 eintragen.
2. Unternehmenstools → **Begrüßungsnachricht** → einschalten → Text aus Abschnitt 1 → Empfänger „Alle neuen Kontakte“.
3. Unternehmenstools → **Abwesenheitsnachricht** → einschalten → Text aus Abschnitt 2 → Planen „Außerhalb der Geschäftszeiten“.
4. Für die Feiertage: Abwesenheitsnachricht → Planen „Benutzerdefinierter Zeitplan“ → Start/Ende eintragen → Text aus 2a. Danach wieder auf „Außerhalb der Geschäftszeiten“ stellen.
5. Unternehmenstools → **Schnellantworten** → „+“ → Kürzel (z. B. `winter`) und Text aus Abschnitt 3 eintragen, alle 13 Kürzel einzeln anlegen.
6. Unternehmenstools → **Katalog** → „Artikel hinzufügen“ → Foto, Titel, Beschreibung und Preis aus Abschnitt 4.
7. Chat-Liste → Chat lange drücken → **Label** → Labels aus Abschnitt 5 anlegen.

## Braucht Freigabe
- Alle Texte in `marketing/whatsapp/automatische-nachrichten.md` (noch nichts in der App eingetragen).
- Feiertags-Abwesenheitsnachrichten (nur Entwurf).

## Fragen an den Inhaber
1. **Betriebsferien?** Ist das Büro am 24.–26.12. und am 31.12./1.1. geschlossen, und ab wann sind Sie wieder erreichbar?
2. **Winterdienst an Feiertagen und Sonntagen:** Läuft er für Vertragskunden wie gewohnt? Die Räum- und Streupflicht gilt auch an Feiertagen, deshalb sollte die Abwesenheitsnachricht hier eindeutig sein.
3. **Notdienst:** Gibt es eine Notdienst- bzw. Glätte-Rufnummer? Ohne Nummer wird die Zeile gestrichen.
4. **Anfahrt:** Fällt die Anfahrt (14,50 / 36,50 € netto) auch bei Winterdienst-Einsätzen und regelmäßiger Treppenhausreinigung an? Davon hängt ab, ob die Bruttopreise in `/preis` und im Katalog vollständig sind (PAngV-Gesamtpreis).
5. **Kleinunternehmer § 19 UStG?** Alle Bruttopreise gehen von 19 % MwSt. aus.
6. **Stellen:** Welche Stellen sind für `/job` aktuell offen? Ist die Karriereseite schon live?
7. **Bewertungslink:** Ist `bewertung.html` schon live, oder soll der direkte Google-Bewertungslink rein (Google-Profil ist noch [OFFEN])?
8. **Einsatzgebiet:** Umkreis in km bestätigen.
9. **Unstimmigkeit im Firmenprofil:** In `firma/profil.md`, Zeile „Gebäudekontrolle mit Protokoll – kostenlos inklusive bei jeder Leistung“, steht etwas anderes als in der Preisliste („Sichtkontrolle bei jedem Einsatz inklusive, Objektkontrolle mit Fotoprotokoll 27 €“). Ich habe die Zeile nicht geändert, bitte bestätigen und vom `preis-waechter` bzw. im Profil angleichen lassen.

Hinweis: Die Preisliste wurde nicht geändert, deshalb lief `werkzeuge/preise.py` nicht (in dieser Umgebung gibt es auch keine Shell). Nichts committet.
