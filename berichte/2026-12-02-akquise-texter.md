# Bericht akquise-texter – 02.12.2026 (Mittwoch)

## Was wurde gemacht
- Gelesen: `CLAUDE.md`, `firma/profil.md` (neu: Anfahrtskosten in Kundentexten nie nennen), `portal/app/vertrieb/preisliste.json` (Stand 01.12.2026),
  `leads/leads.csv`, `leads/adressen.csv`, `berichte/2026-12-02-lead-finder.md`, `berichte/2026-11-30-qualitaets-pruefer.md` (Regeln), Muster L057 und L063.
- Standortseite schenke.de geprüft (02.12.2026): EDEKA Schenke Verler Str. 280, 33332 Gütersloh-Spexard ist gelistet. Die Angabe „1.500 qm“ ließ sich dort nicht bestätigen und steht deshalb nicht im Brief.
- **2 neue Briefe** mit LinkedIn-Text und Nachfass (Tag 7 Anruf, Tag 14 Postkarte „Winter“, Tag 30 „Laub/Frühjahr“):
  - `akquise/briefe/L066-schenke.md`: an Herrn Reiner Schenke (Geschäftsführung). Aufhänger ist der neue EDEKA in Spexard. Angeboten werden nur Winterdienst an Eingängen und Wegen mit Einsatzprotokoll, Müllplätze, Grünflächen, Kleinreparaturen und die Objektkontrolle mit Fotoprotokoll. Die einzige Preisangabe ist 27 € netto zzgl. 19 % MwSt. **Kein Großflächen-Winterdienst für Parkplätze, keine Uhrzeiten.** Pilot: ein Markt.
  - `akquise/briefe/L067-tfk-kitaverbund.md`: an Frau Rena Sokolski (Geschäftsführung TfK), sachlich und ohne Preis. Inhalt: Winterdienst/Verkehrssicherung an Zugängen, Außenanlagen, Kleinreparaturen und Sichtkontrolle. Pilot mit 1–2 Gütersloher Kitas. Der Brief bittet um einen Hinweis, falls die Kirchengemeinden beauftragen. Keine Uhrzeit, Bielefelder Kitas werden nicht angesprochen.
- **L057 AWO ergänzt** um einen Satz: „Gern unterstütze ich nach Absprache auch die AWO-Kitas in Rheda-Wiedenbrück, die bei uns in der Nähe liegen.“ Der Brief passt weiter auf eine Seite. Im Kopf steht ein Vermerk dazu. In der Anrufliste Nr. 54 und in leads.csv ist eine Zusatzfrage zu den Kitas eingetragen.
- **E-Mail-Entwürfe** `akquise/emails/L066-schenke.md` und `L067-tfk-kitaverbund.md`: Fassung A gilt nach einer Einwilligung im Telefonat und enthält einen Abmeldehinweis, Fassung B gilt nach einer Antwort auf den Brief. Dazu der Hinweis auf § 7 UWG und `status: entwurf`. Für L067 gibt es in leads.csv keine E-Mail-Adresse, deshalb wird nur die im Telefonat bzw. in der Antwort genannte Adresse verwendet.
- Einheitlich: „Sichtkontrolle bei jedem Einsatz inklusive“, „Auffälligkeiten melde ich Ihnen direkt“, Reaktion innerhalb von 24 Stunden, Mo–Sa 7–20 Uhr. Keine Anfahrt, keine Referenzen, keine Kapazitätsversprechen.
- `akquise/anrufliste.md`: neuer Abschnitt „Ergänzung 02.12.2026“ mit Nr. 66 und 67 (Tag 7). In Nr. 31 (L032) wurde „mit kurzer Anfahrt“ durch „aus der Nachbarschaft“ ersetzt, damit das Wort Anfahrt in Kundengesprächen nicht vorkommt.
- `leads/leads.csv`: L066 und L067 stehen auf `entwurf_fertig` und haben einen `naechster_schritt` ohne Semikolon. L057 hat einen ergänzten `naechster_schritt`. Alle Zeilen haben 16 Felder.
- PDF:
  - `brief_pdf.py L066 L067 L057`: 3 Briefe, kein ZU LANG, keine Platzhalter.
  - `akquise/briefe/pdf/neue-briefe-2026-12-02.pdf` enthält L066 und L067.
  - `alle-briefe.pdf` wurde neu erzeugt und enthält 67 Briefe, kein ZU LANG.
- `werkzeuge/preise.py --pruefen`: Die Preise stimmen überein. Es wurde nichts versendet und nichts committet.

## Zur Freigabe
- Briefe L066 und L067 (`akquise/briefe/pdf/neue-briefe-2026-12-02.pdf`). L066 darf wegen der Wintersaison vor die offenen Etappen.
- L057 mit dem Kita-Satz (`akquise/briefe/pdf/L057-awo-seniorenzentren.pdf`). Wie bisher gilt: erst den Anruf machen, dann den Empfänger anpassen.
- E-Mail-Vorlagen L066 und L067: nur verwenden, wenn die Voraussetzung erfüllt ist.

## Anrufliste heute (Mi 02.12.)
In der Anrufliste sind noch keine Ergebnisse von Mo und Di eingetragen. Laut Wochenplan stehen heute die Pflegehäuser an. Am besten vormittags anrufen, nicht zu den Mahlzeiten.

| # | ID | Firma | Telefon | Aufhänger |
|---|---|---|---|---|
| 1 | L057 (B) | AWO Seniorenzentrum Rosenhöhe, Bielefeld | 0521 4476-0 (sonst Frieda-Nadig-Haus 05205 16-0) | Wer ist für Winterdienst und Außenanlagen zuständig, das Haus oder der Bezirksverband? Und wer ist es für die AWO-Kitas in Rheda-Wiedenbrück? |
| 2 | L060 (B) | ArteCare Harsewinkler Höfe | 05247 40440 (Birgit Vogelsang) | Wer kümmert sich um Winterdienst, Müllplatz und Grünflächen, Sie vor Ort oder die ArteCare-Zentrale? |
| 3 | L036 (C) | compassio Seniorenresidenz Verl | 05246 9060-200 | Nur falls Di nicht erreicht: die Zuständigkeit klären. Der Brief geht heute in Etappe 2 raus. |
| 4 | L062 (C) | VKA St. Josef Herzebrock-Clarholz | 05245 8418-0 | Nicht als Ersatz für Ihre VKA Service gGmbH, sondern nach Absprache als Ergänzung bei Schnee und Laub: Wer entscheidet das? |
| 5 | L009 (A) | Hausverwaltung Santak, Rheda-Wiedenbrück | 05242 404641 | 2. bzw. 3. Versuch, falls noch nicht erreicht: Objekte in Rheda und Gütersloh, fester Ansprechpartner, Reaktion innerhalb von 24 h |

Reserve: L051 Imran 05242 44754 und L017 HVG 05242 57248, falls Di nicht erreicht. L066 und L067 werden erst nach dem Briefversand angerufen (Tag 7).

## Fragen an den Inhaber
1. **L066 Schenke:** Können wir Winterdienst auf großen Supermarktparkplätzen leisten (Technik, frühe Einsätze)? Bis zur Antwort bieten wir nur Eingänge und Wege an.
2. **L067 TfK:** Bitte im Anruf klären, wer beauftragt (Trägergemeinschaft, Kirchengemeinde oder Kreiskirchenamt).
3. **L057:** Passt der Kita-Satz? Er ist nur „nach Absprache“ formuliert. Kapazität im Profil ist weiter `[OFFEN]`.
4. Weiter offen: Anrufergebnisse von Mo und Di sowie das Versanddatum von Etappe 1 (sonst kein Status `angeschrieben`). Außerdem Einsatzgebiet/Umkreis und Betriebshaftpflicht.
