# Bericht instagram-manager – 02.12.2026

Auftrag des Inhabers: mehr Beiträge und Storys auf Instagram, dazu Werbung für mehr Reichweite, auf die er Ads schalten kann.
**Nichts ist gepostet, eingeplant oder geschaltet.** Einplanen macht weiterhin die Mac-Aufgabe, Anzeigen schaltet der Inhaber selbst.

## A) Mehr Inhalte für den Mac (zusätzlich zum Mac-Redaktionsplan)
Ordner: `marketing/instagram/fuer-mac/2026-KW49-50/` – **Plan für den Mac: `plan.md`** (Tag/Uhrzeit/Datei, Captions, Hashtags, Alt-Texte) · **Übersicht: `uebersicht.jpg`**

**10 zusätzliche Feed-Beiträge** (zweiter Beitrag pro Tag, Vorschlag 12:00; der Mac-Beitrag bleibt bei 18:00 bzw. Sa/So 10:00), davon 6 Karussells und 4 Text-Reels:

| Tag | Format | Thema | Datei |
|---|---|---|---|
| Fr 04.12. | Karussell 7 | Kennenlern-Angebot: kostenlose Probereinigung (Verwaltungen, bis 31.01.2027) | `grafiken/beitraege/01-probereinigung-verwaltungen/` |
| Sa 05.12. | Reel 17,5 s | Wusstest du? Räumpflicht Gütersloh (Satzung § 4) | `grafiken/beitraege/02-wusstest-du-raeumzeiten-reel/reel.mp4` |
| So 06.12. | Karussell 7 | Saison-Kalender „Dein Haus durchs Jahr“ | `grafiken/beitraege/03-hausmeister-jahreskalender/` |
| Mo 07.12. | Karussell 6 | 3 Mythen zu Nebenkosten (§ 556 BGB, § 35a EStG) | `grafiken/beitraege/04-nebenkosten-mythen/` |
| Di 08.12. | Reel 17,5 s | 3 Fehler bei der Vergabe des Hausmeisterservice | `grafiken/beitraege/05-drei-fehler-vergabe-reel/reel.mp4` |
| Mi 09.12. | Karussell 6 | Treppenhaus Vorher/Nachher als Checkliste (ohne Fotos) | `grafiken/beitraege/06-treppenhaus-checkliste/` |
| Do 10.12. | Karussell 6 | Hinter den Kulissen: So entsteht der Treppenhaus-Preis (netto + brutto) | `grafiken/beitraege/07-treppenhaus-preis/` |
| Fr 11.12. | Karussell 7 | Wusstest du? Gehwegreinigung laut Satzung (§ 2, § 3) | `grafiken/beitraege/08-gehweg-reinigung-satzung/` |
| Sa 12.12. | Reel 15 s | Jobs: Verstärkung gesucht, 15–16 €/h je nach Erfahrung | `grafiken/beitraege/09-jobs-verstaerkung-reel/reel.mp4` |
| So 13.12. | Reel 18 s | 4 Fragen an deinen Hausmeister (FAQ, Frage per DM) | `grafiken/beitraege/10-fragen-aus-der-praxis-reel/reel.mp4` |

**25 Zusatz-Storys** (je 5 für Sa 05.12. bis Mi 09.12., Uhrzeiten 08:15/11:15/12:15/16:15/19:15): Satzungsfakten Räumen/Salz mit Quelle, Quiz und Umfragen „Antworte per DM“,
Probereinigung, Hinter den Kulissen (Protokoll, getrennte Rechnung – ohne Personenfotos), Jobs 15–16 €/h. Dateien: `grafiken/storys/<id>/folie-01.png`.

Quellen: [Straßenreinigungs- und Gebührensatzung Gütersloh, Lesefassung inkl. XIX. Nachtrag, gültig ab 01.01.2026](https://www.guetersloh.de/de-wAssets/docs/fachbereich-70-stadtreinigung/Strassenreinigungssatzung.pdf);
§ 556 BGB, § 35a EStG, § 2 BetrKV (gesetze-im-internet.de). Themen bewusst außerhalb des Mac-Plans 03.–16.12.

## B) Reichweiten-Werbung (Meta: Instagram + Facebook)
Ordner: `marketing/instagram/werbung/2026-12-reichweite/` – **Texte, Zielgruppe, Budget, Schritt-für-Schritt: `kampagne.md`** · **Übersicht: `uebersicht.jpg`**
Je Motiv: Feed 4:5, Story 9:16 (Bild) und Text-Reel 9:16 (12 s, MP4 ohne Ton – Musik nur aus der Meta-Bibliothek).
1. **Winterdienst** (Vermieter/Verwaltungen): „Bis 7 Uhr geräumt?“ – Ziel **Reichweite**, 5 €/Tag × 7 Tage.
2. **Probereinigung kostenlos** (Hausverwaltungen/WEG-Verwaltungen, bis 31.01.2027) – Ziel **Nachrichten**.
3. **Treppenhaus mit klarem Preis** (private Vermieter): 3 Etagen wöchentlich 42,84 € je Reinigung inkl. MwSt. (≈ 185,64 €/Monat; netto 36 €/≈ 156 €) – Ziel **Nachrichten**.
Motive 2 und 3 laufen in einer Nachrichten-Kampagne mit 7 €/Tag × 14 Tage. Testbudget insgesamt max. 133 € (Sparvariante 70 €). Kostenkennzahlen nenne ich bewusst nicht, weil ich keine belastbare Quelle habe.

**Veraltet markiert:** `marketing/instagram/werbung/kampagne.md` (Banner), `werbung/anzeigen.json` (Feld `status`), `werbung/grafiken/anzeigen/VERALTET.txt`.
Korrigiert: Highlight-Zeile in `marketing/instagram/profil.md` (jetzt „Sichtkontrolle bei jedem Einsatz inklusive“).

## Prüfungen
- `pytest marketing/instagram/tests`: 18 bestanden · `python3 werkzeuge/preise.py --pruefen`: Preise stimmen überein.
- Alle Folien angesehen. Überläufe (lange Wörter) habe ich mit kleinerer Schrift behoben.
- Keine Fotos, keine Kundenstimmen, keine erfundenen Zahlen, keine Anfahrtskosten, keine Kapazitätsversprechen. Preise immer netto mit MwSt.-Hinweis, für Privatkunden auch brutto.

## Braucht Freigabe des Inhabers
- 10 Beiträge + 25 Storys zum Einplanen durch den Mac (laut Dauerfreigabe nur das Einplanen, nicht die Veröffentlichung durch Cloud-Agenten).
- 3 Anzeigenmotive, Texte und Budget (max. 133 €).

## Fragen an den Inhaber
1. Gilt die Probereinigung auch für selbstverwaltete WEGs? Bis zur Klärung steht überall „1 Treppenhaus je Verwaltung“.
2. Sollen die Anzeigen in „du“ laufen (wie auf Instagram, so umgesetzt) oder auf Facebook in „Sie“? Eine Sie-Fassung für Motiv 2 liegt bei.
3. **Widerspruch in den Firmendaten:** In `firma/profil.md` steht unter „Leistungen“: „Gebäudekontrolle mit Protokoll – kostenlos inklusive bei jeder Leistung“. Laut Preisliste gilt dagegen: Sichtkontrolle inklusive, Objektkontrolle mit Fotoprotokoll 27 € netto. Bitte die Zeile im Profil korrigieren lassen.
4. Der angeheftete Beitrag KW48 „So betreuen wir dein Haus“ (`2026-KW48.json`, Folie 5) und `2026-KW48.md` enthalten noch „Gebäudekontrolle mit Protokoll ist immer inklusive“. Auch das Mac-Thema vom 10.12. „Gebäudekontrolle mit Protokoll“ sollte so formuliert werden, dass klar ist: Sichtkontrolle inklusive, Fotoprotokoll 27 €. Sollen Beitrag und Caption ersetzt werden?
5. Vor dem Start der Werbung: Meta-Kontobestätigung abschließen und die Facebook-Seite „Cledo“ in „Hausmeister Helden“ umbenennen. Für WhatsApp als Anzeigenziel muss das WhatsApp-Business-Konto verknüpft sein.
6. Der KW49-Repo-Plan sah für 05.12. ein Verstärkungs-Reel ohne Lohnangabe vor. Falls es noch nicht gepostet ist, stattdessen Beitrag 9 vom 12.12. nehmen.
