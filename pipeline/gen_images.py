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
    per_img = float(K.get("sekunden_pro_bild_short", 2.8)) if ep.get("format") == "short" else SECS_PER_IMAGE
    jobs = []
    for i, sc in enumerate(ep["scenes"]):
        secs = len(sc["text"].split()) / WORDS_PER_SEC + 0.2
        n = max(1, math.ceil(secs / per_img - 0.25))
        prompts = sc.get("images") or [sc.get("image") or sc["search"]]
        for k in range(n):
            jobs.append((i, k, prompts[k % len(prompts)]))
    return jobs


PER_IMAGE_TIMEOUT = 480  # Sekunden; normal ~120 s pro Bild


def _worker(conn, style, size):
    """Eigener Prozess: laedt das Modell einmal und rechnet Bilder auf Zuruf."""
    import torch
    torch.set_flush_denormal(True)  # verhindert extrem langsame Rechenpfade
    from images import generate
    while True:
        job = conn.recv()
        if job is None:
            return
        prompt, out, seed = job
        try:
            generate(prompt, out, seed=seed, style=style, width=size[0], height=size[1])
            conn.send("ok")
        except Exception as e:  # noqa
            conn.send(f"fehler: {e}")


class Rechner:
    def __init__(self, style, size=(768, 432)):
        self.size = size
        import multiprocessing as mp
        self.mp, self.style, self.p = mp.get_context("spawn"), style, None

    def start(self):
        a, b = self.mp.Pipe()
        self.conn = a
        self.p = self.mp.Process(target=_worker, args=(b, self.style, self.size), daemon=True)
        self.p.start()

    def bild(self, prompt, out, seed, timeout):
        if self.p is None or not self.p.is_alive():
            self.start()
        self.conn.send((prompt, str(out), seed))
        if self.conn.poll(timeout):
            return self.conn.recv() == "ok"
        self.p.kill()  # haengt -> abschiessen, naechster Versuch startet neu
        self.p.join()
        self.p = None
        return False

    def stop(self):
        if self.p and self.p.is_alive():
            self.conn.send(None)
            self.p.join(30)


if __name__ == "__main__":
    import shutil
    ep_dir, part, parts = Path(sys.argv[1]), int(sys.argv[2]), int(sys.argv[3])
    ep = json.loads((ep_dir / "episode.json").read_text(encoding="utf-8"))
    from images import STYLES
    st = ep.get("style", K.get("stil", "graphic_novel"))
    style = STYLES.get(st, st)
    out = ep_dir / "build" / "images"
    out.mkdir(parents=True, exist_ok=True)
    jobs = plan(ep)
    mine = [j for idx, j in enumerate(jobs) if idx % parts == part]
    print(f"Teil {part + 1}/{parts}: {len(mine)} von {len(jobs)} Bildern", flush=True)
    r = Rechner(style, (432, 768) if ep.get("format") == "short" else (768, 432))
    failed = []
    for i, k, prompt in mine:
        f = out / f"img_{i:03d}_{k:02d}.jpg"
        if f.exists():
            continue  # bei Neustart schon fertige Bilder ueberspringen
        ok = False
        for v, seed in enumerate([1000 + i * 10 + k, 77000 + i * 10 + k, 991000 + i * 10 + k]):
            # erster Versuch mit Modell-Ladezeit -> mehr Luft
            if r.bild(prompt, f, seed, PER_IMAGE_TIMEOUT + (300 if r.p is None else 0)):
                ok = True
                break
            print(f"  Bild Szene {i + 1}.{k + 1}: Versuch {v + 1} haengt/fehlt, anderer Seed", flush=True)
        if ok:
            print(f"  Bild Szene {i + 1}.{k + 1} fertig", flush=True)
        else:
            failed.append(f)
    r.stop()
    # Notloesung: nie das ganze Video blockieren -> Nachbarbild derselben Szene/Episode nehmen
    for f in failed:
        cands = sorted(out.glob(f.name[:8] + "*.jpg")) or sorted(out.glob("img_*.jpg"))
        if cands:
            shutil.copy(cands[0], f)
            print(f"  {f.name}: ersetzt durch {cands[0].name}", flush=True)
        else:
            print(f"  {f.name}: kein Ersatz moeglich", flush=True)
