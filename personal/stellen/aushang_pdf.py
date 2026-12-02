#!/usr/bin/env python3
"""Aushang A4 mit Abreißstreifen für Stellenanzeigen (Entwurf, erst nach Freigabe aushängen).

Varianten:
  allrounder (Standard) – Text aus personal/stellen/allrounder-aushilfe-teilzeit-vollzeit.md, Variante (c)
  vertrieb              – Text aus personal/stellen/vertrieb-kundenbetreuung.md, Variante (c)
Aufruf: python3 personal/stellen/aushang_pdf.py [allrounder|vertrieb]
Ergebnis: personal/stellen/aushang-<variante>.pdf (warnt, falls die Kontaktbox in die Fußzeile ragt)
Druck: hell gehalten (wenig Tinte), schwarz-weiß gut lesbar.
"""
import json
import subprocess
import sys
from pathlib import Path

HIER = Path(__file__).resolve().parent
REPO = HIER.parents[1]
FONTS = REPO / "webseite" / "static" / "fonts"
TEL = "05241 3389748"

HOUSE = ('<svg viewBox="0 0 64 48" class="house"><path d="M5 31L29 9l10 9v-8h7v14l11 10" fill="none" stroke="#5a9c0c" '
         'stroke-width="6" stroke-linecap="round" stroke-linejoin="round"/><g fill="#5a9c0c"><rect x="21" y="25" width="5" height="5" rx="1"/>'
         '<rect x="28" y="25" width="5" height="5" rx="1"/><rect x="21" y="32" width="5" height="5" rx="1"/><rect x="28" y="32" width="5" height="5" rx="1"/></g></svg>')

STREIFEN = 10

VARIANTEN = {
    "allrounder": {
        "h1": '<em>Allrounder</em><br>gesucht <span class="mwd">(m/w/d)</span>',
        "unter": "für unseren Hausmeisterservice in Gütersloh &amp; Umgebung",
        "modelle": "Aushilfe (Minijob) · Teilzeit · Vollzeit",
        "aufgaben": ["Winterdienst: räumen &amp; streuen", "Treppenhäuser reinigen", "Garten, Außenanlagen &amp; Mülltonnen",
                     "Kleinreparaturen &amp; Kontrollen mit Fotoprotokoll"],
        "lohn": "15–16&nbsp;€ / Std.",
        "lohn_text": "je nach Erfahrung · Stunden nach Absprache<br>Einarbeitung durch den Inhaber · Schutzausrüstung stellen wir",
        "ehrlich": ("<b>Ehrlich gesagt:</b> Im Winter geht es bei Schnee und Glätte früh morgens los – die Wege müssen\n"
                    "  werktags bis 7 Uhr frei sein. Je nach Wetter auch am Wochenende oder an Feiertagen."),
        "streifen": "Job Allrounder (m/w/d)",
        "extra_css": "",
    },
    "vertrieb": {
        "h1": '<em>Vertrieb &amp;</em><br>Kundenbetreuung<br><span class="mwd">Mitarbeiter (m/w/d) gesucht</span>',
        "unter": "für unseren Hausmeisterservice in Gütersloh",
        "modelle": "Minijob · Teilzeit · Vollzeit",
        "aufgaben": ["Hausverwaltungen, Vermieter &amp; Gewerbe anrufen", "Besichtigungstermine vereinbaren",
                     "Angebote nach Preisliste erstellen &amp; Verträge abschließen", "Anfragen per Telefon, WhatsApp &amp; E-Mail beantworten"],
        "lohn": "Grundgehalt + Provision",
        "lohn_text": "Provision für jeden gewonnenen Auftrag · Arbeit vor Ort in Gütersloh<br>Stunden nach Absprache · Einarbeitung durch den&nbsp;Inhaber",
        "ehrlich": ("<b>Sie bringen mit:</b> gutes Deutsch in Wort und Schrift, Freundlichkeit am Telefon, Organisationstalent,\n"
                    "  sicher mit Smartphone &amp; PC. Erfahrung in Vertrieb oder Immobilien ist von Vorteil."),
        "streifen": "Job Vertrieb (m/w/d)",
        "extra_css": ".band{margin:3mm 0 5mm}h1{font-size:42pt}.mwd{font-size:22pt}ul{margin-top:5mm}.lohn{margin-top:5mm;padding:3mm 6mm;flex-direction:column;align-items:flex-start;gap:1mm}.lohn b{font-size:21pt}.ehrlich{margin-top:3mm}.kontakt{margin-top:4mm;padding:4mm 6mm}",
    },
}

def html_fuer(v):
    return f"""<!doctype html><html lang="de"><head><meta charset="utf-8"><style>
@font-face{{font-family:A;src:url("{(FONTS / 'archivo.woff2').as_uri()}");font-weight:100 900;font-stretch:62% 125%}}
@font-face{{font-family:I;src:url("{(FONTS / 'inter.woff2').as_uri()}");font-weight:100 900}}
@page{{size:A4;margin:0}}
*{{box-sizing:border-box;margin:0;padding:0}}
html,body{{width:210mm;height:297mm}}
body{{font-family:I,sans-serif;color:#111412;background:#fff;position:relative;overflow:hidden}}
.oben{{position:absolute;left:0;right:0;top:0;height:234mm;padding:12mm 16mm 0}}
.kopf{{display:flex;align-items:center;gap:4mm;font-family:A;font-weight:850;font-stretch:82%;font-size:17pt;letter-spacing:.04em}}
.kopf .house{{width:15mm;height:11mm}}
.kopf small{{display:block;font-family:I;font-weight:500;font-size:8pt;letter-spacing:.5em;color:#555}}
.kopf .ort{{margin-left:auto;font-family:I;font-weight:600;font-size:11pt;letter-spacing:0;color:#555}}
.band{{height:2.2mm;background:#7ccc13;border-radius:1mm;margin:4mm 0 6mm}}
h1{{font-family:A;font-stretch:84%;font-weight:850;text-transform:uppercase;line-height:.95;font-size:50pt}}
h1 em{{font-style:normal;color:#4f8a0a}}
.mwd{{font-size:26pt;color:#111412}}
.unter{{font-size:16pt;font-weight:600;margin-top:3mm}}
.modelle{{display:inline-block;margin-top:4mm;background:#111412;color:#fff;font-weight:800;font-size:15pt;border-radius:99px;padding:2.4mm 6mm}}
ul{{list-style:none;margin-top:6mm;display:grid;grid-template-columns:1fr 1fr;gap:3.5mm 8mm}}
li{{display:flex;gap:3mm;align-items:flex-start;font-size:13.5pt;line-height:1.3}}
li:before{{content:"✓";flex:none;width:7mm;height:7mm;border-radius:1.6mm;background:#7ccc13;color:#000;font-weight:900;font-size:11pt;display:flex;align-items:center;justify-content:center}}
.lohn{{margin-top:6mm;display:flex;gap:6mm;align-items:center;border:0.8mm solid #7ccc13;border-radius:4mm;padding:4mm 6mm}}
.lohn b{{font-family:A;font-stretch:84%;font-weight:850;font-size:30pt;white-space:nowrap}}
.lohn span{{font-size:12pt;line-height:1.4}}
.ehrlich{{margin-top:4mm;font-size:12pt;line-height:1.45;color:#333}}
.ehrlich b{{color:#111}}
.kontakt{{margin-top:5mm;background:#f1f6e9;border-radius:4mm;padding:5mm 6mm}}
.kontakt p{{font-size:13pt;font-weight:600}}
.kontakt .tel{{font-family:A;font-stretch:84%;font-weight:850;font-size:30pt;line-height:1.1;margin-top:1mm}}
.kontakt .klein{{font-size:10pt;font-weight:400;color:#444;margin-top:1.5mm;line-height:1.4}}
.fuss{{position:absolute;left:16mm;right:16mm;top:235mm;font-size:8.5pt;color:#555;display:flex;justify-content:space-between}}
.streifen{{position:absolute;left:0;right:0;bottom:0;height:56mm;border-top:0.5mm dashed #888;display:flex}}
.schere{{position:absolute;top:-3.4mm;left:6mm;font-size:12pt;background:#fff;padding:0 1mm;color:#555}}
.s{{flex:1;min-width:0;position:relative;border-right:0.4mm dashed #888}}
.s:last-child{{border-right:0}}
.s div{{position:absolute;left:50%;top:50%;transform:translate(-50%,-50%) rotate(-90deg);white-space:nowrap;text-align:center;line-height:1.25}}
.s .t1{{font-size:8.5pt;font-weight:600}}
.s .t2{{font-family:A;font-stretch:84%;font-weight:850;font-size:13pt}}
.s .t3{{font-size:7.5pt;color:#444}}
{v["extra_css"]}
</style></head><body>
<div class="oben">
  <div class="kopf">{HOUSE}<div>HAUSMEISTER<small>HELDEN</small></div><span class="ort">Gütersloh &amp; Umgebung</span></div>
  <div class="band"></div>
  <h1>{v["h1"]}</h1>
  <p class="unter">{v["unter"]}</p>
  <span class="modelle">{v["modelle"]}</span>
  <ul>{''.join(f'<li>{a}</li>' for a in v["aufgaben"])}</ul>
  <div class="lohn"><b>{v["lohn"]}</b><span>{v["lohn_text"]}</span></div>
  <p class="ehrlich">{v["ehrlich"]}</p>
  <div class="kontakt">
    <p>Kein Anschreiben nötig – einfach anrufen oder per WhatsApp melden:</p>
    <div class="tel">{TEL}</div>
    <p class="klein">Mo–Sa 7–20 Uhr · Unterlagen gern per E-Mail: info@haus-meister-helden.de<br>
    Datenschutzhinweise für Bewerber: haus-meister-helden.de/datenschutz.html</p>
  </div>
</div>
<div class="fuss"><span>Hausmeister Helden · Inhaber Martin Ogur · Auf der Benkert 68 · 33330 Gütersloh</span><span>www.haus-meister-helden.de</span></div>
<div class="streifen"><span class="schere">✂</span>
{''.join(f'<div class="s"><div><span class="t1">{v["streifen"]}</span><br><span class="t2">{TEL}</span><br><span class="t3">Tel. / WhatsApp · Hausmeister Helden</span></div></div>' for _ in range(STREIFEN))}
</div>
</body></html>"""


def main(name="allrounder"):
    v = VARIANTEN[name]
    src = HIER / f"_aushang-{name}.html"
    src.write_text(html_fuer(v), encoding="utf-8")
    pdf = HIER / f"aushang-{name}.pdf"
    js = """const {chromium}=require('playwright');const [src,out]=JSON.parse(process.argv[process.argv.length-1]);(async()=>{const b=await chromium.launch();
const p=await b.newPage();await p.goto('file://'+src);await p.evaluate(()=>document.fonts.ready);await p.waitForTimeout(150);
const ueber=await p.evaluate(()=>{const o=document.querySelector('.oben');const k=document.querySelector('.kontakt').getBoundingClientRect();
const f=document.querySelector('.fuss').getBoundingClientRect();return k.bottom>f.top-4;});
await p.pdf({path:out,format:'A4',printBackground:true,preferCSSPageSize:true});await b.close();console.log(JSON.stringify(ueber))})();"""
    r = subprocess.run(["node", "-e", js, json.dumps([str(src), str(pdf)])], check=True, cwd="/tmp", capture_output=True, text=True)
    src.unlink()
    if json.loads(r.stdout.strip().splitlines()[-1]):
        print("WARNUNG: Kontaktbox überlappt die Fußzeile – Text kürzen.")
    print(pdf)


if __name__ == "__main__":
    main(sys.argv[1] if len(sys.argv) > 1 else "allrounder")
