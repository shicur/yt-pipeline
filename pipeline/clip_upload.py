#!/usr/bin/env python3
"""Laedt die fertigen Clips eines Auftrags PRIVAT auf YouTube hoch und schreibt die Texte fuer TikTok/Instagram.

Aufruf: python pipeline/clip_upload.py clips/<auftrag>
Ergebnis: build/clip_N.txt (Text zum Kopieren), uploaded.json
"""
import json
import sys
from datetime import datetime, timezone
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
import upload  # noqa: E402
from upload import access_token  # noqa: E402


def _send_soft(f, meta, auth):
    """Wie upload._send, aber bei YouTube-Tageslimit None statt Abbruch."""
    try:
        return upload._send(f, meta, auth)
    except SystemExit as e:
        if "uploadLimitExceeded" in str(e) or "exceeded the number of videos" in str(e):
            print("Hinweis: YouTube-Tageslimit erreicht, Rest nur als Download")
            return None
        raise


def main(d: Path):
    spec = json.loads((d / "clips.json").read_text(encoding="utf-8"))
    auth = {"Authorization": f"Bearer {access_token()}"}
    done, limit = [], False
    for n, c in enumerate(spec["clips"], 1):
        f = d / "build" / f"clip_{n}.mp4"
        if not f.exists():
            continue
        tags = " ".join(c.get("hashtags", []))
        caption = c.get("caption") or c.get("title", "")
        (d / "build" / f"clip_{n}.txt").write_text(f"{caption}\n\n{tags}".strip() + "\n", encoding="utf-8")
        title = (c.get("title") or c.get("hook") or "Clip")[:88]
        if "#shorts" not in title.lower():
            title += " #shorts"
        desc = caption + ("\n\n" + spec["credit"] if spec.get("credit") else "") + "\n\n" + tags
        meta = {"snippet": {"title": title, "description": desc[:4900], "categoryId": "24",
                            "tags": [t.lstrip("#") for t in c.get("hashtags", [])][:15],
                            "defaultLanguage": "de", "defaultAudioLanguage": "de"},
                "status": {"privacyStatus": "private", "selfDeclaredMadeForKids": False}}
        if c.get("yt_url"):  # schon frueher hochgeladen
            done.append({"clip": n, "title": c.get("title", ""), "url": c["yt_url"]})
            continue
        vid = None if limit else _send_soft(f, meta, auth)
        if vid is None:
            limit = True
            continue
        print(f"Clip {n} hochgeladen (privat): https://youtu.be/{vid}")
        done.append({"clip": n, "title": c.get("title", ""), "url": f"https://youtu.be/{vid}"})
    (d / "uploaded.json").write_text(json.dumps({"clips": done, "uploaded_at":
                                                 datetime.now(timezone.utc).isoformat()}, indent=2))


if __name__ == "__main__":
    main(Path(sys.argv[1]))
