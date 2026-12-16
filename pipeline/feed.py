#!/usr/bin/env python3
"""Traegt einen fertigen Short oben in SHORTS.md ein (Download-Link + Text zum Kopieren).

Aufruf: python pipeline/feed.py <episodenordner> <download_url>
SHORTS.md ist die Liste, aus der du die Videos fuer TikTok und Instagram aufs Handy holst.
"""
import json
import sys
from datetime import datetime, timezone, timedelta
from pathlib import Path

HEAD = ("# Shorts zum Posten\n\n"
        "Neueste oben. **Download** antippen → Video in Dateien/Fotos sichern → in TikTok bzw. "
        "Instagram hochladen → Text darunter kopieren und einfügen.\n\n"
        "YouTube lädt automatisch (privat) hoch – dort nur freigeben.\n\n---\n")


def main(ep_dir: Path, url: str):
    ep = json.loads((ep_dir / "episode.json").read_text(encoding="utf-8"))
    up = json.loads((ep_dir / "uploaded.json").read_text(encoding="utf-8"))
    social = (ep_dir / "build" / "social.txt").read_text(encoding="utf-8").strip()
    when = datetime.now(timezone(timedelta(hours=1))).strftime("%d.%m.%Y %H:%M")
    entry = (f"\n## {ep['title']}\n{when} · [▶ YouTube (privat)]({up['url']}) · "
             f"[⬇ Download]({url})\n\n```\n{social}\n```\n")
    f = Path("SHORTS.md")
    body = f.read_text(encoding="utf-8")[len(HEAD):] if f.exists() and f.read_text(encoding="utf-8").startswith(HEAD) else ""
    f.write_text(HEAD + entry + body, encoding="utf-8")


def clips(d: Path, base_url: str):
    """Clip-Auftrag: ein Eintrag pro Clip. base_url + clip_N.mp4 = Download."""
    spec = json.loads((d / "clips.json").read_text(encoding="utf-8"))
    up = {c["clip"]: c["url"] for c in json.loads((d / "uploaded.json").read_text(encoding="utf-8"))["clips"]}
    when = datetime.now(timezone(timedelta(hours=1))).strftime("%d.%m.%Y %H:%M")
    entries = ""
    for n, c in enumerate(spec["clips"], 1):
        txt = (d / "build" / f"clip_{n}.txt").read_text(encoding="utf-8").strip()
        yt = f"[▶ YouTube (privat)]({up[n]}) · " if n in up else ""
        entries += (f"\n## {c.get('title') or c.get('hook')}\n{when} · {yt}"
                    f"[⬇ Download]({base_url}{d.name}-clip_{n}.mp4)\n\n```\n{txt}\n```\n")
    f = Path("SHORTS.md")
    old = f.read_text(encoding="utf-8") if f.exists() else ""
    body = old[len(HEAD):] if old.startswith(HEAD) else ""
    f.write_text(HEAD + entries + body, encoding="utf-8")


if __name__ == "__main__":
    if sys.argv[1] == "--clips":
        clips(Path(sys.argv[2]), sys.argv[3])
    else:
        main(Path(sys.argv[1]), sys.argv[2])
