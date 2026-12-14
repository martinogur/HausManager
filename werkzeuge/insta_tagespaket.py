#!/usr/bin/env python3
"""Instagram-Tagespaket: sammelt alle fertigen Inhalte eines Tages aus marketing/instagram/fuer-mac/*/plan.md
(Grafiken/Reels + Captions) in eine ZIP-Datei, damit der Inhaber sie vom Handy posten kann, falls die Mac-Aufgabe ausfällt.

Aufruf: python3 werkzeuge/insta_tagespaket.py 11.12. [ZIELORDNER]
"""
import re, sys, zipfile
from pathlib import Path

BASIS = Path(__file__).resolve().parent.parent / "marketing/instagram/fuer-mac"


def abschnitt(text: str, kopf_start: int) -> str:
    rest = text[kopf_start:]
    ende = rest.find("\n### ", 5)
    return rest[: ende if ende > 0 else None]


def main(tag: str, ziel: Path) -> None:
    ziel.mkdir(parents=True, exist_ok=True)
    zip_pfad = ziel / f"instagram-{tag.strip('.').replace('.', '')}.zip"
    texte, dateien = [], []
    for plan in sorted(BASIS.glob("*/plan.md")):
        ordner, text = plan.parent, plan.read_text(encoding="utf-8")
        for zeile in text.splitlines():
            if not zeile.startswith("|") or f" {tag}" not in zeile.split("|")[1]:
                continue
            zellen = [z.strip() for z in zeile.strip("|").split("|")]
            zeit = next((z.strip("*") for z in zellen if re.fullmatch(r"\**\d{1,2}:\d{2}\**", z)), "")
            for pfad in re.findall(r"`([^`]+)`", zeile):
                if "…" in pfad or "..." in pfad:  # z. B. grafiken/beitraege/x/folie-01…07.png → ganzer Ordner
                    pfad = pfad.rsplit("/", 1)[0]
                quelle = ordner / pfad if "/" in pfad else ordner / "grafiken/storys" / pfad
                if quelle.is_dir():
                    for i, f in enumerate(sorted(quelle.glob("folie-*.png")), 1):
                        dateien.append((f, f"{zeit.replace(':', '')}-{quelle.name}-{i}.png"))
                    if (quelle / "reel.mp4").exists():
                        dateien.append((quelle / "reel.mp4", f"{zeit.replace(':', '')}-{quelle.name}.mp4"))
                elif quelle.exists():
                    dateien.append((quelle, f"{zeit.replace(':', '')}-{quelle.parent.name}{quelle.suffix}"))
        for m in re.finditer(rf"^### .*{re.escape(tag)}.*$", text, re.M):
            sek = abschnitt(text, m.start())
            cap = re.search(r"```\n(.*?)```", sek, re.S)
            tags = re.search(r"\*\*Hashtags:\*\*\s*`([^`]*)`", sek)
            texte.append(f"== {m.group(0).lstrip('# ')} ==\n{cap.group(1).strip() if cap else ''}\n\n{tags.group(1) if tags else ''}\n")
    if not dateien:
        sys.exit(f"Keine Inhalte für {tag} gefunden.")
    with zipfile.ZipFile(zip_pfad, "w") as z:
        for quelle, name in dateien:
            z.write(quelle, name)
        z.writestr("texte-heute.txt", "\n".join(texte) or "(keine Captions – nur Storys)")
    (ziel / "texte-heute.txt").write_text("\n".join(texte), encoding="utf-8")
    print(zip_pfad, len(dateien), "Dateien")


if __name__ == "__main__":
    main(sys.argv[1], Path(sys.argv[2]) if len(sys.argv) > 2 else Path("."))
