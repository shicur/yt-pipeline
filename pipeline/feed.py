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


if __name__ == "__main__":
    main(Path(sys.argv[1]), sys.argv[2])
