# Bericht lead-finder – 02.12.2026 (Tageslauf, gedrosselt)

## Was wurde gemacht
- Vorher gelesen: `CLAUDE.md`, `firma/profil.md` (neu: Randorte ca. 25 km nur bei mehreren Aufträgen, deshalb Kerngebiet bis 20 km bevorzugt),
  `leads/leads.csv` (L001–L065, E001–E015), `leads/adressen.csv`, `leads/ausschreibungen.md` und den Bericht vom 01.12. mit der Liste „bewusst nicht aufgenommen“.
- Vorgabe aus dem Wochenplan: **höchstens 5 neue Leads, nur A oder B**.
- Neue Quellen statt Verzeichnissen: Händler und Gewerbe mit eigenen Standorten, Kita-Träger und Kirchengemeinden mit mehreren Gebäuden,
  Bauträger mit Wohnungseigentum (Fertigstellung 2026/27), Ärztehäuser, Gewerbeparks und Einkaufszentren in Gütersloh, Rheda und Verl.
- Jeder Lead wurde im Impressum bzw. auf der eigenen Webseite geprüft. Abrufdatum ist überall der 02.12.2026.
- Abgleich mit dem Bestand nach Name, Anschrift, Webseite und Konzern: keine Duplikate.
- Status ist überall `neu`. Die Anschriften stehen in `leads/adressen.csv`. Die Prüfung ergab 16 Felder in `leads.csv` und 6 Felder in `adressen.csv`.
  Es wurde nichts committet und nichts verschickt.

## Ergebnis
**2 neue, geprüfte Leads (L066–L067): 1× A, 1× B.** Das sind bewusst weniger als 5, weil die übrigen Treffer nicht belegbar waren oder selbst Hausmeisterdienste anbieten (siehe unten).

| ID | Prio | Firma | Ort | Telefon | Grund (kurz) |
|---|---|---|---|---|---|
| L066 | **A** | Schenke Delikatessen GmbH & Co. KG (EDEKA, E-Center und Marktkauf, Biomarkt und trinkgut Schenke) | Gütersloh, Rhedaer Str. 43 | 05241 95130 | Gütersloher Kaufmannsfamilie mit rund 13 Standorten, davon 6 in Gütersloh und 2 in Rheda-Wiedenbrück. Dazu kommt der **neue EDEKA mit 1.500 qm in Spexard (Verler Str. 280)**. Es gibt viele Parkplätze und Müllplätze, alle in wenigen Minuten erreichbar. |
| L067 | B | Ev. Kirchenkreis Gütersloh, Trägergemeinschaft TfK (Kitaverbund) | Gütersloh, Moltkestraße 10 | 05241 23485-133 | Die Geschäftsführung steuert die Bewirtschaftung von 17 Kitas zentral, davon 7 in der Stadt Gütersloh und der Rest in Bielefeld-Süd. Auf der Webseite wird kein eigener Hausmeisterdienst genannt. |

## Top-10 A-Leads gesamt (Stand 02.12.)
1. L026 AVENIA Quartier GmbH (Gütersloh-Avenwedde): 168 neue Wohnungen, Bauabschnitte 2026/27
2. L022 KHW Kommunale Haus und Wohnen GmbH (Rheda-Wiedenbrück): ca. 1.200 Wohnungen
3. **L066 Schenke (neu)**: ca. 13 Märkte, neuer Markt in Spexard
4. L052 Lia Pflege GmbH (Gütersloh): rund 10 Standorte im Kreis
5. L063 Asset Gruppe: eigener Bestand, 28 WE in der Gütersloher Innenstadt
6. L038 Handwerksbau AG: Bestand in Gütersloh und Harsewinkel
7. L001 Gemeinnütziger Bauverein Gütersloh eG
8. L053 Haus und Hof – Haselhorst Immoservice: ca. 1.000 WE
9. L027 M. Böcker Hausverwaltungen GmbH (Herzebrock-Clarholz)
10. L002 SKW Hausverwaltung GmbH (Gütersloh)

## Ausschreibungen
Geprüft wurde die TED-Such-API für den Kreis Gütersloh (DEA42) und Bielefeld (DEA41) mit Veröffentlichungen ab 28.11.2026. Es gab 9 Treffer, darunter **keine passende neue
Ausschreibung**: Hardware, Umfrage, ERP, Abschleppdienst, Müllbehälter-Lieferung, Elektro- und Tischlerarbeiten sowie Spielplatzbau der Zentralen Vergabestelle
Rietberg/Verl/Langenberg (TED 837221-2026, Bauleistung). Der Zuschlag für das LWL-Klinikum (TED 830609-2026) steht schon im Nachtrag vom 30.11.
Deshalb gibt es heute **keinen Nachtrag** in `leads/ausschreibungen.md`. Die Fristen von dort gelten unverändert.

## Geprüft und bewusst NICHT aufgenommen
- **DRK Kreisverband Gütersloh** (21 Kitas): Die Webseite bietet über die DRK Soziale Dienste und Einrichtungen Gütersloh gGmbH
  (DRK-Servicezentrum, Kiebitzstraße) selbst **Hausmeister-, Garten- und Winterdienst auch für externe Eigentümer** an. Er ist also **Wettbewerber**.
- **Caritasverband für den Kreis Gütersloh**: Auf der Webseite steht ein eigener Bereich „Hausmeisterdienste“. Auch er ist Wettbewerber.
- **AWO-Kitas in Rheda-Wiedenbrück** (Herder Straße, Am Emssee, Am Faulbusch), dazu Steinhagen und Harsewinkel: Träger ist laut Stellenanzeigen
  der AWO Bezirksverband OWL e.V. Das ist **derselbe Träger wie L057**. Deshalb kein neuer Lead. Diese Kitas gehören als Zusatz ins Anschreiben an L057.
- **Ev. Versöhnungs-Kirchengemeinde Rheda-Wiedenbrück** (5 Kirchen, Gemeindehaus, 4 Kitas): Ein Impressum war auf angekreuzt.ekvw.de
  nicht abrufbar und es gibt keinen Ansprechpartner. Die Gemeinde ist aber interessant, weil Energie- und Gebäudekosten laut Gemeindebrief ein Hauptposten sind.
  **Vorschlag:** beim nächsten Lauf erneut prüfen oder über das Gemeindebüro (Schulte-Mönting-Str. 6) nachfragen.
- **Ev. Kirchengemeinde Gütersloh** (Königstraße 6): Laut Gemeindebrief baut sie ihren Gebäudebestand bis 2032 ab. Mit L067 (Kitas) ist der Kirchenkreis
  schon abgedeckt. Nicht aufgenommen.
- **Volksbank Delbrück-Rietberg eG**: Sie vermarktet Neubauten mit 12 WE in Gütersloh und 10 WE in Rheda-Wiedenbrück (Baujahr 2027), nennt aber keinen Bauträger. Nicht belegbar.
- **Neubau mit 9 Apartments am Neupförtner Wall (Wiedenbrück, Bezug 10/2027) und 8 WE in Rheda**: Vermarkter ist Geno immobilien. Das ist **Konzern L003**,
  dort als Hinweis nutzen.
- **G-eins (Geno/G-eins Bauträger, Gütersloh)**: Die Webseite war nicht erreichbar und die Firma gehört vermutlich zum Geno-Umfeld (L003). Nicht aufgenommen.
- **Klußmeier GmbH, Wiba Wixmerten, Schlüpmann Baukultur** (Bauträger Gütersloh): Es gibt keine erreichbare Webseite oder keine aktuellen Projekte mit Wohnungseigentum. Nicht aufgenommen.
- **REWE-Märkte Gütersloh** (Berliner Str. 133, Osnabrücker Landstr. 1): Die Betreiberangaben widersprechen sich (Jandreoski oHG bzw. Bojkow oHG),
  und die Marktseiten sind gegen Abruf geschützt. Nicht aufgenommen.
- **Ärztehäuser, Gewerbeparks, Einkaufszentren** (Gütersloh, Rheda, Verl): Wieder ließ sich kein Eigentümer und keine Betreibergesellschaft mit eigener Webseite belegen.
  Es gibt nur Maklerexposés. Diese Quelle ist für die Region erschöpft.

## Hinweise
- **L066 Schenke:** Große Supermarktparkplätze brauchen beim Winterdienst unter Umständen Räumtechnik und Einsatzbereitschaft vor 7 Uhr. Deshalb im Brief
  mit **kleineren Flächen** einsteigen: Biomarkt und trinkgut an der Carl-Bertelsmann-Straße, Eingänge, Müllplätze, Grünflächen und Objektkontrolle. Ob die Märkte
  Eigentum oder gemietet sind, ist nicht öffentlich. Das im Anruf klären. Bielefeld und Schloß Holte-Stukenbrock erst später, Kern sind die 6 Standorte in Gütersloh.
- **L067 TfK:** Die Gebäude gehören möglicherweise den einzelnen Kirchengemeinden, Bauangelegenheiten laufen evtl. über das Ev. Kreiskirchenamt.
  Im Anruf klären, wer beauftragt. Laut Meldung vom 22.12.2025 sind die Kinderzahlen in Bielefeld rückläufig. Deshalb mit den Gütersloher Kitas anfangen.
  Personenbezogene E-Mail-Adressen von der Webseite habe ich bewusst nicht übernommen, nur Brief oder Telefon.
- Bei allen Leads gilt: **keine Werbe-E-Mail (§ 7 UWG)**, nur Brief, Telefon oder Besuch.

## Empfehlung für den `akquise-texter`
1. **Schenke (L066):** Brief an die Familie Schenke bzw. die Geschäftsführung. Aufhänger ist der neue Markt in Spexard: „Ihr neuer Markt in Spexard, wir sind
   aus Gütersloh in wenigen Minuten da.“ Angebot: Winterdienst an Eingängen und Wegen vor Ladenöffnung mit Einsatzprotokoll, Müllplatzpflege, Grünflächen
   und Objektkontrolle mit Fotoprotokoll. Ein Standort als Pilot. Ton: Gütersloher Familienbetrieb an Gütersloher Familienbetrieb.
2. **TfK (L067):** Brief an die Geschäftsführung des Kitaverbunds. Botschaft: „Sichere Wege für Kinder und Eltern ab 7 Uhr.“ Winterdienst vor Kita-Öffnung,
   Laub, Außengelände, kleine Reparaturen und ein fester Ansprechpartner für alle Gütersloher Kitas. Pilot mit 1 bis 2 Kitas.
3. **L057 AWO:** Den Brief um die AWO-Kitas in Rheda-Wiedenbrück ergänzen (gleicher Träger).
4. Beide neuen Briefe erst nach den offenen Briefen einreihen. L066 darf wegen der Wintersaison vorgezogen werden.

## Fragen an den Inhaber
- **Schenke (L066):** Können wir Winterdienst auf großen Supermarktparkplätzen leisten (Technik, Uhrzeit)? Oder sollen wir nur Eingänge, Wege, Müllplätze und Grün anbieten?
- **DRK und Caritas** bieten selbst Hausmeisterdienste an. Sollen wir sie als Wettbewerber beobachten?
- Verzeichnisse, Ärztehäuser und Bauträger sind für das Kerngebiet weitgehend erschöpft. Vorschlag: den Takt auf **1 Lauf pro Woche** senken und
  stattdessen die bestehenden A-Leads telefonisch nachfassen.
- Weiterhin offen: Umkreis im Profil, Nachweise für Ausschreibungen (Betriebshaftpflicht, Gewerbeanmeldung, Referenzen).
