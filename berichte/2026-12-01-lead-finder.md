# Bericht lead-finder – 01.12.2026 (Tageslauf, gedrosselt)

## Was wurde gemacht
- Vorher gelesen: `CLAUDE.md`, `firma/profil.md`, `leads/leads.csv` (L001–L062, E001–E015), `leads/adressen.csv`,
  `leads/ausschreibungen.md` und die Berichte vom 24.11. bis 30.11. mit den Listen „bewusst nicht aufgenommen“.
- Vorgabe aus dem Wochenplan: **höchstens 5 neue Leads, nur Priorität A oder B**, weil noch 62 Briefe unversendet sind.
- Schwerpunkt: Hausverwaltungen, WEG-Verwalter und private Wohnungsunternehmen im Kerngebiet (Gütersloh,
  Rheda-Wiedenbrück, Verl, Rietberg, Harsewinkel, Herzebrock-Clarholz, Langenberg).
- Quellen: Gelbe Seiten (Suchen nach Hausverwaltung, WEG-, Miet-, Grundstücks- und Immobilienverwaltung sowie
  Wohnungsunternehmen je Ort), golocal, Websuche nach PLZ und Ort. **Jeder Lead wurde danach im Impressum bzw. auf
  der eigenen Webseite geprüft.** Abrufdatum ist überall der 01.12.2026.
- Abgleich gegen den Bestand nach Name, Anschrift, Webseite und Konzern. Es gibt keine Duplikate.
- Status ist überall `neu`. Anschriften stehen in `leads/adressen.csv`. Es wurde nichts committet und nichts verschickt.

## Ergebnis
- **3 neue, geprüfte Leads (L063–L065): 1× A, 2× B.** Bewusst weniger als 5, denn mehr belastbare Treffer
  gab es heute nicht. Die Verzeichnisse für das Kerngebiet sind inzwischen fast vollständig abgearbeitet.
- `leads/leads.csv` hat jetzt durchgehend 16 Felder (auch L047 ist inzwischen korrigiert). `leads/adressen.csv` hat 6 Felder.

| ID | Prio | Firma | Ort | Telefon | Grund (kurz) |
|---|---|---|---|---|---|
| L063 | **A** | Asset Gruppe (Asset Immobilien GmbH & Co. KG / Asset Immobilienverwaltungsgesellschaft mbH) | Rheda-Wiedenbrück, Objekt in Gütersloh | 05242 931070 | Eigentümergeführt, erwirbt, entwickelt und **verwaltet selbst** seit 2001. Ihr Haus Kökerstraße 6–8 in der Gütersloher Innenstadt hat 28 Wohnungen plus Gewerbe (Callwey Award 2025). |
| L064 | B | Trialog Makler Gruppe GmbH (Trialog Hausverwaltung) | Gütersloh + Zweigstelle Harsewinkel | 05241 9642400 | Junge WEG- und Mietverwaltung, übernimmt aktiv Verwalterwechsel zum Jahresende und Neubau-Inbetriebnahmen. Braucht Dienstleister vor Ort. |
| L065 | B | StadtBlick Hausverwaltung | Gütersloh | 05241 2338631 | Kleine WEG- und Mietverwaltung für GT, Verl, Herzebrock, Rheda, Harsewinkel und Rietberg. Auf der Webseite ist kein Hausmeister-Partner genannt. |

## Top-10 A-Leads gesamt (Stand 01.12.)
1. L026 AVENIA Quartier GmbH (Gütersloh-Avenwedde): 168 neue Wohnungen
2. L022 KHW Kommunale Haus und Wohnen GmbH (Rheda-Wiedenbrück): ca. 1.200 Wohnungen
3. L052 Lia Pflege GmbH (Gütersloh): rund 10 Standorte im Kreis
4. **L063 Asset Gruppe (neu)**: eigener Bestand, 28 WE in der Gütersloher Innenstadt
5. L038 Handwerksbau AG: Bestand in Gütersloh und Harsewinkel
6. L001 Gemeinnütziger Bauverein Gütersloh eG
7. L053 Haus und Hof – Haselhorst Immoservice: ca. 1.000 WE
8. L027 M. Böcker Hausverwaltungen GmbH (Herzebrock-Clarholz)
9. L002 SKW Hausverwaltung GmbH (Gütersloh)
10. L003 Geno immobilien / immoEINS (Gütersloh)

## Ausschreibungen
TED-Such-API für den Kreis Gütersloh (DEA42) und Bielefeld (DEA41), Veröffentlichungen ab 27.11.2026: **Es gibt keine
neue passende Ausschreibung.** Neu ist nur eine Möbel-Ausschreibung der Zentralen Vergabestelle Rietberg/Verl/
Langenberg (TED 825355-2026, Frist 14.12.2026), die passt nicht. Diese Vergabestelle steht schon in
`leads/ausschreibungen.md`, deshalb gibt es dort heute keinen Nachtrag. Die Fristen aus den früheren Nachträgen gelten unverändert.

## Geprüft und bewusst NICHT aufgenommen
- **Immobilien Wortmann** (Gütersloh, Dürerweg 223): WEG- und Mietverwaltung, bietet aber laut den Ortsseiten selbst
  einen **Hausmeisterservice** an (Außenanlagen, Kleinreparaturen). Damit ist sie teils Wettbewerber. Allenfalls später
  als Partner für Spitzenlasten anfragen.
- **BauTeam Lang / Haus- & Immobilienverwaltung Lang** (Rietberg, Rathausstraße 32): Die Domain
  hausverwaltung-rietberg.de leitet auf eine fremde Weiterleitungsseite um, bauteam-lang.de zeigt eine Glücksspielseite.
  Es gibt also **kein gültiges Impressum**. Ich habe die Seiten nicht weiter geöffnet. Interessant wäre die Firma trotzdem
  (Bauträger plus WEG-Verwaltung in Rietberg). **Vorschlag: telefonisch prüfen (05244 9609050 laut Websuche).**
- **HKM Wohnungsunternehmen GmbH & Co. KG** (Rietberg, Haselhorststr. 50): Bauträger, z. B. 6 Eigentumswohnungen am
  Pulverdamm 63. Es gibt keine eigene Webseite und kein Impressum, nur Portale. Nicht aufgenommen.
- **A.S. Immobilien Service GmbH** (Rheda, Marienstr. 6), **Bruns Immobilien GmbH & Co. KG** (Rheda, Nickelstr. 21),
  **Verwaltungsbüro Lawrenz** (GT, Kampstr. 2), **Dieter Muschalla** (GT), **Aldejohann Immobilien Verwaltung** und
  **Rodejohann** (Rietberg), **ALMA GmbH**, **Begalle Service GmbH**, **Hausverwaltung Pilhofer** (Verl): Zu diesen gibt es
  nur Verzeichniseinträge, aber keine eigene Webseite und kein Impressum.
- **Grauthoff Grundstücke GmbH** (Rietberg): Hält vermutlich eigenen Wohnbestand, aber das ist nicht öffentlich belegt
  und es gibt keine Webseite.
- **HBSVoss** (Beckum-Neubeckum) und **Weissleder Immobilien** (Kreis Unna) liegen außerhalb des Kerngebiets.
  **Altmeyer**, **G&W Immobilien**, **Korf** und **Pohlmann & Partner** sind nur Makler, eine Verwaltung ist nicht belegt.
- **BleckmannSchulze Gruppe**: Das ist ein Personalvermittler, der für einen ungenannten Kunden in Rietberg einen
  Objektverwalter sucht. Kein Lead.
- **Gütersloher Maklerverein e.V.** (laut Mietspiegel Rietberg 2026 im Arbeitskreis): Das ist ein Multiplikator,
  kein A- oder B-Lead.

## Hinweise
- **L063 Asset:** Wie groß der Bestand ist, steht nicht auf der Webseite. Im Brief konkret die Kökerstraße 6–8
  nennen und fragen, welche weiteren Objekte im Kreis liegen. Rheda liegt im Umland-Tarif (10–25 km), die Kökerstraße
  in Gütersloh im Stadttarif.
- **L064 Trialog:** Die Firma ist vor allem Versicherungs- und Finanzmakler, die Hausverwaltung ist ein neuerer Zweig.
  Gerade deshalb fehlen wohl noch feste Dienstleister. Ansprechen sollte man den Bereich Hausverwaltung.
- **L065 StadtBlick:** Im Impressum steht als Inhaber nur der Nachname „Böttger“. Auf der Startseite ist „L. Böttger“
  als zertifizierte Immobilienverwalterin genannt. Im Brief bitte nur die Angaben aus dem Impressum verwenden.
- Bei allen Leads gilt: **keine Werbe-E-Mail (§ 7 UWG)**. Nur Brief, Telefon oder Besuch.

## Empfehlung für den `akquise-texter`
1. **Asset (L063):** Brief an die Geschäftsführung mit Bezug auf die Kökerstraße 6–8. Botschaft: „Ihr Haus mitten in
   Gütersloh, wir sind in wenigen Minuten da“. Treppenhaus, Winterdienst vor Ladenöffnung, Müllplatz und Objektkontrolle
   mit Fotoprotokoll. Dieses Haus als Pilotobjekt anbieten.
2. **Trialog (L064):** Kurzer Brief mit Anknüpfung an ihre Fallbeispiele (Verwalterwechsel, Neubau-Inbetriebnahme).
   Angebot: „Wir sind Ihre Augen vor Ort ab Tag 1 der Übernahme“, Kontrolle mit Fotoprotokoll inklusive.
3. **StadtBlick (L065):** Brief: Ein Ansprechpartner für alle WEGs von Gütersloh bis Rietberg, Reaktion in 24 Stunden,
   Inhaber persönlich.
4. Die neuen Briefe erst einreihen, wenn die 62 offenen Briefe abgearbeitet sind. L063 darf dabei vorgezogen werden.

## Fragen an den Inhaber
- Sollen wir bei **BauTeam Lang (Rietberg)** anrufen? Die Webseiten sind gekapert, aber die Firma könnte ein guter
  B-Lead sein (Bauträger plus WEG-Verwaltung).
- Soll **Immobilien Wortmann** als Wettbewerber beobachtet oder als möglicher Partner für Spitzenlasten angefragt werden?
- Weiterhin offen: Umkreis im Profil, Nachweise für Ausschreibungen (Betriebshaftpflicht, Gewerbeanmeldung, Referenzen).
