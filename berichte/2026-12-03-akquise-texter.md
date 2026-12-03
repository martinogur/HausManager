# Akquise-Texter – 03.12.2026 (Nachfass Briefaktion 25.11.)

## Was wurde gemacht
1. **Neue Anrufliste** `akquise/nachfass-briefaktion-2511.md` mit allen 79 Empfängern der Briefaktion. Briefe am 25.11. beauftragt, also Tag 7 ab ca. 02.12., alle Zeilen sind fällig.
   - Block 1: 11 A-Leads. Block 2: 14 größere Verwaltungen und übrige Leads. Block 3: 7 neue Empfänger mit heute ergänzter Nummer. Block 4: 47 Empfänger ohne Nummer.
   - Jede Zeile enthält Firma, Ort, Telefon, Aufhänger (Probereinigung, Anfrage bis 31.01.2027) und ein Feld für das Ergebnis.
   - S2 Immobilien, T. Knoop (L019) und Dari (L010) sind nicht aufgenommen. Sie standen auch nicht in der CSV.
   - Am Ende steht die **Nachhalte-Liste** mit nächstem Schritt und Termin: TMG Immobilien, E014 Spenge, Stadt Bielefeld (E010), Fedder und Zünkler (E001), Seibel365 (E009).
2. **Telefonleitfaden Version 3**, neuer Abschnitt „Nachfass zur Briefaktion“: Einstieg, drei Einwände („Brief nicht gesehen“, „haben schon jemanden“, „Wo ist der Haken / was kostet es danach?“), Abschluss mit Probereinigung oder Besichtigung. Neue Preisbeträge sind nicht hinzugekommen, `preise.py --pruefen` meldet „Preise stimmen überein“.
3. **7 Telefonnummern** in `akquise/briefaktion-2511.csv` ergänzt. Sie stammen alle aus dem Impressum der Firma, abgerufen am 03.12.2026, mit URL in der neuen letzten Spalte `quelle_telefon`. Sonst ist die Spaltenstruktur unverändert, Trennzeichen `;`.
   - Hausverwaltung Claudia Krüger (Versmold), Heinisch (Bielefeld-Süd), VERWA, BHV (Marietta Rose GmbH), Dirk Wittler (alle Bielefeld), Jennifer Raulf (Bad Rothenfelde), immoTEC CASA (die Seite leitet auf immoEINS / Geno immobilien GmbH um).
   - Telefonbuchnummern ohne Bestätigung im Impressum habe ich bewusst nicht übernommen. Bei Treffern unter gleichem Namen mit anderem Sitz (z. B. Tewes, Krebs, Fenger, Krause) war es eine andere Firma, sie wurden verworfen.

Nichts versendet, keine E-Mails, nichts committet.

## Anrufliste heute (Top 5)
| # | Firma | Telefon | Aufhänger |
|---|---|---|---|
| 1 | Hausverwaltung Santak, Rheda-Wiedenbrück (L009) | 05242 404641 | Objekte in Rheda, Gütersloh und Rietberg liegen in unserem Gebiet, kostenlose Probereinigung eines Treppenhauses. Bewertungen nicht ansprechen. |
| 2 | Gemeinnütziger Bauverein Gütersloh eG (L001) | 05241 9037-0 | Probereinigung in einer Anlage nach Wahl, als Ergänzung zu den eigenen Leuten |
| 3 | SKW Hausverwaltung GmbH, Gütersloh (L002) | 05241 5046250 | Erst mit der Probereinigung kennenlernen, dann über eine Rahmenvereinbarung sprechen |
| 4 | GENO Hausverwaltung / immoEINS, Gütersloh (L003) | 05241 23488-0 | Probereinigung in einer WEG-Anlage, als Nachweis für Beirat und Eigentümer. Klären, ob auch immoTEC CASA dazugehört (nur 1 Probereinigung). |
| 5 | HVG Oesterhelweg, Gütersloh (L006) | 05241 5352-0 | WEG-, Miet- und Gewerbeobjekte aus einer Hand, Start mit kostenloser Probereinigung |

## Braucht Freigabe / Entscheidung des Inhabers
- Den Abschnitt „Nachfass zur Briefaktion“ im Telefonleitfaden prüfen.
- L018 (E+S Immobilien) nur nach Okay zur Kooperation anrufen.

## Fragen an den Inhaber
1. Ist „LEG Management GmbH, Kundencenter Gütersloh“ dieselbe Firma wie E005 (LEG, Dienstleister nur über Youtilly)? Ist „Michael Kuhlmann Immobilienverwaltung, Bielefeld“ dieselbe wie L030? Bis zur Klärung bitte nicht doppelt anrufen.
2. immoTEC CASA gehört offenbar inzwischen zu immoEINS (Geno immobilien GmbH, vgl. L003). Gilt hier eine Probereinigung für die ganze Gruppe? So ist es im Leitfaden vorgesehen.
3. Bei der TMG-Einwilligung fehlen in `leads/email-erlaubt.md` noch Datum, Kanal und Zweck. Bitte nachtragen, ohne Personendaten.
4. Sollen die Randorte (Versmold, Werther, Bad Rothenfelde) mitangerufen werden, oder nur, wenn sich dort Termine bündeln lassen?
5. Wie lange dauert eine Probereinigung bzw. Besichtigung? Im Leitfaden steht noch [OFFEN].
