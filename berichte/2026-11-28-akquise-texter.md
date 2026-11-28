# Bericht akquise-texter – 28.11.2026 (nachgeholter Lauf, Teil 2)

## Was wurde gemacht
- Grundlagen gelesen: `CLAUDE.md`, `firma/profil.md`, `portal/app/vertrieb/preisliste.json`, `leads/leads.csv` (L038–L051),
  `leads/adressen.csv`, `berichte/2026-11-28-lead-finder.md`, Muster-Briefe L035 und L037.
- **14 Briefe** (L038–L051) in `akquise/briefe/`, jeweils mit LinkedIn-Nachricht (unter 300 Zeichen) und Nachfass-Plan.
  - Wohnungsunternehmen/Verwaltung: L038 (Pilotobjekt, Handwerkerportal), L039, L051 (Ankauf von Mehrfamilienhäusern)
  - Bauträger L040: beide Projektadressen genannt, Angebot kostenlose Kostenschätzung für den ersten Wirtschaftsplan
  - Autohäuser L042–L044: Winterdienst mit Einsatzprotokoll für Ausstellungs- und Parkflächen, Einsatzzeiten nach Öffnungszeiten (ohne feste Uhrzeit)
  - Hotels L041, L048–L050: Wege/Parkplätze, Winterdienst, Kleinreparaturen; Klosterpforte zusätzlich Grünpflege vor Veranstaltungen; Parkhotel nur als Ergänzung
  - Multiplikatoren L045–L047: **kein Verkaufsbrief**, sondern Kooperationsangebot an den Verein (Infotext für Mitglieder, Kurzvortrag ca. 20 Min., örtlicher Ansprechpartner)
- **Preise:** Nur ein Beispiel, und zwar in L039 und L051: Winterdienst 125 € Bereitstellung je Objekt und Saison + 25 € je Streueinsatz bis 25 m (netto). Bei Autohäusern und Hotels gibt es kein Preisbeispiel, weil die Preisliste nur Preise je laufendem Meter enthält und keine Flächenpreise für Parkplätze.
- **Kontrolle:** Überall steht nur „Sichtkontrolle bei jedem Einsatz inklusive“. Das Fotoprotokoll ist ausdrücklich ein eigener Termin (L038, L051). Es gibt keine Kapazitätsversprechen und keine Frist von 48 Stunden für Angebote.
- **14 E-Mail-Entwürfe** in `akquise/emails/`, jeweils Fassung A (nach Telefonat-Einwilligung) und B (nach Antwort auf den Brief), mit Kopf `an`/`voraussetzung`/`status: entwurf`.
- **Anrufliste** `akquise/anrufliste.md` um Nr. 38–51 ergänzt (Telefon, Ansprechpartner, Zeitpunkt, Aufhänger).
- **PDFs:** Die 14 neuen Briefe ergeben ohne „ZU LANG“ und ohne offene Platzhalter `akquise/briefe/pdf/neue-briefe-2026-11-28.pdf` (14 Seiten). Danach wurde das Sammel-PDF neu erstellt: `akquise/briefe/pdf/alle-briefe.pdf` (51 Seiten).
- `leads/leads.csv`: L038–L051 haben jetzt `status = entwurf_fertig`, `naechster_schritt` ist gesetzt.

## Zur Freigabe (Inhaber)
| ID | Brief | E-Mail | Vor Versand |
|---|---|---|---|
| L038 | `akquise/briefe/L038-handwerksbau-ag.md` | `akquise/emails/L038-handwerksbau-ag.md` | an Sitz Dortmund, z. Hd. Technische Leitung |
| L039 | `akquise/briefe/L039-outoffice.md` | `akquise/emails/L039-outoffice.md` | – |
| L040 | `akquise/briefe/L040-schoenborn-bau.md` | `akquise/emails/L040-schoenborn-bau.md` | Kostenschätzung kostenlos – ok? |
| L041 | `akquise/briefe/L041-klosterpforte.md` | `akquise/emails/L041-klosterpforte.md` | Marienfeld im Einsatzgebiet? |
| L042 | `akquise/briefe/L042-schroeder-team-verl.md` | `akquise/emails/L042-schroeder-team-verl.md` | – |
| L043 | `akquise/briefe/L043-autohaus-brinker.md` | `akquise/emails/L043-autohaus-brinker.md` | – |
| L044 | `akquise/briefe/L044-autohaus-markoetter.md` | `akquise/emails/L044-autohaus-markoetter.md` | **erst anrufen**, Empfänger anpassen |
| L045 | `akquise/briefe/L045-haus-und-grund-guetersloh.md` | `akquise/emails/L045-haus-und-grund-guetersloh.md` | Vortrag/Kooperation gewollt? |
| L046 | `akquise/briefe/L046-haus-und-grund-wiedenbrueck.md` | `akquise/emails/L046-haus-und-grund-wiedenbrueck.md` | wie L045 |
| L047 | `akquise/briefe/L047-haus-und-grund-rietberg.md` | `akquise/emails/L047-haus-und-grund-rietberg.md` | Rietberg im Einsatzgebiet? keine E-Mail-Adresse |
| L048 | `akquise/briefe/L048-hotel-reuter.md` | `akquise/emails/L048-hotel-reuter.md` | – |
| L049 | `akquise/briefe/L049-ringhotel-appelbaum.md` | `akquise/emails/L049-ringhotel-appelbaum.md` | – |
| L050 | `akquise/briefe/L050-parkhotel-guetersloh.md` | `akquise/emails/L050-parkhotel-guetersloh.md` | **erst anrufen**, Empfänger anpassen |
| L051 | `akquise/briefe/L051-imran-immobilien.md` | `akquise/emails/L051-imran-immobilien.md` | **erst anrufen** (eigener Bestand?) |

## Heutige Anrufliste (Top 5)
Der 28.11. ist ein Samstag. Hotels und Autohäuser sind meist erreichbar, Verwaltungen eher ab Montag.
1. **L044 Autohaus Markötter, 05241 95040:** „Wer entscheidet über Winterdienst und Außenanlagen am Standort Auf'm Kampe, Sie vor Ort oder die Zentrale in Bielefeld?“
2. **L050 Parkhotel Gütersloh (VIVENO), 05241 877-0:** „Wenn es bei Schnee oder Laub eng wird, springen wir als Ergänzung zu Ihren Dienstleistern ein, mit Einsatzprotokoll. Wer ist für Technik und Außenanlagen zuständig?“
3. **L051 Imran Immobilien, 05242 44754:** „Halten Sie selbst Mehrfamilienhäuser in Rheda-Wiedenbrück oder Gütersloh? Ab der Übernahme kümmern wir uns um Treppenhaus, Tonnen und Winterdienst.“
4. **L009 Hausverwaltung Santak, 05242 404641** (A, noch kein Ergebnis eingetragen): „Ihre Objekte in Rheda-Wiedenbrück, Gütersloh und Rietberg liegen alle in unserem Gebiet. Fester Ansprechpartner, Reaktion innerhalb von 24 Stunden.“
5. **L010 Dari Immobilien, 05241 6014999** (noch kein Ergebnis eingetragen): „Sie bieten einen Notfalldienst bis 20 Uhr, wir sind Mo–Sa 7–20 Uhr erreichbar. Von Inhaber zu Inhaber.“

## Fragen an den Inhaber
1. **Eigentümervereine (L045–L047):** Ist eine Kooperation gewünscht? Darf ein kostenloser Kurzvortrag zugesagt werden? Eine bezahlte Anzeige ist im Brief bewusst nicht angeboten.
2. **Einsatzgebiet:** Gehören Harsewinkel-Marienfeld (L041) und Rietberg (L047) dazu? Der Umkreis im Profil ist noch `[OFFEN]`.
3. **Frühe Räumung:** Sind bei Autohäusern und Hotels Einsätze vor 7 Uhr möglich? Der Lead-Finder empfiehlt „Räumung vor Öffnung (7 Uhr)“. Das wurde nicht zugesagt, weil es im Profil nicht steht.
4. **Kostenschätzung für Bauträger (L040):** Ist sie als kostenlose Leistung in Ordnung?

## Gefundene Probleme in Bestandsdateien (nicht geändert, bitte entscheiden)
- **„sofort startklar“** steht in 25 älteren Briefen (L001–L020, L022, L024, L032, L035, L036), meist im P.S. und in L001 im Betreff. Das ist ein Kapazitätsversprechen. Diese Briefe sind auch im neuen Sammel-PDF enthalten. Vorschlag: Das P.S. durch „Rufen Sie mich direkt an oder schreiben Sie per WhatsApp: 05241 3389748 (Mo–Sa, 7–20 Uhr).“ ersetzen.
- **`akquise/nachfass-serie.md`:**
  - In der Postkarte „Winter“ steht „Winterdienst startklar“.
  - Dort wird nur die Saisonpauschale genannt, nicht der Standard (Bereitstellung + je Einsatz).
  - In der Postkarte „Laub/Frühjahr“ steht „0,30–0,40 € netto je m² Grünfläche und Monat“. Dieser Preis steht nicht in `preisliste.json`.
  - In den Nachfass-Plänen der neuen Briefe steht ein Hinweis, diese Texte vor Gebrauch zu prüfen.
- Die Aufhänger älterer Leads in der Anrufliste (z. B. L009, L002, L003) sprechen von „Kontrollprotokoll“. Gemeint sein sollte die „Sichtkontrolle bei jedem Einsatz“. Beim Telefonieren bitte nicht „Protokoll kostenlos“ sagen.
