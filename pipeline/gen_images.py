#!/usr/bin/env python3
"""Erzeugt die Bilder einer Episode vorab (verteilbar auf mehrere Rechner).

Aufruf: python gen_images.py <episodenordner> <teil> <anzahl_teile>
Ergebnis: <ordner>/build/images/img_SSS_KK.jpg
Anzahl Bilder pro Szene wird aus der Wortzahl geschaetzt (ca. 1 Bild pro 5 Sekunden).
"""
import json
import math
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))

WORDS_PER_SEC = 2.3
try:
    K = json.loads((Path(__file__).resolve().parent.parent / "kanal.json").read_text(encoding="utf-8"))
except Exception:
    K = {}
SECS_PER_IMAGE = float(K.get("sekunden_pro_bild", 5.0))


def plan(ep):
    jobs = []
    for i, sc in enumerate(ep["scenes"]):
        secs = len(sc["text"].split()) / WORDS_PER_SEC + 0.2
        n = max(1, math.ceil(secs / SECS_PER_IMAGE - 0.25))
        prompts = sc.get("images") or [sc.get("image") or sc["search"]]
        for k in range(n):
            jobs.append((i, k, prompts[k % len(prompts)]))
    return jobs


if __name__ == "__main__":
    ep_dir, part, parts = Path(sys.argv[1]), int(sys.argv[2]), int(sys.argv[3])
    ep = json.loads((ep_dir / "episode.json").read_text(encoding="utf-8"))
    from images import STYLES, generate
    st = ep.get("style", K.get("stil", "graphic_novel"))
    style = STYLES.get(st, st)
    out = ep_dir / "build" / "images"
    out.mkdir(parents=True, exist_ok=True)
    jobs = plan(ep)
    mine = [j for idx, j in enumerate(jobs) if idx % parts == part]
    print(f"Teil {part + 1}/{parts}: {len(mine)} von {len(jobs)} Bildern", flush=True)
    for i, k, prompt in mine:
        if (out / f"img_{i:03d}_{k:02d}.jpg").exists():
            continue  # bei Neustart schon fertige Bilder ueberspringen
        generate(prompt, out / f"img_{i:03d}_{k:02d}.jpg", seed=1000 + i * 10 + k, style=style)
        print(f"  Bild Szene {i + 1}.{k + 1} fertig", flush=True)
