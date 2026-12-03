# Zusatz-Inhalte für den Mac – 14.–20.12.2026 (KW51): zweiter Feed-Beitrag + Zusatz-Storys

> Entwurf vom 03.12.2026 (`instagram-manager`). **Nichts ist gepostet oder eingeplant.** Das Einplanen übernimmt die Mac-Aufgabe
> (Meta Business Suite, nur Instagram @haus.meisterhelden, kein Boost). Grundlage ist die bestehende Freigabe des Inhabers.
> Die Inhalte **ergänzen** den Mac-Redaktionsplan (1 Feed-Beitrag um 18:00, Sa/So um 10:00, + 10 Storys pro Tag). Sie doppeln weder seine Themen
> noch die Zusatz-Inhalte 04.–13.12. (`../2026-KW49-50/plan.md`). Ausgeschlossen wurden bewusst: Advent im Treppenhaus, Räumpflicht an Feiertagen,
> Entsorgung nach Weihnachten (Weihnachtsbaum), Außenwasserhahn, Rohrbruch-Tipps, Jobs-Reel vom 12.12.
> Nur Grafiken: keine Fotos, keine Kundenstimmen, keine erfundenen Zahlen. **Nur ein Beitrag mit Preisen** (Mi 16.12., Mülltonnen-Service) –
> die Werte stammen aus `portal/app/vertrieb/preisliste.json`, netto zzgl. 19 % MwSt. Kein Kontrollpreis und keine Anfahrtskosten.

## Dateien
- Quellen: `beitraege.json`, `storys.json` (Format wie `marketing/instagram/grafik.py`)
- Neu rendern: `python3 marketing/instagram/grafik.py marketing/instagram/fuer-mac/2026-KW51/beitraege.json` (bzw. `storys.json`)
- Grafiken: `marketing/instagram/fuer-mac/2026-KW51/grafiken/beitraege/<id>/folie-NN.png` (+ `reel.mp4`) und `grafiken/storys/<id>/folie-01.png`
- Übersichtsbild: `marketing/instagram/fuer-mac/2026-KW51/uebersicht.jpg`
- Formate: Karussell 1080×1350 PNG · Reel 1080×1920 MP4 ohne Ton (Sound aus der Instagram-Bibliothek beim Einplanen ergänzen) · Storys 1080×1920 PNG
- Beim Reel als Titelbild `folie-01.png` wählen. Standort „Gütersloh“ taggen.

## Plan Feed (zweiter Beitrag, 12:00)

| Tag | Uhrzeit | Format | Thema | Datei/Ordner |
|---|---|---|---|---|
| Mo 14.12. | 12:00 | Karussell (7) | Der Aushang für die Feiertage (Hausordnung) | `grafiken/beitraege/01-feiertags-aushang/folie-01…07.png` |
| Di 15.12. | 12:00 | Text-Reel (6 Folien, 21 s) | Wohnung leer über die Feiertage? Frostschutz | `grafiken/beitraege/02-leerstand-feiertage-reel/reel.mp4` |
| Mi 16.12. | 12:00 | Karussell (6) | Mülltonnen-Service rund um die Feiertage – **einziger Preis-Beitrag der Woche** | `grafiken/beitraege/03-muelltonnen-service-preis/folie-01…06.png` |
| Do 17.12. | 12:00 | Text-Reel (6 Folien, 21 s) | Probereinigung: 4 Fragen, 4 Antworten (Erinnerung) | `grafiken/beitraege/04-probereinigung-fragen-reel/reel.mp4` |
| Fr 18.12. | 12:00 | Karussell (7) | Silvester ums Haus – jetzt schon vorbereiten | `grafiken/beitraege/05-silvester-vorbereiten/folie-01…07.png` |
| Sa 19.12. | 12:00 | Text-Reel (5 Folien, 17,5 s) | Zwei Wege ins Team (Allrounder + Vertrieb) | `grafiken/beitraege/06-zwei-wege-ins-team-reel/reel.mp4` |
| So 20.12. | 12:00 | Karussell (7) | Jahresend-Check für Vermieter: Papierkram | `grafiken/beitraege/07-jahresend-check-vermieter/folie-01…07.png` |

## Plan Zusatz-Storys (je 3, zusätzlich zu den 10 Mac-Storys)
Die Zeiten liegen in den Lücken der Mac-Storys: 08:15 · 12:15 (Hinweis „Neu im Feed“ nach dem 12-Uhr-Beitrag) · 19:15.
Antworten kommen per DM. Wer will, legt in der App einen Umfrage- oder Quiz-Sticker darüber; bei den Umfrage-, Quiz-, DM- und Kontakt-Storys ist unten Platz frei.
Instagram bietet bei Storys kein Alt-Text-Feld. Der Text steht vollständig auf der Grafik.

| Tag | Uhrzeit | Datei (`grafiken/storys/…/folie-01.png`) | Inhalt |
|---|---|---|---|
| Mo 14.12. | 08:15 | `14-1-umfrage-aushang` | Umfrage per DM: Hängt bei euch ein Feiertags-Aushang? A/B/C |
| Mo 14.12. | 12:15 | `14-2-feed-hinweis` | Neu im Feed: Der Aushang für die Feiertage |
| Mo 14.12. | 19:15 | `14-3-tipp-notfallnummern` | Tipp: Notfall-Nummern sichtbar aushängen |
| Di 15.12. | 08:15 | `15-1-quiz-heizung` | Quiz per DM: Verreist – Heizung ganz aus? A/B |
| Di 15.12. | 12:15 | `15-2-reel-hinweis` | Neu im Feed: Wohnung leer über die Feiertage? |
| Di 15.12. | 19:15 | `15-3-aufloesung-nie-aus` | Auflösung: B – nie ganz aus |
| Mi 16.12. | 08:15 | `16-1-abfuhr-verschiebt-sich` | Wusstest du? Abfuhrtage verschieben sich – Abfallkalender prüfen |
| Mi 16.12. | 12:15 | `16-2-feed-hinweis` | Neu im Feed: Tonnen raus, Tonnen rein |
| Mi 16.12. | 19:15 | `16-3-dm-tonnen` | Antworte per DM: Wie viele Tonnen stehen bei euch? |
| Do 17.12. | 08:15 | `17-1-probe-erinnerung` | Noch bis 31.01.2027: Probereinigung kostenlos |
| Do 17.12. | 12:15 | `17-2-reel-hinweis` | Neu im Feed: Probereinigung – 4 Fragen |
| Do 17.12. | 19:15 | `17-3-kontakt-probe` | Schreib „Probe“ – WhatsApp 05241 3389748 (Link-Sticker wa.me/4952413389748) |
| Fr 18.12. | 08:15 | `18-1-quiz-boeller` | Quiz per DM: Böller-Reste – Gelber Sack oder Restmüll? |
| Fr 18.12. | 12:15 | `18-2-feed-hinweis` | Neu im Feed: Silvester vorbereiten |
| Fr 18.12. | 19:15 | `18-3-aufloesung-restmuell` | Auflösung: B – Restmüll, Blindgänger vorher wässern |
| Sa 19.12. | 08:15 | `19-1-allrounder` | Wir suchen Allrounder, 15–20 €/h, Gleitzeit (aktualisiert 03.12.) |
| Sa 19.12. | 12:15 | `19-3-reel-hinweis` | Neu im Feed: Zwei Wege ins Team |
| Sa 19.12. | 19:15 | `19-2-vertrieb` | Wir suchen Vertrieb & Kunden: Grundgehalt plus Provision |
| So 20.12. | 08:15 | `20-1-frist-abrechnung` | Frist-Check: Betriebskostenabrechnung 2025 bis 31.12. (§ 556 Abs. 3 BGB) |
| So 20.12. | 12:15 | `20-2-feed-hinweis` | Neu im Feed: Jahresend-Check Papierkram |
| So 20.12. | 19:15 | `20-3-advent-dm` | Schönen 4. Advent – was steht noch auf deiner Liste? (DM) |

---

## Beiträge im Detail (Caption, Hashtags, Alt-Text)

### 1 · Mo 14.12., 12:00 · Karussell „Der Aushang für die Feiertage“
**Ziel:** Vermieter und Verwaltungen sollen den Beitrag speichern und teilen. Zeigt, dass wir an die Organisation denken.
```
Vor Weihnachten ins Treppenhaus: der Aushang für die Feiertage 📌

1️⃣ Notfall-Nummern: Wen rufen Mieter bei Heizungsausfall oder Wasserschaden an, wenn das Büro zu ist?
2️⃣ Müll-Termine: Rund um Feiertage verschieben sich Abfuhrtermine oft. Abfallkalender der Stadt prüfen und aushängen.
3️⃣ Wer räumt? Schnee und Glätte machen keine Feiertagspause. Klar regeln, wer räumt und streut.
4️⃣ Fluchtweg frei: Kartons, Geschenkpakete und Schuhe gehören in die Wohnung, nicht auf Treppe und Flur.
5️⃣ Ruhezeiten: Kurz an die Hausordnung erinnern. Freundlich formuliert wirkt es am besten.

Speicher dir die Liste für deinen Aushang. Und wenn du Treppenhaus, Winterdienst oder Mülltonnen abgeben willst: Wir sind in Gütersloh & Umgebung für Vermieter und Verwaltungen da.
📲 WhatsApp 05241 3389748 (Link in der Bio)
```
**Hashtags:** `#gütersloh #kreisgütersloh #hausordnung #treppenhaus #vermieter #hausverwaltung #weihnachten #vermietertipps #hausmeisterservice #hausmeistergütersloh`
**Alt-Text:** Karussell in Dunkelgrün mit grüner Schrift: „Für Vermieter & Verwaltungen – Der Aushang für die Feiertage. 5 Punkte, die vor Weihnachten ins Treppenhaus gehören.“ 1 Notfall-Nummern, 2 Müll-Termine (Abfuhr verschiebt sich, Abfallkalender prüfen), 3 Wer räumt?, 4 Fluchtweg frei, 5 freundlich an die Ruhezeiten erinnern. Schluss: „Feiertage entspannt?“ – Treppenhaus, Winterdienst, Mülltonnen, WhatsApp 05241 3389748.

### 2 · Di 15.12., 12:00 · Text-Reel „Wohnung leer über die Feiertage?“
**Ziel:** Reichweite bei Vermietern und Eigentümern und Nutzen der kostenlosen Zusatzkontrollen zeigen. Die Kontrolle ohne Auftrag hat keinen Preis im Beitrag.
```
Über die Feiertage steht eine Wohnung leer oder deine Mieter sind verreist? 4 Dinge, damit nach Silvester nichts eingefroren ist ❄️

1️⃣ Heizung nie ganz aus – mindestens Frostschutz, besser etwas mehr. Innentüren offen lassen.
2️⃣ Bei längerem Leerstand Wasserleitungen absperren und entleeren lassen – frag deinen Installateur.
3️⃣ Jemand schaut regelmäßig nach: Läuft die Heizung? Feuchte Stellen? Quillt der Briefkasten über?
4️⃣ Lies deine Gebäudeversicherung: Viele Policen stellen bei Leerstand Pflichten, zum Beispiel regelmäßige Kontrollen oder abgesperrtes Wasser.

Unsere Kunden in Gütersloh & Umgebung haben es leicht: Bei laufendem Auftrag sind zusätzliche Kontrollen kostenlos – mit Fotoprotokoll.
📲 WhatsApp 05241 3389748

Allgemeine Tipps, kein Versicherungs- oder Rechtsrat.
```
**Hashtags:** `#gütersloh #kreisgütersloh #frostschutz #leerstand #vermieter #eigentümer #wasserschaden #winter #hausmeisterservice #hausmeistergütersloh`
**Alt-Text:** Text-Reel mit sechs Tafeln: „Über die Feiertage – Wohnung leer? 4 Dinge, damit nach Silvester nichts eingefroren ist.“ 1 Heizung nie ganz aus, 2 Wasser absperren (Fachbetrieb fragen), 3 Jemand schaut nach, 4 Versicherung lesen. Schluss: „Wir schauen nach – bei laufendem Auftrag sind zusätzliche Kontrollen kostenlos, mit Fotoprotokoll“, WhatsApp 05241 3389748.

### 3 · Mi 16.12., 12:00 · Karussell „Tonnen raus, Tonnen rein – wer macht's?“ (einziger Preis-Beitrag der Woche)
**Ziel:** Anfragen für den Mülltonnen-Service. Der Preis ist transparent und stammt aus der freigegebenen Preisliste.
```
Rund um Weihnachten und Neujahr ändern sich die Abfuhrtage – und die Tonnen stehen am falschen Tag an der Straße? 🗑️

Unser Mülltonnen-Service in Gütersloh & Umgebung:
✅ Tonnen rechtzeitig an die Straße, nach dem Abfallkalender
✅ Nach der Leerung zurückstellen
✅ Müllplatz auf Wunsch sauber halten
✅ Gebäudekontrolle mit Fotoprotokoll inklusive

Preise: 6,50 € je Abfuhrtermin + 1,34 € je geleerte Tonne. Müllplatz kehren: 4,45 € pro Woche.
Beispiel: 3 Tonnen an einem Abfuhrtermin = 10,52 € netto.

Alle Preise netto zzgl. 19 % MwSt. Für Privatkunden brutto: 7,74 € je Abfuhrtermin + 1,59 € je Tonne, Beispiel 12,52 €.

📲 Schick uns Anzahl der Tonnen und Abfuhrrhythmus per WhatsApp an 05241 3389748 – du bekommst ein Angebot. Besichtigung kostenlos.
```
**Hashtags:** `#gütersloh #kreisgütersloh #mülltonnen #mülltonnenservice #abfuhr #vermieter #hausverwaltung #hausmeisterservice #hausmeistergütersloh #verl`
**Alt-Text:** Karussell „Feiertage & Abfuhr – Tonnen raus, Tonnen rein: wer macht's?“. Folie 2: Termine verschieben sich rund um Weihnachten und Neujahr. Folie 3: Häkchenliste – Tonnen an die Straße, zurückstellen, Müllplatz sauber halten, Gebäudekontrolle mit Fotoprotokoll inklusive. Folie 4: 6,50 € je Abfuhrtermin plus 1,34 € je geleerte Tonne, Müllplatz kehren 4,45 € pro Woche, netto. Folie 5: Beispiel 3 Tonnen = 10,52 € netto, 12,52 € inkl. MwSt. Schluss: „Wie viele Tonnen hast du?“, WhatsApp 05241 3389748.

### 4 · Do 17.12., 12:00 · Text-Reel „Probereinigung: 4 Fragen, 4 Antworten“
**Ziel:** Erinnerung an das Kennenlern-Angebot vor der Feiertagspause. Begleitet die Briefaktion vom 25.11. Das Format ist ein anderes als beim Ablauf-Karussell vom 04.12.
```
Probereinigung kostenlos – die 4 häufigsten Fragen 🧹

❓ Wer kann mitmachen? – Hausverwaltungen, WEGs (auch selbstverwaltete) und private Vermieter, die ihre Häuser selbst verwalten.
❓ Wie viel? – Ein Treppenhaus je Auftraggeber. Gebäudekontrolle mit Fotoprotokoll inklusive.
❓ Bis wann? – Anfrage bis 31.01.2027. Den Termin stimmen wir mit dir ab, gern auch im neuen Jahr.
❓ Muss ich danach buchen? – Nein. Du entscheidest. Passt es, bekommst du ein Angebot nach Aufwand.

Gütersloh und ca. 25 km Umkreis, z. B. Rheda-Wiedenbrück, Verl, Harsewinkel, Steinhagen.
📲 Schreib „Probe“ per WhatsApp an 05241 3389748 (Link in der Bio). Antwort innerhalb von 24 Stunden.
```
**Hashtags:** `#gütersloh #kreisgütersloh #hausverwaltung #wegverwaltung #treppenhausreinigung #probereinigung #vermieter #hausmeisterservice #hausmeistergütersloh #rhedawiedenbrück`
**Alt-Text:** Text-Reel „Probereinigung kostenlos – 4 Fragen, 4 Antworten, für Hausverwaltungen, WEGs & private Vermieter“. Wer kann mitmachen (Hausverwaltungen, WEGs auch selbstverwaltet, private Vermieter, die selbst verwalten), wie viel (1 Treppenhaus je Auftraggeber, Gebäudekontrolle mit Fotoprotokoll inklusive), bis wann (Anfrage bis 31.01.2027), muss ich buchen (nein, du entscheidest). Schluss: „Schreib Probe“, Gütersloh und ca. 25 km Umkreis, WhatsApp 05241 3389748.

### 5 · Fr 18.12., 12:00 · Karussell „Silvester ums Haus – jetzt schon vorbereiten“
**Ziel:** Speichern und Teilen mit nützlichen Tipps vor dem Jahreswechsel. Zusätzlich Bedarf an Gehweg- und Müllplatz-Reinigung wecken.
```
Silvester ums Haus: Jetzt schon vorbereiten, damit am 1. Januar nur gekehrt werden muss 🎆

1️⃣ Mülltonnen weg von der Hauswand – am besten in Box oder Garage. Volle Tonnen können durch Raketen Feuer fangen.
2️⃣ Balkon leer räumen: Brennbares reinholen, Fenster und Dachluken in der Nacht schließen.
3️⃣ Blindgänger liegen lassen: nicht erneut anzünden, mit Wasser übergießen und erst dann entsorgen.
4️⃣ Abgebrannte und abgekühlte Böller- und Raketenreste gehören in den Restmüll – nicht in den Gelben Sack.
5️⃣ Wer kehrt den Gehweg? In Gütersloh sind die Eigentümer der angrenzenden Grundstücke für den Gehweg zuständig. Vorher regeln, wer am Neujahrstag kehrt.

Häng dir die Liste in den Hausflur oder schick sie deinen Mietern.
Lieber selbst ausschlafen? Frag uns nach Gehweg- und Müllplatz-Reinigung in Gütersloh & Umgebung.
📲 WhatsApp 05241 3389748

Quelle Gehweg: Straßenreinigungs- und Gebührensatzung der Stadt Gütersloh (guetersloh.de). Andere Städte haben eigene Satzungen. Allgemeine Infos, kein Rechtsrat.
```
**Hashtags:** `#gütersloh #kreisgütersloh #silvester #silvestertipps #feuerwerk #mülltonnen #vermieter #eigentümer #hausmeisterservice #hausmeistergütersloh`
**Alt-Text:** Karussell „Silvester ums Haus – Jetzt schon vorbereiten. 5 Tipps, damit am 1. Januar nur gekehrt werden muss.“ 1 Tonnen weg von der Hauswand, 2 Balkon leer räumen, Fenster und Dachluken schließen, 3 Blindgänger liegen lassen und mit Wasser übergießen, 4 abgekühlte Reste in den Restmüll, 5 Wer kehrt den Gehweg? In Gütersloh die Eigentümer. Schluss: „Neujahr ausschlafen?“, Gehweg- und Müllplatz-Reinigung, WhatsApp 05241 3389748.

### 6 · Sa 19.12., 12:00 · Text-Reel „Zwei Wege ins Team“
**Ziel:** Bewerbungen für beide freigegebenen Stellen (Allrounder und Vertrieb). Im Unterschied zum Reel vom 12.12. (nur Allrounder) zeigt es beide Stellen nebeneinander.
```
Jobs in Gütersloh: zwei Wege ins Team von Hausmeister Helden (m/w/d) 💪

🧹 Allrounder – Winterdienst, Treppenhäuser, Garten, Mülltonnen, kleine Reparaturen und Ausbesserungen. 15–20 € pro Stunde, je nach Erfahrung.
📞 Vertrieb & Kundenbetreuung – Hausverwaltungen und Vermieter anrufen, Besichtigungen vereinbaren, Angebote nach unserer Preisliste. Grundgehalt plus Provision für jeden gewonnenen Auftrag, vor Ort in Gütersloh.

Als Aushilfe (Minijob), in Teilzeit oder Vollzeit. Einarbeitung direkt durch den Inhaber.
Gleitzeit, flexible Zeiten. Ehrlich gesagt: Als Allrounder hast du nur im Winter Bereitschaft – bei Schnee geht es früh los, je nach Wetter auch am Wochenende.

Kein Anschreiben nötig – schreib „Job“ per WhatsApp an 05241 3389748 oder per DM.
Kennst du jemanden in Gütersloh, Verl oder Rheda-Wiedenbrück? Teil das Reel!
```
**Hashtags:** `#jobsgütersloh #gütersloh #kreisgütersloh #minijobgütersloh #teilzeitjob #vertrieb #kundenservice #hausmeister #verl #rhedawiedenbrück`
**Alt-Text:** Text-Reel „Jobs in Gütersloh – Zwei Wege ins Team, Minijob, Teilzeit oder Vollzeit (m/w/d)“. Allrounder: Winterdienst (Bereitschaft nur im Winter), Treppenhäuser reinigen, Garten, Mülltonnen, kleine Reparaturen und Ausbesserungen, 15–20 € pro Stunde je nach Erfahrung. Vertrieb & Kunden: Hausverwaltungen anrufen, Besichtigungen vereinbaren, Angebote nach Preisliste, Grundgehalt plus Provision. „Ehrlich gesagt: Gleitzeit, flexibel. Allrounder haben nur im Winter Bereitschaft – bei Schnee geht es früh los. Dafür Einarbeitung direkt durch den Inhaber.“ Schluss: „Kein Anschreiben nötig“, WhatsApp 05241 3389748.

### 7 · So 20.12., 12:00 · Karussell „Jahresend-Check: Papierkram“
**Ziel:** Private Vermieter sollen speichern. Die Abrechnungsfrist ist ein klarer Aufhänger, das Argument sind getrennte Rechnungen und Protokolle.
```
Jahresend-Check für Vermieter: 5 Punkte Papierkram vor dem 31. Dezember 📋

1️⃣ Abrechnung 2025 raus? Wenn du nach Kalenderjahr abrechnest, muss die Betriebskostenabrechnung 2025 bis 31.12.2026 beim Mieter sein (§ 556 Abs. 3 BGB).
2️⃣ Belege 2026 nach Kostenart sortieren: Reinigung, Winterdienst, Garten, Müll.
3️⃣ Winterdienst- und Kontrollprotokolle ablegen. Im Streitfall zählt der Nachweis.
4️⃣ Verträge prüfen: Laufzeiten und Kündigungsfristen deiner Dienstleister notieren.
5️⃣ 2027 planen: Wartungen, Rauchmelder-Check, Dachrinne, Gartensaison – Termine jetzt eintragen.

Bei uns in Gütersloh & Umgebung gibt es Rechnungen getrennt nach Leistung und Winterdienst mit Einsatzprotokoll.
Schönen 4. Advent! 📲 WhatsApp 05241 3389748

Allgemeine Infos, kein Rechts- oder Steuerrat. Quelle: § 556 BGB, gesetze-im-internet.de.
```
**Hashtags:** `#gütersloh #kreisgütersloh #vermieter #nebenkostenabrechnung #betriebskosten #vermietertipps #jahresende #hausverwaltung #hausmeisterservice #hausmeistergütersloh`
**Alt-Text:** Karussell „Für Vermieter – Jahresend-Check: Papierkram. 5 Punkte vor dem 31. Dezember.“ 1 Abrechnung 2025 raus? Bei Abrechnung nach Kalenderjahr bis 31.12.2026 beim Mieter (§ 556 Abs. 3 BGB). 2 Belege 2026 sortieren, 3 Protokolle ablegen, 4 Verträge prüfen, 5 2027 planen (Wartungen, Rauchmelder-Check, Dachrinne, Gartensaison). Schluss: „Klare Rechnungen 2027?“ – getrennt nach Leistung, mit Protokoll, WhatsApp 05241 3389748.

---

## Hinweise für den Mac / Inhaber
- **Aktualisiert 03.12.2026 (Inhaber-Entscheidung Stellen):** Reel 6 „Zwei Wege ins Team“ (Folien 2 und 4, reel.mp4) und Story `19-1-allrounder` neu gerendert – 15–20 €/h statt 15–16 €/h, Gleitzeit, Winterdienst-Bereitschaft nur im Winter, kleine Reparaturen und Ausbesserungen. `uebersicht.jpg` an diesen Stellen ersetzt. Bereits eingeplante alte Dateien bitte austauschen.
- **Abstimmung mit dem Mac-Plan:** Ab 17.12. stehen im Mac-Plan nur Stichworte. Damit sich nichts doppelt, sollten die Stichworte so ausgearbeitet werden:
  „Silvester-Reste“ erst am **01./02.01.** als kurzer Nachher-Hinweis zum Kehren, ohne die Tipps vom 18.12. zu wiederholen.
  „Jahreswechsel-Check“ für das **Gebäude** (Rundgang: Dach, Keller, Heizung). Der Papierkram ist hier am 20.12. schon abgedeckt.
- **Einziger Preis-Beitrag** der Woche: 16.12. (Mülltonnen-Service). Die anderen Beiträge nennen keine Leistungspreise, nur den Stundenlohn in der Stellenanzeige.
- Die Probereinigung (17.12.) gilt laut Inhaber nur für Anfragen bis 31.01.2027.
- Bei Glatteis oder Schnee in der Woche: Den Mülltonnen-Beitrag (16.12.) mit einem anderen Tag tauschen. Winterdienst-Inhalte kommen dann vom Mac.
