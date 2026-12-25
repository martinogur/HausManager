# Kinderlieder-Generator 🎵🐝

Erstellt **vollautomatisch und kostenlos** fertige Kinderlied-Videos für YouTube.

| Teil | womit | Kosten |
|---|---|---|
| Liedtext + Sprechtexte | Claude (KI) schreibt sie in eine `songs/*.json` | 0 € |
| Melodie | komponierte, eingängige Kinderlied-Melodien (3 Stile), passend zum Text, automatisch harmonisiert | 0 € |
| Begleitung | Glockenspiel/Marimba/Xylophon, Klavier/Gitarre, Bass, Schlagzeug (FluidSynth) | 0 € |
| Gesang + Sprechstimme | **ElevenLabs** (Eleven Music + Text-to-Speech, natürliche Stimme; Wortzeiten per Forced Alignment). Ohne Schlüssel: kostenlose Kinderstimme (espeak-ng + MBROLA) | Abo ElevenLabs / 0 € |
| Geräusche | Plopp, Tatü-Tata, Piep, Boing, Schrubb, Glitzer, Wecker, Gähnen (selbst erzeugt) | 0 € |
| Animation | Figur mit Mundbewegung, Bilder zu jeder Zeile, Zahlen mit Möhren, Sprechblasen, Tag/Nacht, Mitsing-Text | 0 € |

Pro Lied entstehen in `ausgabe/<lied>/`:

- `video.mp4`: das fertige Video (2560×1440, 30 Bilder/s, BT.709; mit `LIEDERWIESE_AUFLOESUNG=1080` 1920×1080)
- `vorschaubild.png`: das Thumbnail (1280×720)
- `youtube_text.txt`: Titel, Beschreibung mit Liedtext, Tags und die richtigen Upload-Einstellungen
- `lied.mp3`: nur das Lied

## Automatik

Jeden Morgen ein neues Lied + Short und automatischer YouTube-Upload: siehe **[AUTOMATIK.md](AUTOMATIK.md)** (Themenliste in [IDEEN.md](IDEEN.md)).

## Benutzung

```bash
./installieren.sh                                   # einmalig
python3 generator/erstellen.py --alle               # alle Lieder (ca. 3 Min. pro Lied)
python3 generator/erstellen.py songs/01_bella_biene_farben.json
python3 generator/erstellen.py songs/xyz.json --vorschau   # schnelle Testversion
```

### Weitere Werkzeuge

```bash
python3 generator/refrain_short.py ausgabe/07_xyz            # Refrain-Short (hochkant) aus dem fertigen Lied
python3 generator/sammelvideo.py --ordner ausgabe/archiv --minuten 30   # langer Mix mit Kapitelmarken
LIEDERWIESE_KLANG=synth python3 generator/erstellen.py …    # kostenlose Stimme erzwingen (z. B. für Vorschauen)
```

## Ein neues Lied machen

Bitte Claude: *„Schreib ein neues Lied für den Kinderlieder-Generator über ‹Thema› mit ‹Figur›.“* Speichere es als
`songs/04_name.json` und starte `python3 generator/erstellen.py songs/04_name.json`.

### Aufbau der Lied-Datei

```jsonc
{
  "titel": "…", "kurztitel": "…",
  "figur": {"typ": "biene|baer|hase|katze|frosch", "name": "…", "farbe": "#…" /* optional */},
  "melodie": "A|B|C|D|E|F",    // A = singend, B = Fanfare, C = hüpfend, D = wiegend, E = Bogen, F = verspielt
  "tempo": 100, "tonart": "C|D|F|G…",
  "instrument": "glockenspiel|marimba|xylophon|musikbox|celesta|klavier|floete",
  "begleitung": "klavier|gitarre",
  "akzent": "#e5398f",         // Farbe für Titel und Mitsing-Text
  "teile": {
    "refrain": {"art": "refrain", "zeilen": ["…", "…", "…", "…"]},
    "rot": {"art": "strophe", "farbe": "#e53935", "wort": "ROT", "zeilen": [
      {"text": "…", "bild": "blume", "landen": true},
      {"text": "…", "bild": "feuerwehr", "effekt": "tatue"},
      {"text": "…", "effekt": {"typ": "piep", "wort": "piep"}}
    ]}
  },
  "ablauf": [{"sprich": "Hallo Kinder! …"}, "refrain", {"sprich": "…"}, "rot", "refrain"],
  "tschuess": "Tschüss, bis bald!",
  "suchbegriffe": ["…"],       // Begriffe, nach denen Eltern suchen (kommen zuerst in die Tags)
  "herkunft": "…",             // nur bei gemeinfreien Klassikern: Urheber + Todesjahr bzw. „volkstümlich“
  "stil": ["…"],               // optional: zusätzliche (englische) Stilangaben für ElevenLabs
  "klang": "auto"              // auto | elevenlabs | mischung | synth
}
```

- **Zeilen:** 7 Silben sind ideal (Melodie-Grundmaß), 5 bis 9 gehen auch (höchstens 15). Paarreime.
- **Bilder** (`bild`): `blume`, `erdbeere`, `feuerwehr`, `sonne`, `banane`, `kueken`, `himmel`, `meer`, `fisch`,
  `wecker`, `zahnbuerste`, `zahnpasta`, `zaehneputzen` (animiert), `mond`, `bett`, `sterne`, `moehre`, `haende`, `wasserhahn`, `seife`, `handtuch`, `regenbogen`, `blatt`, `frosch`, `traube`, `pflaume`, `kreis`, `dreieck`, `viereck`, `stern`, `formen`, `ball`, `partyhut`, `pizza`, `fenster`, `geschenk`, `kuscheltier` (Schäfchen), `schaf`, `lampe` (Nachtlicht), `buch`, `nikolaus`, `teller` (Nikolausteller), `herz`, `schneeflocke`, `schneemann`, `muetze`, `schal`, `mehl`, `ei`, `schuessel`, `teig`, `ofen`, `plaetzchen`, `schlitten`, `glocke`, `kerze`, `tuer`, `ente`, `tannenbaum`, `kuh`, `hund`, `katze`, `stiefel` (animiert), `see` (zugefrorener See, animiert), `kugel` (Christbaumkugel, animiert), `keks_stern`, `keks_herz`, `keks_mond`, `keks_kreis` (Plätzchen in Formen, animiert), `schachtel`, `papier` (Geschenkpapier), `schleife` (alle animiert), `pfuetze` (geschmolzener Schneemann, animiert), `unterhemd`, `hose`, `pulli`, `socken`, `jacke` (Kleidung, animiert), `auto`, `flugzeug` (animiert), `apfel` (animiert, Farbe wählbar), `regen`, `wind`, `honig`, `tatze`, `zug` (animiert), `ampel` (schaltet um), `ampel_rot`, `ampel_gruen`, `maus`, `vogel`, `schmetterling` (animiert), `trommel`, `floete`, `klavier` (Musikinstrumente mit Noten, animiert), `hoehle` (schlafender Bär in der Schneehöhle), `igel` (schläft im Laub; beide animiert), `muschel`, `schiff`, `seestern` (Meer, animiert), `hasenspur`, `vogelspur`, `katzenspur` (Spuren im Schnee), `amsel`, `spatz`, `meise`, `vogelhaus`, `meisenknoedel` (Vögel im Winter, animiert), `klatschen` (klatschende Hände, animiert), `schlittschuh`, `pinguin` (animiert), `schaufel`, `schneeburg` (animiert), `gefuehl_froh`, `gefuehl_traurig`, `gefuehl_wuetend`, `gefuehl_muede` (Gefühls-Gesichter), `regenschirm` (animiert), `finger1` … `finger5` (Hand zeigt 1–5 Finger, mit Zahl), `hand1` … `hand5` (dieselbe Hand ohne Zahl, für Zähl-Rätsel), `entchen_see`, `entchen_kopfueber` (animiert), `schnecke` (animiert), `tomate`, `gurke`, `brokkoli` (animiert), `engel` (Weihnachtsengel, animiert), `roboter` (winkt, Antenne blinkt), `seifenblasen` (aufsteigende Blasen, animiert), `pferd` (Steckenpferd, hüpft), `gesicht_kind` (Kindergesicht), `gesicht_augen`, `gesicht_ohren`, `gesicht_nase`, `gesicht_mund` (Körperteil mit gelbem Ring hervorgehoben, animiert), `torte` (Geburtstagstorte mit fünf flackernden Kerzen, animiert), `traktor` (roter Traktor, Räder drehen sich), `huhn` (pickt Körner, animiert), `milch` (Milchflasche und Glas), `brot` (Brotlaib mit Scheibe), `luftballon` (schwebt an der Schnur, animiert), `mauer` (Ziegelmauer), `wanze` (kleine grüne Wanze, tanzt), `taschentuch` (Taschentuchbox), `wasserglas` (Glas Wasser mit Blasen), `figur:hase` / `figur:katze` / `figur:baer` / … (eine Figur im Kreis, auch in Liedern)
- **Teil-Optionen:**
  - `"zahlen": true` (für einen Teil oder eine einzelne Zeile): Jedes gesungene Zahlwort (eins … zwölf, null) erscheint groß mit genau so vielen Möhren. Mit `"zaehlobjekt": "punkt"` werden stattdessen Punkte gezeigt, mit `"schaf"` Schäfchen, mit einem anderen Bildnamen (z. B. `"schneeflocke"`) dieses Bild.
  - `"nacht": true`: Nachthimmel mit Mond und Sternen. Geht auch bei Sprechteilen (`{"sprich": "…", "nacht": true}`);
    `"ende_nacht": true` (oberste Ebene) zeigt auch den Schluss nachts, `"anfang_nacht": true` den Anfang (Titel).
    `"sonne_wiegen": true` (oberste Ebene): das Bild `sonne` wiegt nur sanft, statt sich zu drehen (Gesicht bleibt aufrecht).
    `"aussprache": {"Betlehems": "Bettle-hems"}` (oberste Ebene): Schreibweise nur für die Stimme, falls ein Wort
    falsch ausgesprochen wird; der angezeigte Text bleibt gleich.
  - `"putzen": true`: Die Figur putzt sich mit einer Zahnbürste die Zähne.
  - `"seifenblasen": true`: Seifenblasen steigen im ganzen Bild auf.
  - `"schnee": true`: Schneeflocken fallen im ganzen Bild. Mit `"winter": true` (oberste Ebene) wird das ganze Lied
    zur Winterlandschaft (verschneite Hügel, keine Blumen, Schneefall, auch im Vorschaubild).
  - `"melodie": [[…], …]`: eigene Tonfolge (Tonstufen 0 = do … 7 = do') pro Zeile. Mit Rhythmus (für Klassiker):
    je Silbe `[stufe, achtel]` oder `[stufe, achtel, stufe2]` (Melisma: zwei Töne auf einer Silbe), Summe 16 Achtel je Zeile
    (bei 3/4-Takt 12).
  - `"zwischenspiele": false` (oberste Ebene): keine automatischen Zwischenspiele vor Strophen (für Klassiker, die
    ohne Pause durchgesungen werden). Bei Melodien mit Rhythmus sind auch halbe Achtel (Sechzehntel, `0.5`) und erhöhte
    Stufen (`3.5` = ♯4) möglich.
  - `"takt": 3` (oberste Ebene): 3/4-Takt (Walzer-Begleitung), eine Liedzeile = 2 Takte. `"takt": "6/8"`: wiegender 6/8-Takt (Bass auf 1 und 4), eine Liedzeile = 2 Takte = 12 Achtel. `"takt": 2`: ruhige 2/4-Begleitung (Bass auf 1, Akkord auf 2), eine Liedzeile = 4 Takte = 16 Achtel. `"auftakt": 2`: Auftakt in Achteln
    (die erste Silbe jeder Zeile beginnt so viel vor dem Taktstrich). Standard: 4/4 ohne Auftakt.
- **Effekte** (`effekt`): `tatue`, `piep`, `boing`, `schrubb`, `glitzer`, `klingel`, `gaehn`, `summ`, `plopp`, `platsch`, `blubb`, `quak`, `klatsch`, `stampf`, `schnips`, `patsch`.
  Mehrere Effekte pro Zeile als Liste; `{"typ": "klatsch", "wort": "klatsch", "alle": true}` setzt den Effekt auf jedes Vorkommen des Wortes.
  Bei jeder neuen Einblendung ertönt automatisch ein „Plopp“.
- **Vorschaubild:** `"vorschau_nacht": true` zeigt es als Nachtbild, `"vorschau_bilder": ["…", "…", "…"]` wählt die drei Bilder unten links selbst aus.
- Der Kanalname, der oben links im Video steht, wird in `kanal.json` eingestellt.

## Hochladen auf YouTube

1. Video und Vorschaubild hochladen.
2. Titel, Beschreibung und Tags aus `youtube_text.txt` kopieren.
3. **Zielgruppe: „Ja, speziell für Kinder“.** Das ist Pflicht.
4. „Veränderte oder synthetische Inhalte“: am besten „Ja“ angeben.

## Grenzen

- ElevenLabs erzeugt die Melodie selbst. Deshalb nutzen Klassiker (`herkunft` gesetzt) automatisch `"mischung"`:
  Gesang notengenau mit der kostenlosen Stimme, Sprechteile mit der ElevenLabs-Stimme. Mit `"klang": "elevenlabs"`
  kann ein Klassiker trotzdem ganz von ElevenLabs gesungen werden (Melodie dann nicht garantiert).

## Grenzen der kostenlosen Version

- Die Stimme ist eine **Sprachsynthese**, die auf Kinderstimme getrimmt ist: verständlich und lustig, aber immer noch hörbar
  computergeneriert. Für Studioqualität brauchst du ein bezahltes Suno-Abo (mit kommerzieller Lizenz) oder deine eigene Stimme.
- YouTube bezahlt keine massenhaft gleichförmigen Videos („inauthentische Inhalte“). Veröffentliche lieber weniger Lieder,
  die etwas beibringen.
- Lizenzen: Der FluidR3-Soundfont (MIT) und die Schrift Quicksand (OFL) sind auch kommerziell frei. Die Lizenz der
  MBROLA-Stimme de7 (DFKI) verbietet nur den Verkauf der Stimmdatenbank selbst. Bevor der Kanal Geld verdient, solltest du
  trotzdem auf eine Stimme mit eindeutiger kommerzieller Lizenz umsteigen.

## Shorts („Rate mal!“-Quiz, hochkant)

```bash
python3 generator/short.py --alle                          # alle Shorts in shorts/
python3 generator/short.py shorts/01_rate_mal_essen.json
```

Ergebnis: `ausgabe/shorts/<name>/short.mp4` (1080×1920, 30 bis 45 Sekunden) und `youtube_text.txt`.

**Ablauf pro Rätsel:** Schattenbild erscheint mit „?“ → Figur fragt → Countdown 3-2-1 (Ticken) → Auflösung mit
Strahlen, Konfetti und Tusch → Figur sagt die Antwort. Danach kommt das nächste Rätsel. Das Ende („Wie viele hast du
erraten?“) geht nahtlos in den Anfang über, damit das Short in Schleife läuft.

**Warum das funktioniert:** Gleich im ersten Bild steht eine Frage (Aufhänger), Kinder raten aktiv mit, alle 6 bis 7
Sekunden passiert etwas Neues, und das Video ist kurz und läuft gern mehrmals.

Aufbau der Datei (`shorts/*.json`): `titel`, `figur`, `banner`, `akzent`, `palette` (0–4), `tempo`, `instrument`,
`start` (erste Frage), `fragen` (weitere Fragen), `dinge` (Liste mit `bild`, `wort`, `antwort`, `farbe`, optional
`frage` (eigene Frage für dieses Rätsel), `geraeusch` (Effekt nach der Frage, z. B. `quak`, `piep`, `summ`; außerdem gibt es `klatsch`, `stampf`, `schnips`, `patsch`) und
`anzahl` (Zählrätsel: so viele Bilder erscheinen sichtbar, die Lösung ist die Zahl) und `hinweis_bild` (statt des Schattenbilds wird während der Frage dieses Bild gezeigt, z. B. eine Spur; aufgelöst wird mit `bild`)), `ende`.
Als `bild` gehen alle Bilder von oben sowie `figur:biene`, `figur:baer`, `figur:hase`, `figur:katze` und `figur:frosch`.
Mit **4 bis 5 Rätseln** bleibt das Short unter 60 Sekunden.
