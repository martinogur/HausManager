# Preisrechner – Hausmeister Helden

> Grundlage: Preisliste `portal/app/vertrieb/preisliste.json`, Stand 25.11.2026, freigegeben vom Inhaber (siehe `firma/profil.md`, Abschnitt „Preise“,
> und `preiskalkulation.md`). **Alle Preise netto zzgl. 19 % MwSt.**
> Abgerechnet wird nach Aufwand (Treppenhaus/Etage, laufender Meter Gehweg, m² Grünfläche, Abfuhrtermin),
> nicht pro Wohneinheit. Der Hausverwaltung nennen wir daraus einen festen Monatspreis pro Objekt.
> Die Tabellenversion mit Formeln liegt in `preisrechner.csv`. Öffnen in Excel oder LibreOffice:
> Trennzeichen Semikolon, Formeln werden beim Import berechnet. Eingaben stehen in Spalte C, Zeilen 2–17.

## 1. Eingaben (vor Ort messen)
| Eingabe | Werte |
|---|---|
| Treppenhäuser | Anzahl |
| Etagen je Treppenhaus | Anzahl |
| Aufzugkabinen | Anzahl |
| Intervall Treppenhausreinigung | wöchentlich oder 14-täglich |
| Gehweg + Zuwege Winterdienst | lfd. m |
| Rasen / Beete / Hecke | m² / m² / lfd. m |
| Abfuhrtermine und Tonnen-Leerungen | je Monat laut Abfuhrkalender |
| Gebäudekontrolle mit Fotoprotokoll | je Monat – bei jedem Auftrag inklusive (0 €) |
| Bausteine | Treppenhaus / Mülltonnen / Garten / Winterdienst ja oder nein |

## 2. Sätze und Formeln (netto)
| Baustein | Satz | Formel |
|---|---|---|
| Treppenhausreinigung | 12 € je Treppenhaus und Reinigung + 8 € je Etage, Aufzug + 4,45 € | (Treppenhäuser × (12 € + Etagen × 8 €) + Aufzüge × 4,45 €) × Reinigungen pro Monat (wöchentlich 52/12 = 4,33; 14-täglich 26/12 = 2,17) |
| … 14-täglich | + 15 % je Reinigung | Preis je Reinigung × 1,15 |
| Mülltonnen-Service | 6,50 € je Abfuhrtermin + 1,34 € je Leerung, Müllplatz kehren 4,45 €/Woche | Termine × 6,50 € + Leerungen × 1,34 € + 4,45 € × 4,33 |
| Gartenpflege | 13,50 € je Einsatz + Rasen 0,14 €/m²/Mahd, Beet 0,45 €/m², Hecke bis 1,5 m Höhe 1,78 €/m je Schnitt (höher: nach Aufwand 53,50 €/h + 15 € Entsorgung je Schnitt), Laub 0,05 €/m², Grünschnitt 0,11 €/m²/Jahr | Jahressumme / 12 (Annahme: 18 Mähgänge, 7 Beetgänge, 2 Heckenschnitte, 3 Laub-Einsätze). Faustregel 0,30–0,40 € je m² Grünfläche und Monat = **Richtwert, Angebot nach Besichtigung**, kein Festpreis [OFFEN: Inhaber entscheidet] |
| Winterdienst **Standard** (Saison Nov–März) | Bereitstellung 125 € je Objekt und Saison; Streueinsatz (bis 3 cm) 25 €, Räumen + Streuen (bis 15 cm) 53 € je Einsatz bis 25 m, je weiterer Meter +0,50 € bzw. +1,20 €; über 15 cm 53,50 €/h | 125 € + Einsätze laut Einsatzprotokoll; Streueinsatz = 25 € + max(0; Meter − 25) × 0,50 €, Räumeinsatz = 53 € + max(0; Meter − 25) × 1,20 € |
| Winterdienst **Option Saisonpauschale** | 220 € Grundpauschale je Objekt + 9,50 € je lfd. Meter, alle Einsätze inkl. Streugut und Einsatzprotokoll | Saison = 220 € + Meter × 9,50 €; zahlbar in 5 Raten (Nov–März) oder verteilt auf 12 Monate |
| Winterdienst Einzeleinsatz ohne Vertrag | 43,50 € | je Einsatz |
| Gebäudekontrolle mit Fotoprotokoll bei jedem Auftrag (z. B. Treppenhaus, Winterdienst, Garten, Mülltonnen, Reparaturen) | inklusive | 0 € |
| Nur Kontrolle ohne weiteren Auftrag | 27 € netto pauschal (32,13 € inkl. MwSt.) | je Kontrolle |
| Kleinreparaturen / Sonderarbeiten | 53,50 €/h, je angefangene 15 Min. 13,50 €, mindestens 30 Min. (27 €) | nach Aufwand, **immer getrennt von der Pauschale** (meist nicht auf Mieter umlegbar) |
| Anfahrt | Standard: keine – nur nach Absprache, wenn der Inhaber es im Einzelfall ansagt (Entscheidung 01.12.2026; interne Sätze in `preisliste.json`) | 0 € |
| USt. | 19 % | Netto × 0,19 |

Die Beispielpreise sind Richtwerte. Den Festpreis legt der Inhaber nach der kostenlosen Besichtigung fest.

## 3. Beispielrechnung: Mehrfamilienhaus (6 WE), 1 Treppenhaus mit 3 Etagen, wöchentliche Reinigung, alle Bausteine

Objektdaten wie in `preiskalkulation.md` (Beispiel „MFH 6 WE“): 25 m Gehweg, 150 m² Rasen, 20 m² Beete,
15 m Hecke, 6 Abfuhrtermine und 9 Leerungen pro Monat, 1 Gebäudekontrolle mit Fotoprotokoll pro Monat (inklusive).

| Position | Rechnung | Monat netto |
|---|---|---|
| Treppenhausreinigung wöchentlich | (12 € + 3 × 8 €) × 52/12 | 156,00 € |
| Mülltonnen-Service inkl. Müllplatz | 6 × 6,50 € + 9 × 1,34 € + 4,45 € × 52/12 | 70,34 € |
| Gartenpflege | 822,10 € Jahrespreis / 12 | 68,51 € |
| Gebäudekontrolle mit Fotoprotokoll | bei jedem Auftrag inklusive | 0,00 € |
| **Monatspauschale ganzjährig netto** | | **294,85 €** |

**Winterdienst (eigener Saisonvertrag)**

Standard (25 m): Bereitstellung 125,00 € je Saison, dazu je Streueinsatz 25,00 € und je Räumeinsatz 53,00 € netto,
abgerechnet laut Einsatzprotokoll. Die Saisonsumme hängt vom Winter ab und ist deshalb nicht in der Monatspauschale enthalten.

Option Saisonpauschale (alle Einsätze inklusive):

| Position | Rechnung | Betrag netto |
|---|---|---|
| Saisonpreis 01.11.–31.03. | 220 € + 25 m × 9,50 € | 457,50 € |
| als 5 Monatsraten (Nov–März) | 457,50 € / 5 | 91,50 € / Monat |
| alternativ verteilt auf 12 Monate | 457,50 € / 12 | 38,13 € / Monat |

**Alles zusammen, mit Option Saisonpauschale auf 12 Monate verteilt**
| | Betrag |
|---|---|
| Gesamt pro Monat netto | **332,98 €** (rund 333 €) |
| zzgl. 19 % USt. | 63,27 € |
| Gesamt pro Monat brutto | **396,25 €** |
| Jahreswert netto | 3.995,76 € |

### Varianten desselben Objekts
| Variante | Monat netto | Monat brutto (19 %) |
|---|---|---|
| Nur Treppenhaus wöchentlich + Mülltonnen (typisches Einstiegspaket) | 226,34 € | 269,34 € |
| Treppenhaus **14-täglich**: (12 € + 3 × 8 €) × 1,15 × 26/12 = 89,70 € | 89,70 € | 106,74 € |
| Kleinreparatur 45 Min. in Gütersloh: 3 × 13,50 € (einmalig, ohne Anfahrt) | 40,50 € | 48,20 € |

### Weitere Richtwerte aus der Preiskalkulation (Monat netto, alle Bausteine, Winterdienst verteilt)
| Objekt | Empfehlung netto (Winterdienst als Option Saisonpauschale) |
|---|---|
| Wohnanlage 12 WE (1 Treppenhaus × 4 Etagen, 45 m Gehweg) | ca. 444 € (Preiskalkulation 471 € abzüglich 27 € Kontrolle, seit 02.12.2026 inklusive) |
| Anlage 24 WE (2 Treppenhäuser × 4 Etagen, 90 m Gehweg) | ca. 772 € (799 € abzüglich 27 € Kontrolle) |

## 4. Hinweise für den Inhaber
- **Festpreis nach Kostenarten:** Im Angebot die Positionen getrennt nach Gebäudereinigung, Gartenpflege,
  Hauswart (Gebäudekontrolle inklusive), Müll und Winterdienst ausweisen. So übernimmt die Verwaltung sie direkt in die
  Betriebskostenabrechnung.
- **Kleinreparaturen** nie in die Pauschale packen, sondern nach Aufwand getrennt abrechnen.
- **Mülltonnen:** Der Preis setzt voraus, dass ein Weg (raus oder rein) mit einem anderen Termin am Objekt
  zusammenfällt. Sonst nach der Besichtigung anpassen.
- **Winterdienst:** Standard ist Bereitstellung + Abrechnung je Einsatz (Freigabe 25.11.2026). Die Saisonpauschale rechnet mit rund 20 Einsätzen pro Saison. Nur so viele Objekte annehmen, wie
  vor der Räumzeit zu schaffen sind.
- **Rabatte:** Kein Treue- oder Mengenrabatt. Ein Einführungsangebot ist nicht freigegeben und wird nicht verwendet.
- **Kleinunternehmerregelung (§ 19 UStG):** mit dem Steuerberater klären [OFFEN]. Bis dahin gilt: netto zzgl. 19 % MwSt.
