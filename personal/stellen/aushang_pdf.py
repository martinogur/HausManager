#!/usr/bin/env python3
"""Aushang A4 mit Abreißstreifen für die Allrounder-Stelle (Entwurf, erst nach Freigabe aushängen).

Text aus personal/stellen/allrounder-aushilfe-teilzeit-vollzeit.md, Variante (c).
Aufruf: python3 personal/stellen/aushang_pdf.py
Ergebnis: personal/stellen/aushang-allrounder.pdf (warnt, falls die Kontaktbox in die Fußzeile ragt)
Druck: hell gehalten (wenig Tinte), schwarz-weiß gut lesbar.
"""
import json
import subprocess
from pathlib import Path

HIER = Path(__file__).resolve().parent
REPO = HIER.parents[1]
FONTS = REPO / "webseite" / "static" / "fonts"
TEL = "05241 3389748"

HOUSE = ('<svg viewBox="0 0 64 48" class="house"><path d="M5 31L29 9l10 9v-8h7v14l11 10" fill="none" stroke="#5a9c0c" '
         'stroke-width="6" stroke-linecap="round" stroke-linejoin="round"/><g fill="#5a9c0c"><rect x="21" y="25" width="5" height="5" rx="1"/>'
         '<rect x="28" y="25" width="5" height="5" rx="1"/><rect x="21" y="32" width="5" height="5" rx="1"/><rect x="28" y="32" width="5" height="5" rx="1"/></g></svg>')

AUFGABEN = ["Winterdienst: räumen &amp; streuen", "Treppenhäuser reinigen", "Garten, Außenanlagen &amp; Mülltonnen",
            "Kleinreparaturen &amp; Kontrollen mit Fotoprotokoll"]
STREIFEN = 10

HTML = f"""<!doctype html><html lang="de"><head><meta charset="utf-8"><style>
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
</style></head><body>
<div class="oben">
  <div class="kopf">{HOUSE}<div>HAUSMEISTER<small>HELDEN</small></div><span class="ort">Gütersloh &amp; Umgebung</span></div>
  <div class="band"></div>
  <h1><em>Allrounder</em><br>gesucht <span class="mwd">(m/w/d)</span></h1>
  <p class="unter">für unseren Hausmeisterservice in Gütersloh &amp; Umgebung</p>
  <span class="modelle">Aushilfe (Minijob) · Teilzeit · Vollzeit</span>
  <ul>{''.join(f'<li>{a}</li>' for a in AUFGABEN)}</ul>
  <div class="lohn"><b>15–16&nbsp;€ / Std.</b><span>je nach Erfahrung · Stunden nach Absprache<br>Einarbeitung durch den Inhaber · Schutzausrüstung stellen wir</span></div>
  <p class="ehrlich"><b>Ehrlich gesagt:</b> Im Winter geht es bei Schnee und Glätte früh morgens los – die Wege müssen
  werktags bis 7 Uhr frei sein. Je nach Wetter auch am Wochenende oder an Feiertagen.</p>
  <div class="kontakt">
    <p>Kein Anschreiben nötig – einfach anrufen oder per WhatsApp melden:</p>
    <div class="tel">{TEL}</div>
    <p class="klein">Mo–Sa 7–20 Uhr · Unterlagen gern per E-Mail: info@haus-meister-helden.de<br>
    Datenschutzhinweise für Bewerber: haus-meister-helden.de/datenschutz.html</p>
  </div>
</div>
<div class="fuss"><span>Hausmeister Helden · Inhaber Martin Ogur · Auf der Benkert 68 · 33330 Gütersloh</span><span>www.haus-meister-helden.de</span></div>
<div class="streifen"><span class="schere">✂</span>
{''.join(f'<div class="s"><div><span class="t1">Job Allrounder (m/w/d)</span><br><span class="t2">{TEL}</span><br><span class="t3">Tel. / WhatsApp · Hausmeister Helden</span></div></div>' for _ in range(STREIFEN))}
</div>
</body></html>"""


def main():
    src = HIER / "_aushang-allrounder.html"
    src.write_text(HTML, encoding="utf-8")
    pdf = HIER / "aushang-allrounder.pdf"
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
    main()
