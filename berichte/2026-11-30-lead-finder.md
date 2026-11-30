# Bericht lead-finder – 30.11.2026 (Tageslauf)

## Was wurde gemacht
- Vorher gelesen: `CLAUDE.md`, `firma/profil.md`, `leads/leads.csv` (L001–L051, E001–E015), `leads/adressen.csv`,
  die Berichte vom 24., 25. und 28.11. (inkl. der Listen „bewusst nicht aufgenommen“) und `leads/ausschreibungen.md`.
  Jeder neue Lead wurde nach Name, Anschrift, Webseite und Konzern bzw. Träger gegen die Liste geprüft.
  Es gibt keine Duplikate, auch keine bekannte Firma unter neuem Namen (siehe immoTEC CASA unten).
- Schwerpunkt waren Bielefeld-Süd (Brackwede, Senne, Sennestadt, Quelle/Ummeln), Harsewinkel, Herzebrock-Clarholz,
  Schloß Holte-Stukenbrock, Steinhagen und Werther. Dazu kamen Genossenschaften, Pflegeheime, Seniorenwohnanlagen
  und Arztzentren.
- Quellen: Gelbe Seiten und golocal (Branchen Hausverwaltung/Immobilien), pflegesuche.de, wohnen-im-alter.de und
  die TED-Such-API. **Jeder Lead wurde danach im Impressum bzw. auf der eigenen Webseite geprüft.**
  Abrufdatum ist überall der 30.11.2026.
- Gesammelt wurden nur öffentliche Geschäftsdaten. Personen stehen nur drin, wenn sie im Impressum oder auf der
  Standortseite in ihrer Funktion genannt sind.
- Status ist überall `neu`. Die Anschriften stehen in `leads/adressen.csv`. Es wurde nichts committet und nichts verschickt.

## Ergebnis
- **11 neue, geprüfte Leads (L052–L062): 2× A, 7× B, 2× C**
  - nach Typ: 3 Hausverwaltungen/WEG (Bielefeld-Gellershagen, Brackwede, Senne), 1 städtische Immobilien-
    und Wohnungsbaugesellschaft (Neubau), 7 Pflege- bzw. Seniorenwohn-Betreiber
  - nach Ort: Bielefeld-Süd (3: Brackwede, Senne, Brackwede/Sennestadt), Harsewinkel (2), Gütersloh (2),
    Schloß Holte-Stukenbrock, Werther, Herzebrock-Clarholz (je 1), Bielefeld-Gellershagen (1)
- **Ausschreibungen:** Es gibt keine neue offene Ausschreibung, die passt. Neu ist eine Zuschlagsmeldung:
  Die Reinigung des LWL-Klinikums Gütersloh ging an Piepenbrock (E004). Außerdem gibt es eine
  Planungsausschreibung für das Neubauquartier grünEck (daraus wurde Lead L056).
  Details stehen in `leads/ausschreibungen.md`, Abschnitt „Nachtrag 30.11.2026“.

## Neue Leads nach Priorität
| ID | Prio | Firma | Ort | Telefon | Grund (kurz) |
|---|---|---|---|---|---|
| L052 | **A** | Lia Pflege GmbH | Gütersloh (Sitz), Häuser u. a. in Herzebrock-Clarholz, SHS, Rietberg, Langenberg, Rheda, Bielefeld-Ummeln | 05241 7038550 | Gütersloher Firma mit rund 10 Pflege-WGs und Heimen, fast alle in unserem Kerngebiet. Wir wären ein Ansprechpartner für alle Standorte. |
| L053 | **A** | Haus und Hof – Haselhorst Immoservice | Bielefeld-Gellershagen | 0521 5237283 | Inhabergeführt, ca. 1.000 WE und 150 Objekte. Auf der Partnerseite ist kein Hausmeisterdienst genannt. |
| L054 | B | Agopark Verwaltungs- und Betriebsgesellschaft mbH | Bielefeld-Brackwede | 0521 2383650 | Familiengeführte WEG- und Mietverwaltung (über 25 Jahre), wirbt mit festen Ansprechpartnern. |
| L055 | B | Jäkel Immobilien e.K. | Bielefeld-Senne + Halle | 0521 93846974 | Makler und WEG-/Mietverwalter, aktiv in Gütersloh, Steinhagen und Werther. |
| L056 | B | conceptGT GmbH & Co. KG | Gütersloh | 05241 822903 | Stadt-Tochter mit Immobilienmanagement. Neubau grünEck mit bis zu 79 Wohnungen in Planung. |
| L057 | B | AWO OWL – Seniorenzentren Rosenhöhe + Frieda-Nadig-Haus | Brackwede + Sennestadt | 0521 4476-0 / 05205 16-0 | 2 große Häuser (133 und 113 Plätze) mit Parkanlagen und Teich bzw. See. |
| L058 | B | Caritas Seniorenheime – Haus St. Hildegard | Harsewinkel | 05247 9247-0 | Ca. 89 Plätze plus Tagespflege, der Träger sitzt in Warendorf. |
| L059 | B | CWW Paderborn – Seniorencentrum St. Johannes | Schloß Holte-Stukenbrock | 05207 917335 | Ca. 119 Bewohner, mehrere Gebäude, der Träger sitzt in Paderborn. |
| L060 | B | ArteCare – Pflegezentrum Harsewinkler Höfe | Harsewinkel | 05247 40440 | 49 Service-Wohnungen, Pflege-WGs und Tagespflege. Der Betreiber sitzt in Niedersachsen. |
| L061 | C | Ev. Altenheim St. Jacobistift (GSF, Diakonie) | Werther | 05203 901-0 | 57 Plätze, die Verwaltung sitzt in Berlin. Unser erster Lead in Werther. |
| L062 | C | VKA – St. Josef Herzebrock-Clarholz | Herzebrock-Clarholz | 05245 8418-0 | 6 Häuser im Kreis, aber mit eigener VKA Service gGmbH. Daher nur Ergänzung. |

## Top-10 A-Leads gesamt (alle Läufe, Stand 30.11.)
1. L026 AVENIA Quartier GmbH (Gütersloh-Avenwedde): 168 neue Wohnungen
2. L022 KHW Kommunale Haus und Wohnen GmbH (Rheda-Wiedenbrück): ca. 1.200 Wohnungen
3. **L052 Lia Pflege GmbH (neu)**: rund 10 Standorte im Kreis Gütersloh und in Bielefeld-Ummeln, Sitz in Gütersloh
4. L038 Handwerksbau AG: Bestand in Gütersloh und Harsewinkel
5. L001 Gemeinnütziger Bauverein Gütersloh eG
6. **L053 Haus und Hof – Haselhorst Immoservice (neu)**: ca. 1.000 WE und 150 Objekte
7. L027 M. Böcker Hausverwaltungen GmbH (Herzebrock-Clarholz)
8. L002 SKW Hausverwaltung GmbH (Gütersloh)
9. L003 Geno immobilien / immoEINS (Gütersloh/Bielefeld)
10. L005 Golücke GmbH Hausverwaltung (Gütersloh)

## Offene Ausschreibungen mit Fristen
Keine davon passt zu uns. Ich führe sie nur auf, damit klar ist, dass sie geprüft wurden.
- 11.12.2026: Universität Bielefeld, Baureinigung (nein)
- 16.12.2026: Handwerkskammer OWL, Außenanlagen als Bauleistung (nein)
- 18.12.2026: Universität Paderborn, Grünpflege (nein, außerhalb des Umkreises)
- 21.12.2026: BImA, Unterhaltsreinigung (nein). Am selben Tag endet die Frist für Planer bei conceptGT grünEck (nein, aber Lead L056).
- 14.01.2027: Stadt Gütersloh, Sinkkästen (nein)

## Geprüft und bewusst NICHT aufgenommen
- **immoTEC CASA** (Bielefeld, Schloßhofstr. 30): Die Webseite sagt, dass sie seit 01.01.2024 **immoEINS** heißt
  und Zweigniederlassung der Geno immobilien GmbH ist. Das ist also **L003**, kein neuer Lead.
- **compassio Seniorenresidenz Clarholz** (Marienfelder Str. 1, Herzebrock-Clarholz): Sie gehört zur selben Gruppe
  wie **L036** (compassio Verl). Deshalb gibt es keinen neuen Lead. Der Hinweis gehört ins Anschreiben an L036:
  „Wir können Verl und Clarholz gemeinsam betreuen.“
- **Altenzentrum Wiepeldoorn** (SHS, Träger wertkreis Gütersloh gGmbH): Im Impressum wird Werbung ausdrücklich
  untersagt. Außerdem betreibt wertkreis eigene Arbeitsbereiche. Nicht aufgenommen.
- **Seniorenzentrum Breipohls Hof** (Senne): Der Träger ist Bethel bzw. Sarepta, die Quellen widersprechen sich.
  Bethel ist eine große Stiftung mit eigenen Diensten. Nicht aufgenommen.
- **DiakonieVerband Brackwede** (Johann-Heermann-Haus, Ernst-Barlach-Haus Sennestadt mit 99 Plätzen): Es gibt keine
  eigene Webseite und kein Impressum, nur Verzeichnisse. **Vorschlag: telefonisch prüfen (0521 94239116 laut
  Pflegewegweiser NRW), danach nachtragen.** Das wäre ein guter B-Lead.
- **GOLDBECK Property Services**, **Kleiber Hausverwaltung und Hausmeisterservice** und **OWIT/OWIS** (Gruppe GSWG Senne)
  sind Wettbewerber und waren schon früher ausgeschlossen.
- Diese Firmen haben keine erreichbare Webseite und kein Impressum, es gibt nur Verzeichniseinträge:
  **Wend Immobilienverwaltung** (Brackwede, Artur-Ladebeck-Str. 135), **Strauch Hausverwaltung OHG** (Brackwede,
  Hauptstr. 107), **ELLBA Immobilienverwaltung GmbH** (Senne), **Böger Grundstücksverwaltung** (Brackwede),
  **HVW Winkler**, **Wesemann D & M**, **2H Immobilien**, **Petra Müller Hausverwaltung** (Quelle, nur eine
  Platzhalter-Seite), **Alex Immobilien** und **Krause Hausverwaltung** (Steinhagen), **Oekenpöhler** (SHS).
- **Dr. Didier** (Werther): Die Webseite gehört zu einem medizinischen Institut, eine Hausverwaltung ist nicht belegt.
  **Kaldek** (Quelle): Die Webseite ist die einer Rohrreinigungsfirma.
- **SMK Immobilien** und **Lakämper** (SHS), **Junker & Niehues** (Steinhagen), **Farthmann** und **Kus** (Werther):
  Das sind Makler, eine Verwaltung ist nicht belegt.
- **Ärztehäuser:** Beim Ärztehaus Marktplatz 1 in Steinhagen (Neubau 2019) ist der Eigentümer nicht öffentlich.
  In Brackwede (Hauptstr. 90–98) sind die Praxen nur Mieter. Wie in den Läufen davor ließ sich kein
  Eigentümer belegen.
- **Genossenschaften:** In Steinhagen, Werther, Harsewinkel, SHS und Herzebrock-Clarholz habe ich keine eigene
  Wohnungsgenossenschaft gefunden. In Bielefeld-Süd stehen gbb Brackwede (L024) und Sennestadt GmbH (L021) schon
  auf der Liste, GSWG Senne ist Wettbewerber.
- **Neubau Queller Straße 20 (Steinhagen-Amshausen):** Die Wohnungen werden provisionsfrei angeboten, aber der
  Bauträger wird nur auf Portalen genannt. Nicht aufgenommen.

## Hinweise
- **L053 Haselhorst** wurde am 24.11. noch als „außerhalb des Umkreises“ ausgeschlossen. Heute gilt laut Auftrag
  der Umkreis Gütersloh + 30 km, deshalb ist die Firma aufgenommen. Einige der 150 Objekte liegen
  vermutlich in Bielefeld-Nord. Bitte im Erstgespräch nach Objekten im Süden und Westen von Bielefeld fragen.
- **L056 conceptGT** ist ein öffentliches Unternehmen und vergibt nach Vergaberecht. Ein Brief kann uns nur auf
  die Bieterliste bringen. Einen Auftrag ohne Vergabe gibt es dort nicht.
- **L057 AWO**, **L059 CWW** und **L062 VKA** sind große Träger. Gut möglich, dass Einkauf oder Technik zentral
  laufen. Deshalb zuerst anrufen und nach der Zuständigkeit fragen.
- Bei den Pflege-Leads ist meist nur der **Betreiber** bekannt, nicht der Eigentümer des Gebäudes. Die Außenanlagen
  kann trotzdem der Betreiber vergeben. Das bitte im Gespräch klären.
- Bei allen Leads gilt: **keine Werbe-E-Mail (§ 7 UWG)**. Nur Brief, Telefon oder Besuch. Die E-Mail-Adressen
  stammen aus Impressum oder Standortseite und sind nur zur Information eingetragen.
- **Datenfehler, nicht von mir geändert:** Die Zeile **L047** in `leads/leads.csv` hat 17 statt 16 Felder. Im Feld
  `naechster_schritt` steht ein überzähliges `;` vor „keine E-Mail-Adresse“. Das kann den Portal-Import stören.
  Vorschlag: das `;` durch ein Komma ersetzen.

## Empfehlung für den `akquise-texter`
1. **Lia Pflege (L052):** Brief an die Geschäftsführung in Gütersloh. Botschaft: „Ein fester Ansprechpartner für alle
   Ihre Häuser im Kreis – Winterdienst mit Einsatzprotokoll vor Dienstbeginn, Gartenpflege, Kleinreparaturen.“
   Die Standorte (Herzebrock, Schloß Holte, Rietberg, Ummeln) konkret nennen. Als Pilot ein Haus anbieten.
2. **Hausverwaltungen Bielefeld-Süd (L053, L054, L055):** Ein Brief mit Anpassung je Firma. L053: „150 Objekte – wir
   übernehmen Objektkontrolle mit Fotoprotokoll als Ihre Augen vor Ort.“ L054: an „feste Ansprechpartner, kurze Wege“
   anknüpfen. L055: an „Überwachung der Vertragspartner der WEG“ anknüpfen. Danach am Tag 7 anrufen.
3. **Pflegeheime mit Träger außerhalb (L058, L059, L060, L061):** Brief oder Anruf bei der Einrichtungsleitung. Der Text
   sollte die Nähe betonen („Betrieb aus Gütersloh, in 24 h vor Ort“) und den Winterdienst für Wege von Bewohnern
   und Lieferanten. Bei L060 zusätzlich Müllplatz und Service-Wohnungen nennen.
4. **AWO (L057):** Zuerst anrufen und fragen, wer für die Außenanlagen der Häuser Rosenhöhe und Frieda-Nadig-Haus
   zuständig ist. Erst danach einen Brief schreiben.
5. **conceptGT (L056):** Eine kurze Vorstellung für die Bieterliste (Hausmeister, Grünpflege, Winterdienst), dabei auf
   das Projekt grünEck Bezug nehmen. Nur echte Angaben verwenden, Nachweise stehen noch auf `[OFFEN]`.

## Fragen an den Inhaber
- Gehört **Bielefeld-Gellershagen (L053)** noch zum Einsatzgebiet? Der Umkreis im Profil ist weiter `[OFFEN]`.
  Heute habe ich mit 30 km gearbeitet.
- Sollen **Pflegeheime und Seniorenanlagen** eine eigene Zielgruppe werden? Heute sind es 7 Leads. Dafür würde
  sich ein eigenes Brief-Muster lohnen.
- Dürfen wir beim **DiakonieVerband Brackwede** anrufen, um Webseite und Zuständigkeit zu klären? Danach würde
  ich ihn nachtragen.
- Dürfen wir **Piepenbrock (E004)** wegen der Außenanlagen und des Winterdienstes am LWL-Klinikum Gütersloh als
  Subunternehmer ansprechen?
- Weiterhin offen sind die Nachweise für Ausschreibungen: Betriebshaftpflicht, Gewerbeanmeldung und Referenzen.
