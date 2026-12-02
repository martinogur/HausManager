# Meta-Werbung „Reichweite Dezember 2026“ – Instagram + Facebook (3 Motive)

> Entwurf vom 02.12.2026 (`instagram-manager`). **Nichts ist geschaltet.** Der Inhaber legt die Anzeigen selbst an und zahlt selbst.
> Ersetzt den alten Entwurf `marketing/instagram/werbung/kampagne.md` + `anzeigen.json` vom 24.11. (**veraltet**).
> Kontrolle einheitlich nach Entscheidung des Inhabers vom 02.12.2026: „Gebäudekontrolle mit Fotoprotokoll inklusive bei jedem Auftrag“
> (nur Kontrolle ohne weiteren Auftrag: Preis auf Anfrage – Kontrollpreis öffentlich nicht nennen, Inhaber 02.12.2026). Winterdienst „werktags bis 7 Uhr“ ist vom Inhaber bestätigt.
> Motiv 2 (Kennenlern-Angebot) gilt laut Inhaber für Hausverwaltungen, WEGs (auch selbstverwaltete) und private Vermieter, die ihre Häuser selbst verwalten.
> Preise aus `portal/app/vertrieb/preisliste.json` (Stand 01.12.2026), netto zzgl. 19 % MwSt. + brutto. Ansprache „du“ (wie auf Instagram).
> Keine erfundenen Ergebnisse, keine Kundenstimmen, keine Kapazitätsversprechen. Meta kennzeichnet Anzeigen automatisch als „Gesponsert“.

## Dateien
- Quelle: `marketing/instagram/werbung/2026-12-reichweite/anzeigen.json` → `python3 marketing/instagram/grafik.py marketing/instagram/werbung/2026-12-reichweite/anzeigen.json`
- Übersicht: `marketing/instagram/werbung/2026-12-reichweite/uebersicht.jpg`
- Je Motiv in `grafiken/anzeigen/`:

| Motiv | Feed 4:5 (1080×1350) | Story/Reel-Bild 9:16 (1080×1920) | Text-Reel 9:16, 12 s, ohne Ton |
|---|---|---|---|
| 1 Winterdienst | `1-winterdienst-feed/folie-01.png` | `1-winterdienst-story/folie-01.png` | `1-winterdienst-reel/reel.mp4` |
| 2 Probereinigung | `2-probereinigung-feed/folie-01.png` | `2-probereinigung-story/folie-01.png` | `2-probereinigung-reel/reel.mp4` |
| 3 Treppenhaus-Preis | `3-treppenhaus-preis-feed/folie-01.png` | `3-treppenhaus-preis-story/folie-01.png` | `3-treppenhaus-preis-reel/reel.mp4` |

Die Videos haben **keine Tonspur**. Musik nur aus der **Meta-Soundbibliothek** im Werbeanzeigenmanager ergänzen (die ist für Werbung freigegeben) –
keine Instagram-Trend-Sounds, die sind für Werbung meist nicht lizenziert.

---

## Motiv 1 – Winterdienst für Vermieter und Hausverwaltungen
- **Zweck:** Reichweite in der Saison; Thema ist jetzt für alle Eigentümer aktuell.
- **Primärtext (Vorschau ≤ 125 Zeichen, erste Zeile):**
  `Schnee bis 7 Uhr weg? Wir räumen und streuen werktags bis 7 Uhr in Gütersloh & Umgebung – mit Einsatzprotokoll.` (113 Zeichen)
- **Primärtext (weiter, nach „Mehr“):**
  ```
  In Gütersloh muss nachts gefallener Schnee werktags bis 7 Uhr geräumt sein (Straßenreinigungssatzung § 4). Wir räumen und streuen Gehwege, Zugänge und Wege zu den Mülltonnen werktags bis 7 Uhr – für Vermieter, Hausverwaltungen und Gewerbe.
  Preise: Bereitstellung 125 € je Objekt und Saison, Streuen 25 €, Räumen + Streuen 53 € je Einsatz (bis 25 m), netto zzgl. 19 % MwSt. – brutto 148,75 € / 29,75 € / 63,07 €. Gebäudekontrolle mit Fotoprotokoll bei jedem Auftrag inklusive.
  ```
- **Überschrift:** `Winterdienst Gütersloh – mit Protokoll`
- **Beschreibung (optional):** `Besichtigung kostenlos · Antwort in 24 h`
- **CTA-Button:** „Nachricht senden“ (Instagram Direct/Messenger; WhatsApp, sobald verknüpft) – bei Ziel Reichweite alternativ „Mehr dazu“ → https://www.haus-meister-helden.de
- **Kampagnenziel:** **Bekanntheit → Reichweite** (siehe Abschnitt „Ziel-Empfehlung“).

## Motiv 2 – Kennenlern-Angebot Probereinigung (Hausverwaltungen, WEGs & private Vermieter)
- **Zweck:** Anfragen von Verwaltungen; verstärkt die Briefaktion vom 25.11.
- **Primärtext (Vorschau):**
  `Für Verwaltungen, WEGs & private Vermieter: Wir reinigen ein Treppenhaus kostenlos zur Probe. Anfrage bis 31.01.2027.` (118 Zeichen)
- **Primärtext (weiter):**
  ```
  So lernst du uns ohne Risiko kennen: Nachricht mit Objekt und Ort, Termin nach Absprache, kostenlose Probereinigung – danach entscheidest du.
  Gilt für Hausverwaltungen, WEGs (auch selbstverwaltete) und private Vermieter, die ihre Häuser selbst verwalten.
  Bedingungen: 1 Treppenhaus je Auftraggeber, Anfrage bis 31.01.2027, Gütersloh und ca. 25 km Umkreis. Danach Abrechnung nach Aufwand: 12 € je Treppenhaus + 8 € je Etage und Reinigung, netto zzgl. 19 % MwSt.
  ```
- **Überschrift:** `Probereinigung kostenlos`
- **Beschreibung:** `Für Verwaltungen, WEGs & Vermieter · bis 31.01.2027`
- **CTA-Button:** „Nachricht senden“
- **Kampagnenziel:** **Interaktion → Nachrichten** (Instagram Direct + Messenger; WhatsApp, sobald verknüpft).

## Motiv 3 – Treppenhaus/Hausmeister für private Vermieter (mit Bruttopreis)
- **Zweck:** Anfragen kleiner Vermieter (2–6 Parteien) mit klarem Preis.
- **Primärtext (Vorschau):**
  `Treppenhaus sauber, Preis klar: 3 Etagen, wöchentlich = 42,84 € je Reinigung inkl. MwSt. Gütersloh & Umgebung.` (110 Zeichen)
- **Primärtext (weiter):**
  ```
  So rechnen wir: 12 € je Treppenhaus + 8 € je Etage und Reinigung, nach Aufwand statt pro Wohnung. Beispiel 1 Treppenhaus, 3 Etagen, wöchentlich: ≈ 185,64 € im Monat inkl. 19 % MwSt. (netto 36 € je Reinigung, ≈ 156 € im Monat).
  Auch Winterdienst, Garten, Mülltonnen und Kleinreparaturen. Gebäudekontrolle mit Fotoprotokoll bei jedem Auftrag inklusive, Besichtigung kostenlos.
  ```
- **Überschrift:** `Treppenhausreinigung mit klarem Preis`
- **Beschreibung:** `Besichtigung kostenlos · Antwort in 24 h`
- **CTA-Button:** „Nachricht senden“ (alternativ „Mehr dazu“ → Webseite mit Preisrechner)
- **Kampagnenziel:** **Interaktion → Nachrichten**.

**Optionale Sie-Fassung** (falls der Inhaber Facebook-Platzierungen in „Sie“ möchte; Grafiken bleiben gleich, da sie fast ohne Anrede auskommen –
nur Motiv 2 „aus deinem Bestand“): Motiv 2 Vorschau `Für Verwaltungen, WEGs & private Vermieter: Wir reinigen ein Treppenhaus kostenlos zur Probe. Anfrage bis 31.01.2027.`

### Meta-Werberichtlinien – geprüft
- Keine Ansprache persönlicher Eigenschaften („Bist du Vermieter?“ o. Ä.) – stattdessen „Für Vermieter und Hausverwaltungen“.
- Keine Vorher/Nachher-Bilder, keine Personenfotos, keine Versprechen („garantiert“, „sofort“), keine Kapazitätsaussagen.
- Preise vollständig (netto + MwSt.-Hinweis + brutto), Angebot mit Frist und Bedingungen.
- Text auf dem Bild: Meta begrenzt das nicht mehr hart, aber viel Text kann die Auslieferung verteuern. Die Feed-Bilder sind bewusst knapp; im Test vergleichen.

---

## Zielgruppe (für alle 3 Motive)
- **Standort:** Gütersloh, **Radius 25 km** („Personen, die an diesem Ort wohnen oder sich kürzlich dort aufgehalten haben“). Deckt Rheda-Wiedenbrück, Verl,
  Harsewinkel, Herzebrock-Clarholz, Steinhagen, Halle, Schloß Holte-Stukenbrock, Bielefeld-Süd ab.
- **Alter:** 28–65 (bei Motiv 2 ggf. 28–65+).
- **Sprache:** Deutsch.
- **Detailliertes Targeting (Interessen, nur was Meta anbietet):** Immobilien, Vermietung/Vermieter, Hausverwaltung, Wohneigentum, Immobilieninvestition, Facility Management.
  Bei Motiv 1 (Reichweite) **breiter** lassen (nur Ort + Alter), sonst wird die Zielgruppe im 25-km-Kreis sehr klein.
- **B2B-Hinweis:** Meta kann nicht gezielt „Hausverwaltungen als Firma“ auswählen. Die Anzeige erreicht Personen; Verwaltungs-Mitarbeiter
  sind darunter, aber nicht gezielt. Für B2B bleiben Brief und Nachfass-Anruf der Hauptweg – die Anzeige sorgt dafür, dass der Name bekannt ist,
  wenn der Brief/Anruf kommt. Optional: Interesse „Facility Management“/„Hausverwaltung“ und Berufs-/Branchenangaben, sofern Meta sie in der EU anbietet.
- **Sonderkategorie:** Zunächst **keine** auswählen (wir bewerben keine Wohnungen, Kredite oder Versicherungen). Falls Meta die Anzeige als
  Kategorie „Wohnen“ einstuft, die Kategorie setzen; dann sind Alter/Interessen eingeschränkt – der 25-km-Radius bleibt möglich.

## Ziel-Empfehlung: Reichweite oder Interaktionen/Nachrichten?
| | **Bekanntheit → Reichweite** | **Interaktion → Nachrichten** |
|---|---|---|
| Was Meta optimiert | möglichst viele **verschiedene Personen** im Gebiet sehen die Anzeige | Anzeige wird Personen gezeigt, die **wahrscheinlich eine Nachricht schreiben** |
| Passt zu | Motiv 1 Winterdienst (Saison, Name bekannt machen) | Motiv 2 Probereinigung, Motiv 3 Preisbeispiel |
| Stärke | viele Kontakte fürs Geld, Frequenz begrenzbar (z. B. 1 Impression je 7 Tage) | misst direkt, was zählt: begonnene Unterhaltungen |
| Schwäche | bringt kaum direkte Anfragen | bei kleinem Budget wenige Ergebnisse, Meta „lernt“ langsam |

**Empfehlung:** Der Inhaber will Reichweite **und** Anfragen. Deshalb zwei kleine Kampagnen:
1. **Kampagne A „Reichweite Winterdienst“** – Motiv 1, Ziel Reichweite, Frequenzbegrenzung 2 Impressionen je 7 Tage.
2. **Kampagne B „Nachrichten“** – Motive 2 + 3 als zwei Anzeigen in **einer** Anzeigengruppe (Meta verteilt das Budget auf die bessere).

## Budgetvorschlag (Test)
| Kampagne | Tagesbudget | Laufzeit | Summe max. |
|---|---|---|---|
| A Reichweite (Motiv 1) | 5 €/Tag | 7 Tage (z. B. 07.–13.12.) | 35 € |
| B Nachrichten (Motive 2 + 3) | 7 €/Tag | 14 Tage (z. B. 07.–20.12.) | 98 € |
| **Gesamt** | | | **max. 133 €** |

Sparvariante: nur Kampagne B mit 5 €/Tag × 14 Tage = 70 €. Meta rechnet die Kosten nach Auslieferung ab; das Budget ist eine Obergrenze.

**Kennzahlen – nur echte Werte aus dem Werbeanzeigenmanager:** Reichweite, Frequenz, CPM (Kosten je 1.000 Impressionen), „Begonnene Unterhaltungen“
und Kosten je Unterhaltung. **Wir nennen bewusst keine erwarteten Kosten oder Ergebnisse**: Belastbare Branchenwerte für Hausmeisterdienste im Kreis
Gütersloh haben wir nicht gefunden. Nach 3–4 Tagen und am Ende im Bericht festhalten; zusätzlich zählen, wie viele Nachrichten **echte Anfragen** waren.
Hinweis: Meta beschreibt eine „Lernphase“, die laut Meta-Hilfe nach etwa 50 Ergebnissen pro Woche endet (zitiert nach [Jon Loomer](https://www.jonloomer.com/learning-phase/);
offizielle Meta-Seite nicht direkt geprüft). Bei 5–10 €/Tag wird Kampagne B das wahrscheinlich nicht erreichen – das ist bei kleinen Tests normal und kein Grund,
die Anzeige ständig zu ändern (jede größere Änderung startet die Lernphase neu).

---

## So schaltest du die Anzeige in der Meta Business Suite (Schritt für Schritt)
> Menünamen können je nach Version leicht abweichen. Dauer ca. 20 Minuten pro Kampagne.

**Vorher einmalig prüfen**
1. Instagram ist ein **professionelles Konto** und mit der **Facebook-Seite** verbunden (Seite heißt noch „Cledo“ – vor dem Start in „Hausmeister Helden“ umbenennen,
   sonst steht „Cledo“ über der Anzeige).
2. Werbekonto mit **Zahlungsmethode**; Meta-**Kontobestätigung** abgeschlossen (laut Mac-Stand noch offen).
3. Angaben **Begünstigter/Zahler** (EU-Pflicht): „Hausmeister Helden“ bzw. Martin Ogur – öffentlich in der Werbebibliothek sichtbar.
4. Für WhatsApp als Ziel: WhatsApp-Business-Konto mit 05241 3389748 mit der Seite verknüpft. Bis dahin Ziel **Instagram Direct + Messenger**.
5. Begrüßungs-/Abwesenheitsnachricht aktiv (`marketing/whatsapp/`), damit jede Nachricht sofort eine Antwort bekommt.

**Kampagne anlegen** (business.facebook.com → links **„Werbeanzeigen“** → **„Werbeanzeige erstellen“**; für alle Einstellungen besser
oben rechts **„Im Werbeanzeigenmanager öffnen“** bzw. direkt adsmanager.facebook.com)
1. **„+ Erstellen“** → Ziel wählen: Kampagne A **„Bekanntheit“** / Kampagne B **„Interaktion“** → Weiter.
2. Kampagnenname: `HH Reichweite Winterdienst 12-2026` bzw. `HH Nachrichten Probe+Treppenhaus 12-2026`. **Sonderkategorie: keine.**
3. Kampagnenbudget aus (Budget in der Anzeigengruppe).
4. **Anzeigengruppe:**
   - A: Leistungsziel **„Reichweite maximieren“**, Frequenzbegrenzung **2 je 7 Tage**.
   - B: Conversion-Ort **„Messaging-Apps“** → **Instagram** und **Messenger** anhaken (WhatsApp erst, wenn verknüpft) → Leistungsziel **„Anzahl der Unterhaltungen maximieren“**.
     Nachrichtenvorlage: Begrüßung „Hallo! Schön, dass du schreibst. Worum geht es – Objekt und Ort?“ plus 3 Schnellfragen:
     „Probereinigung anfragen“, „Preis für mein Treppenhaus“, „Winterdienst anfragen“.
   - **Budget** Tagesbudget 5 € (A) bzw. 7 € (B), **Start-/Enddatum** setzen (Ende nicht vergessen!).
   - **Zielgruppe:** Standort Gütersloh → Radius **25 km**; Alter **28–65**; Sprache Deutsch; Interessen wie oben (A: keine Interessen).
     Falls „Advantage+ Zielgruppe“ voreingestellt ist: Alter gilt dann nur als Vorschlag – für harte Grenzen „Ursprüngliche Zielgruppenoptionen“ wählen.
   - **Platzierungen:** „Advantage+ Platzierungen“ ist ok; mindestens Instagram Feed, Stories, Reels und Facebook Feed, Stories, Reels.
     Audience Network/Messenger-Posteingang abwählen (bringt bei lokalen Diensten meist wenig Passendes).
5. **Anzeige:**
   - Identität: Facebook-Seite + Instagram-Konto @haus.meisterhelden.
   - Format **„Einzelnes Bild oder Video“** → Medien hochladen:
     Feed-Platzierungen = `…-feed/folie-01.png` (4:5), Stories/Reels = `…-reel/reel.mp4` (oder `…-story/folie-01.png`).
     Über „Medien pro Platzierung anpassen“ beides zuordnen. Automatische „Advantage+ Creative“-Verbesserungen (Musik, Filter, Textvarianten) **ausschalten**,
     damit Meta keine Texte umformuliert; Musik ggf. selbst aus der Meta-Bibliothek wählen.
   - **Primärtext, Überschrift, Beschreibung** aus diesem Dokument kopieren. CTA **„Nachricht senden“** (A: alternativ „Mehr dazu“ + Webseite).
   - Kampagne B: zweite Anzeige in derselben Anzeigengruppe für das zweite Motiv anlegen (Anzeige duplizieren → Medien/Texte tauschen).
6. **Vorschau** prüfen (Feed, Story, Reel): Text nicht von Profilbild/Buttons verdeckt? → **„Veröffentlichen“**. Meta prüft die Anzeige (meist innerhalb von 24 Std.).
7. Täglich 1× in die Ergebnisse sehen, aber in den ersten 3–4 Tagen **nichts ändern**. Nach 7 bzw. 14 Tagen: Zahlen in `berichte/` notieren
   (Reichweite, Frequenz, CPM, Unterhaltungen, Kosten je Unterhaltung, echte Anfragen).

**Kein „Beitrag bewerben“ auf Instagram-Posts der Mac-Automatik** – Werbung nur über diese Kampagnen, damit die Mac-Aufgabe (die nie Anzeigen schaltet) sauber getrennt bleibt.

## Offene Punkte
- `[OFFEN: Meta-Kontobestätigung und Umbenennung der Facebook-Seite „Cledo“ → „Hausmeister Helden“ vor dem Start]`
- ~~Probereinigung auch für selbstverwaltete WEGs?~~ Geklärt (Inhaber 02.12.2026): gilt für Hausverwaltungen, WEGs (auch selbstverwaltete) und private Vermieter, die ihre Häuser selbst verwalten; Bedingung jetzt „1 Treppenhaus je Auftraggeber“.
- `[OFFEN: Anzeigen in „du“ (Empfehlung, wie Instagram) oder für Facebook in „Sie“?]`
- `[OFFEN: Budget freigeben – Vorschlag max. 133 € bzw. Sparvariante 70 €]`
