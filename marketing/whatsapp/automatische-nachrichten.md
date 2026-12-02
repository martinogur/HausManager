# WhatsApp Business – automatische Nachrichten (Version 2, Winter 2026/27)

> Stand 02.12.2026 (KW 49, Gebäudekontrolle, Winterdienst bis 7 Uhr und Kennenlern-Angebot nach Entscheidung des Inhabers) · **Entwurf – erst nach Freigabe des Inhabers in der App eintragen.**
> Preise aus `portal/app/vertrieb/preisliste.json` (Stand 2026-11-25), für Privatkunden **brutto inkl. 19 % MwSt.**,
> für Firmen/Verwaltungen zusätzlich netto. Bei Preisänderung diese Datei mit anpassen (Agent `preis-waechter`).
> Annahme: Regelbesteuerung mit 19 % MwSt. – [OFFEN: Kleinunternehmerregelung § 19 UStG? Dann entfällt die MwSt. und alle Bruttopreise hier ändern sich.]

Einrichten in der App: **Einstellungen → Unternehmenstools**.
Platzhalter in `[eckigen Klammern]` ersetzen, `[OFFEN: …]` vorher mit dem Inhaber klären.

## 1. Begrüßungsnachricht
*Unternehmenstools → Begrüßungsnachricht → An alle neuen Kontakte*

> Hallo und willkommen bei **Hausmeister Helden** aus Gütersloh! 👋
> Damit wir Ihnen schnell helfen können, schicken Sie uns gern:
> 1. Was soll gemacht werden? (z. B. Winterdienst, Treppenhaus, Garten, Reparatur)
> 2. Adresse bzw. Ort des Objekts
> 3. Ein paar Fotos, falls möglich
> Rückmeldung innerhalb von 24 Stunden. Um welche Adresse geht es?

## 2. Abwesenheitsnachricht
*Unternehmenstools → Abwesenheitsnachricht → Planen: Außerhalb der Geschäftszeiten*

> Danke für Ihre Nachricht an **Hausmeister Helden**! ❄️
> Wir sind Mo–Sa von 7:00–20:00 Uhr für Sie da. Rückmeldung innerhalb von 24 Stunden.
> Schreiben Sie uns gern schon jetzt, worum es geht, mit Adresse und Fotos.
> [OFFEN: Notdienst? Falls ja: „Bei Glätte oder einem Notfall an einem von uns betreuten Objekt: [Notdienst-Nummer]“ – sonst Zeile streichen.]

### 2a. Feiertage – nur Entwurf, [OFFEN: Betriebsferien?]
*Abwesenheitsnachricht → Planen: Benutzerdefinierter Zeitplan (Start/Ende eintragen) – danach wieder auf „Außerhalb der Geschäftszeiten“ stellen.*
Erst eintragen, wenn der Inhaber festgelegt hat, ob und wann geschlossen ist und wie der Winterdienst an diesen Tagen läuft.

**Weihnachten (Do 24.12. – Sa 26.12.2026):**
> Frohe Weihnachten von **Hausmeister Helden**! 🎄
> Vom 24. bis 26.12. ist unser Büro [OFFEN: geschlossen / eingeschränkt erreichbar]. Ab [OFFEN: Datum] sind wir wieder für Sie da, Rückmeldung innerhalb von 24 Stunden.
> [OFFEN: Winterdienst für Vertragskunden läuft an den Feiertagen wie gewohnt? Nur schreiben, wenn es stimmt.]
> Worum geht es und an welcher Adresse? Schreiben Sie es gern schon hier rein.

**Jahreswechsel (Do 31.12.2026 – Fr 1.1.2027):**
> Einen guten Rutsch wünscht **Hausmeister Helden**! 🎆
> Am 31.12. und 1.1. ist unser Büro [OFFEN: geschlossen / eingeschränkt erreichbar]. Ab [OFFEN: Datum] sind wir wieder für Sie da, Rückmeldung innerhalb von 24 Stunden.
> [OFFEN: Winterdienst für Vertragskunden wie gewohnt? Nur schreiben, wenn es stimmt.]
> Schreiben Sie uns gern schon jetzt Adresse und Anliegen.

## 3. Schnellantworten
*Unternehmenstools → Schnellantworten → +* (Kürzel ohne `/` eingeben, im Chat dann `/` tippen)

| Kürzel | Text |
|---|---|
| `/angebot` | Gern erstellen wir Ihnen ein kostenloses, unverbindliches Angebot. Bitte senden Sie mir: Adresse, gewünschte Leistung, ungefähre Größe (Treppenhäuser und Etagen, Meter Gehweg, m² Grünfläche) und Wunschtermin für den Start. Rückmeldung innerhalb von 24 Stunden. Wie lautet die Adresse des Objekts? |
| `/preis` | Wir rechnen nach Aufwand, nicht pro Wohnung. Beispiele inkl. 19 % MwSt.: Winterdienst 148,75 € Bereitstellung je Saison + 29,75 € je Streueinsatz, Treppenhaus mit 3 Etagen wöchentlich ca. 185,64 € im Monat, Kleinreparaturen 63,67 € je Stunde. (Für Firmen netto: 125 € + 25 €, ca. 156 €/Monat, 53,50 €/h.) Für einen festen Preis: Welche Leistung brauchen Sie und an welcher Adresse? |
| `/winter` | Winterdienst ❄️ (Saison Nov–März): Wir räumen und streuen werktags bis 7 Uhr, inkl. Streugut und Einsatzprotokoll, Gebäudekontrolle mit Fotoprotokoll inklusive. Preise inkl. 19 % MwSt.: Bereitstellung 148,75 € je Objekt und Saison, dazu je Einsatz bis 25 m Gehweg: Streuen 29,75 €, Räumen + Streuen (bis 15 cm Schnee) 63,07 €. Die Einsätze zahlen Sie also nur, wenn wir wirklich raus müssen. Alternativ Saisonpauschale mit allen Einsätzen: 261,80 € + 11,31 € je Meter. (Firmen netto: 125 € + 25 € bzw. 53 € je Einsatz; Pauschale 220 € + 9,50 €/m.) Für welche Adresse und wie viele Meter Gehweg darf ich Ihnen ein Angebot machen? |
| `/garten` | Gartenpflege 🌿: Rasen, Hecken, Beete, Laub und Grünschnitt – einmalig oder regelmäßig. Im Winter planen wir gern schon den Rückschnitt und die Saison ab März. Den Preis berechnen wir nach Fläche. Schicken Sie mir ein paar Fotos und die Adresse? |
| `/objekt` | Objektbetreuung 🏢: Inhaber Martin Ogur als fester Ansprechpartner, Treppenhaus, Winterdienst, Außenanlagen, Mülltonnen und Kleinreparaturen aus einer Hand. Gebäudekontrolle mit Fotoprotokoll bei jedem Auftrag inklusive. Zum Kennenlernen reinigen wir ein Treppenhaus kostenlos zur Probe (Anfrage bis 31.01.2027, für Hausverwaltungen, WEGs und private Vermieter, die selbst verwalten). Wie viele Objekte betreuen Sie? Gern komme ich zu einer kostenlosen Besichtigung – welcher Termin passt Ihnen? |
| `/kontrolle` | Gebäudekontrolle mit Fotoprotokoll 📋: Bei jedem Auftrag inklusive, z. B. Treppenhaus, Winterdienst, Garten, Mülltonnen oder Reparaturen. Fällt uns etwas auf, melden wir es mit Foto. Nur Kontrolle ohne weiteren Auftrag: 32,13 € pauschal inkl. 19 % MwSt. (Firmen netto 27 €). Um welches Objekt geht es? |
| `/probe` | Kennenlern-Angebot 🧽: Wir reinigen ein Treppenhaus kostenlos zur Probe – für Hausverwaltungen, WEGs (auch selbstverwaltete) und private Vermieter, die ihre Häuser selbst verwalten. Anfrage bis 31.01.2027. Um welche Adresse geht es und wie viele Etagen hat das Treppenhaus? |
| `/termin` | Danke, dann halte ich fest: **[Datum] um [Uhrzeit]** in **[Adresse]**. Bei Änderungen einfach hier schreiben. Passt das so für Sie? 👍 |
| `/erinnerung` | Kurze Erinnerung: Morgen, [Datum], kommen wir um ca. [Uhrzeit] zu Ihnen in [Adresse]. Passt das weiterhin? |
| `/fertig` | Erledigt ✅ Anbei die Fotos der durchgeführten Arbeiten. Passt alles für Sie, oder sollen wir noch etwas nacharbeiten? |
| `/bewertung` | Vielen Dank für Ihren Auftrag! Wenn Sie zufrieden waren, freuen wir uns über Ihre ehrliche Bewertung bei Google: [OFFEN: Link https://www.haus-meister-helden.de/bewertung.html erst nach Freigabe der Webseite bzw. direkter Google-Bewertungslink]. Dürfen wir Ihnen den Link auch später noch einmal schicken? |
| `/rechnung` | Die Rechnung für [Leistung] haben wir Ihnen per [E-Mail/Post] gesendet. Haben Sie dazu noch Fragen? |
| `/gebiet` | Wir sind in Gütersloh und Umgebung im Einsatz, z. B. in Rheda-Wiedenbrück, Verl, Harsewinkel und Herzebrock-Clarholz. [OFFEN: Umkreis in km bestätigen] In welchem Ort liegt Ihr Objekt? |
| `/job` | Danke für Ihr Interesse an einer Mitarbeit bei Hausmeister Helden! Wir suchen [OFFEN: aktuelle Stellen bestätigen] Unterstützung im Minijob oder in Teilzeit in Gütersloh und Umgebung. Schreiben Sie mir kurz: Wohnort, ab wann Sie anfangen können und wie viele Stunden pro Woche Sie sich vorstellen. Bitte schicken Sie hier keine Zeugnisse oder Ausweisdaten. Wann passt Ihnen ein kurzes Telefonat? |
| `/danke` | Vielen Dank für Ihre Nachricht! Ich kümmere mich darum, Rückmeldung innerhalb von 24 Stunden. Gibt es noch Fotos oder Details, die ich vorab wissen sollte? |

## 4. Katalog
*Unternehmenstools → Katalog → Artikel hinzufügen* (Bild: echtes Foto aus einem Einsatz, kein Stockfoto mit fremden Objekten)

| Titel | Beschreibung | Preis |
|---|---|---|
| Winterdienst (Nov–März) | Räumen und Streuen von Gehwegen und Zuwegen inkl. Streugut und Einsatzprotokoll, werktags bis 7 Uhr. Gebäudekontrolle mit Fotoprotokoll inklusive. Bereitstellung je Saison + Abrechnung je Einsatz, Saisonpauschale als Option. | ab 148,75 € je Saison inkl. MwSt. + 29,75 € je Streueinsatz (bis 25 m) |
| Treppenhausreinigung | Treppenhäuser, Flure und Gemeinschaftsbereiche, wöchentlich oder 14-täglich. Gebäudekontrolle mit Fotoprotokoll inklusive. Kennenlern-Angebot für Hausverwaltungen, WEGs und private Vermieter, die selbst verwalten: kostenlose Probereinigung eines Treppenhauses (Anfrage bis 31.01.2027). | Preis auf Anfrage – kostenlose Besichtigung |
| Gartenpflege | Rasen mähen, Hecken schneiden, Beete, Laub und Grünschnitt – einmalig oder regelmäßig. | Preis auf Anfrage (nach Fläche) |
| Kleinreparaturen | Türen, Beleuchtung und kleine Defekte im und am Haus. | 63,67 € je Stunde inkl. MwSt. |
| Mülltonnen-Service | Tonnen bereitstellen und zurückstellen, Müllplätze sauber halten. | Preis auf Anfrage |
| Gebäudekontrolle mit Fotoprotokoll | Bei jedem Auftrag inklusive (z. B. Treppenhaus, Winterdienst, Garten, Mülltonnen, Reparaturen). Nur Kontrolle ohne weiteren Auftrag, z. B. bei Leerstand: Pauschalpreis. | 32,13 € inkl. MwSt. (netto 27 €), nur Kontrolle ohne weiteren Auftrag |

Hinweis: Im Katalog kann man nur einen Preis-Wert eintragen. Bei Winterdienst, Kleinreparaturen und Gebäudekontrolle das Preisfeld leer lassen und den Preis wie oben in die Beschreibung schreiben.

## 5. Labels
🟡 Neue Anfrage · 🔵 Angebot gesendet · 🟣 Termin · 🟢 Kunde · 🏢 Verwaltung · 🔁 Nachfassen · ⭐ Bewertung offen
*Optional für den Winter:* ❄️ Winterdienst-Saison (Objekte mit Winterdienst-Vertrag) · 👷 Bewerbung

## 6. Unternehmensprofil
*Unternehmenstools → Profil*
- **Kategorie:** Haushaltsdienste (zweite Kategorie, falls angeboten: Dienstleistung / Hausmeisterdienst)
- **Beschreibung:** Hausmeister Helden – Ihr Hausmeisterservice in Gütersloh & Umgebung. Winterdienst (Nov–März), Treppenhausreinigung, Gartenpflege, Mülltonnen-Service und Kleinreparaturen für Hausverwaltungen, Eigentümer, Gewerbe und Privatkunden. Inhaber Martin Ogur als fester Ansprechpartner, Rückmeldung innerhalb von 24 Stunden, kostenlose Erstbesichtigung.
- **Geschäftszeiten:** Mo–Sa 7:00–20:00 Uhr, So geschlossen
- **Adresse:** Auf der Benkert 68, 33330 Gütersloh
- **Webseite:** https://www.haus-meister-helden.de
- **E-Mail:** info@haus-meister-helden.de

## 7. Nachfass-Ablauf (Anfrage oder Angebot ohne Antwort)
Label 🔁 Nachfassen setzen. Höchstens zwei Nachrichten, danach nicht weiter schreiben.
- **Tag 2:** „Hallo [Name], konnten Sie sich unser Angebot für [Adresse] schon ansehen? Gern beantworte ich Fragen oder passe den Umfang an. Was ist für Sie noch offen?“
- **Tag 7:** „Hallo [Name], kurze Nachfrage zu unserem Angebot für [Adresse]. Wenn der Winterdienst noch diese Saison starten soll, besprechen wir gern den Starttermin. Passt Ihnen ein kurzes Telefonat diese Woche?“
- Bei „kein Interesse“: freundlich bedanken, Label entfernen, nicht weiter nachfassen.

## 8. Regeln
- Kurz, freundlich, höchstens 1–2 Emojis, jede Nachricht endet mit einer klaren Frage (Adresse, Fotos, Wunschtermin).
- Keine Kapazitäts- oder Knappheitsversprechen („nur noch 2 Plätze frei“), keine Zusagen zu Einsatzzeiten, die nicht vertraglich geregelt sind.
- Werbe-Broadcasts (z. B. Winterdienst-Aktion) nur an Kontakte, die ausdrücklich zugestimmt haben; Zustimmung mit Datum notieren.
- Privatkunden: Preise immer brutto inkl. MwSt. nennen (PAngV); Firmen zusätzlich netto.

> Hinweis: Die WhatsApp-Business-**App** automatisiert nur Begrüßung, Abwesenheit und Schnellantworten. Ein Chatbot, der rund um die Uhr Fragen beantwortet oder Winterdienst-Einsätze meldet, braucht die WhatsApp Business **Platform (API)** über einen Anbieter (z. B. 360dialog, Twilio, MessageBird/Bird). Kosten: Anbietergebühr pro Monat plus Gebühren von Meta je Nachricht bzw. Gespräch; aktuelle Preise vor einer Entscheidung beim Anbieter prüfen. Die bestehende Festnetznummer kann dann nicht gleichzeitig in der App genutzt werden.
