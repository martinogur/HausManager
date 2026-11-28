# Bericht qualitaets-pruefer – 28.11.2026

Geprüft: neue Akquise-Entwürfe L038–L051 (14 Briefe, 14 E-Mail-Vorlagen, Anrufliste Nr. 38–51, `leads/leads.csv`),
Altlasten in `akquise/briefe/L001–L036`, `akquise/nachfass-serie.md`, `akquise/telefonleitfaden.md`.
Grundlage: `CLAUDE.md`, `firma/profil.md`, `portal/app/vertrieb/preisliste.json` (Stand 25.11.2026).
Nichts versendet und nichts committet.

## Ampel

| Bereich | Ampel | Kurz |
|---|---|---|
| Fakten/Preise L038–L051 | grün | Einziges Preisbeispiel (L039, L051): 125 € Bereitstellung + 25 € je Streueinsatz bis 25 m, netto zzgl. 19 % MwSt., stimmt mit der Preisliste überein. Keine erfundenen Referenzen, Zahlen oder Zertifikate. Lead-Zahlen (2.400 WE, seit 2009, 6/8 WE) sind mit Quelle in der Leadliste belegt. |
| Einheitliche Versprechen L038–L051 | grün (nach Korrektur) | Überall steht „Sichtkontrolle bei jedem Einsatz inklusive“, Fotoprotokoll nur als eigener Termin. Reaktion 24 h, Mo–Sa 7–20 Uhr. Kapazitätsnahe Formulierungen wurden entschärft (siehe unten). |
| Recht UWG/DSGVO L038–L051 | grün | E-Mails nur als Fassung A (nach dokumentierter Einwilligung im Telefonat) oder B (Antwort auf Brief). Alle 14 Leads haben eine Quelle mit Abrufdatum. L047 ohne öffentliche E-Mail, private Freemail ausdrücklich ausgeschlossen. Pflichtangaben (Martin Ogur + Auf der Benkert 68, 33330 Gütersloh) stehen in allen Briefköpfen und E-Mail-Signaturen. |
| Sprache L038–L051 | grün | Durchgehend „Sie“. Keine Rechtschreibfehler gefunden. |
| Technik/PDF | grün | `brief_pdf.py`: 14 neue und 51 Briefe insgesamt, kein „ZU LANG“ und keine Platzhalter. `preise.py --pruefen`: Preise stimmen überein. `grep -rn startklar akquise/`: leer. |
| Altlasten L001–L036 | gelb | „startklar“ ist entfernt. Offen bleibt das Versprechen „Gebäudekontrolle mit Protokoll kostenlos / Kontrollprotokoll bei jedem Einsatz“ in 42 Dateien (siehe Fragen). |
| Nachfass-Serie | grün (nach Korrektur) | Winterdienst jetzt im Standardmodell, Saisonpauschale als Option, Laub-Preis aus der Preisliste, Pflichtangaben ergänzt. |

## Direkt korrigiert

**Altlasten „startklar“ (Kapazitätsversprechen)**
- 25 Briefe (L002–L020, L022, L024, L032, L035, L036): Den Satz „Der Winterdienst ist sofort startklar.“ und seine Varianten habe ich ersetzt durch „Gern komme ich für eine kostenlose Objektbesichtigung vorbei.“
- L018: Neuer Satz „Für Vertretungen im Winterdienst sprechen Sie mich gern an.“
- L001: Der Betreff lautet jetzt „Verstärkung für Ihre Wohnanlagen in Spitzenzeiten: Winterdienst mit Einsatzprotokoll“.
- L008 war dadurch zu lang für eine Seite. Das P.S. heißt jetzt „Rufen Sie mich direkt an oder schreiben Sie per WhatsApp: 05241 3389748 (Mo–Sa, 7–20 Uhr).“ Jetzt passt der Brief auf eine Seite.
- In 10 neuen Briefen (L038, L039, L041–L043, L048, L049) stand im Nachfass-Plan der Hinweis „(vorher Text prüfen: dort steht noch „startklar“)“. Der Hinweis ist entfernt, weil der Text jetzt korrigiert ist.
- `akquise/telefonleitfaden.md`: „Wir sind für diese Saison startklar.“ heißt jetzt „Mit Einsatzprotokoll haben Sie jeden Einsatz schriftlich. Gern sehe ich mir Ihr Objekt kostenlos an.“

**`akquise/nachfass-serie.md`**
- Postkarte Winter, Vorderseite: „Winterdienst mit Einsatzprotokoll“ statt „startklar“.
- Postkarte Winter, Rückseite: 125 € Bereitstellung je Objekt und Saison + 25 € je Streueinsatz (bis 25 m, netto zzgl. 19 % MwSt.), auf Wunsch als Saisonpauschale. „Inklusive Streugut“ ist entfernt, weil das laut Kalkulation nur für die Pauschale gilt.
- Postkarte Laub und Tag-30-Brief: Statt „0,30–0,40 € je m² und Monat“ steht jetzt „Laub 0,05 € je m² zzgl. 13,50 € je Einsatz“.
- Tag-30-Brief Winter: Standardmodell plus „Saisonpauschale ab 220 € je Objekt + 9,50 € je Meter“ als Option. „Auch kurzfristig noch für diese Saison“ ist entfernt (Kapazitätsversprechen).
- Tag-30-Brief: Statt „Mängelmeldung am selben Tag“ (nicht im Profil) steht jetzt „Auffälligkeiten melde ich Ihnen direkt“.
- Pflichtangaben (Inhaber Martin Ogur + Anschrift) sind auf allen Postkarten und im Tag-30-Brief ergänzt. Die Quelle im Kopf ist jetzt `preisliste.json` (Stand 25.11.2026).

**Neue Entwürfe L038–L051 (kleine Korrekturen)**
- L045–L047: Der Satz „Im Winterdienst höre ich immer wieder …“ deutete Erfahrung an, die nicht belegt ist. Er heißt jetzt neutral „Gerade private Vermieter … sind beim Winterdienst oft unsicher:“.
- L048, L049: „Kleinreparaturen ohne lange Wartezeit“ (Brief und LinkedIn-Nachricht) ist ein unbelegtes Tempo-Versprechen. Jetzt steht dort nur „Kleinreparaturen“ bzw. „Kleinreparaturen nach Aufwand“.
- L044: „springe ich auch als Vertretung bei Schneespitzen ein“ heißt jetzt „ist nach Absprache auch eine Vertretung bei Schneespitzen möglich“.
- L051: Der Betreff „ein Hausmeister ab dem ersten Tag“ heißt jetzt „ein Hausmeister vor Ort“. Die doppelte Formulierung „ab Übernahme übernehme(n)“ heißt jetzt „nach dem Ankauf“ (Brief, LinkedIn, E-Mail, Anrufliste).
- L040: „ab dem ersten Tag“ heißt jetzt „ab der Übergabe“.

## Offen / Fragen an den Inhaber
1. **Gebäudekontrolle in Altbeständen:** 42 Dateien enthalten noch „Gebäudekontrolle mit Protokoll, kostenlos bei jedem Einsatz“ oder „Kontrollprotokoll bei jedem Einsatz“: Briefe und E-Mails L001–L021, `telefonleitfaden.md` (Nutzen „Fehlende Dokumentation“) und die Aufhänger in `anrufliste.md`. Das widerspricht der Preisliste: Dort ist nur die Sichtkontrolle inklusive, das Fotoprotokoll ist ein eigener Termin für 27 €. Auch `firma/profil.md` widerspricht sich (Leistungen: „Gebäudekontrolle mit Protokoll – kostenlos inklusive bei jeder Leistung“, Preise: Fotoprotokoll 27 €). **Bitte entscheiden**, welche Fassung gilt. Danach passe ich alle Stellen einheitlich an. Bis dahin L001–L021 nicht versenden.
2. **Faustregel Garten „0,30–0,40 € je m² und Monat“:** Sie stammt aus der freigegebenen Kalkulation. Sie steht noch auf der Webseite (`webseite/build.py`, Gartenpflege-Seite), im Google-Profil, in Angebotsvorlagen und im Brief L008. In der Nachfass-Serie ist sie wie beauftragt ersetzt. Soll sie als „Richtwert Jahrespauschale“ bleiben oder überall entfallen?
3. **Einsatzgebiet:** Gehören Harsewinkel-Marienfeld (L041) und Rietberg (L047) dazu? Der Umkreis im Profil ist noch `[OFFEN]`. L046 sagt „Rheda-Wiedenbrück gehört zu unserem Einsatzgebiet“. Das passt zum Kreis Gütersloh.
4. **Kostenlose Kostenschätzung für den Bauträger (L040)** und **kostenloser Kurzvortrag für Eigentümervereine (L045–L047):** Steht der Inhaber dazu? Beides ist nicht im Profil hinterlegt.
5. **Vertretung bei Schneespitzen (L044, L050) und frühe Einsätze:** Nur versenden, wenn in Spitzenzeiten wirklich Kapazität da ist. Die Kapazität im Profil ist noch `[OFFEN]`.
6. **L045:** Als Kontakt ist die Vereinsadresse hwg-gt@web.de veröffentlicht, eine Freemail-Adresse. Sie wird nur als offizielle Adresse des Vereins und nur nach Einwilligung genutzt. Das ist in Ordnung, ich weise nur darauf hin.

## Zur Freigabe
- Briefe L038–L051 (PDF: `akquise/briefe/pdf/neue-briefe-2026-11-28.pdf`, 14 Seiten). Die Vorbehalte stehen im Bericht `berichte/2026-11-28-akquise-texter.md`. L044, L050 und L051 erst nach dem Anruf.
- Die korrigierte `akquise/nachfass-serie.md` (Postkarten Winter/Laub, Tag-30-Brief).
- Die korrigierten Briefe L001–L036. Für L001–L021 gilt der Vorbehalt aus Frage 1.
