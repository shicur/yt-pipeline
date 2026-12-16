#!/usr/bin/env python3
"""Laedt ein fertiges Video als PRIVAT auf YouTube hoch (zur Freigabe in der YouTube-App).

Benoetigt die GitHub-Secrets YT_CLIENT_ID, YT_CLIENT_SECRET, YT_REFRESH_TOKEN.
Aufruf: python pipeline/upload.py episodes/<ordner>
Schreibt danach episodes/<ordner>/uploaded.json (damit nichts doppelt hochgeladen wird).
"""
import json
import os
import sys
from datetime import datetime, timezone
from pathlib import Path

import requests


def access_token():
    r = requests.post("https://oauth2.googleapis.com/token", timeout=30, data={
        "client_id": os.environ["YT_CLIENT_ID"].strip(),
        "client_secret": os.environ["YT_CLIENT_SECRET"].strip(),
        "refresh_token": os.environ["YT_REFRESH_TOKEN"].strip().strip('"'),
        "grant_type": "refresh_token",
    })
    if r.status_code != 200:
        sys.exit(f"Google-Anmeldung fehlgeschlagen: {r.text}")
    return r.json()["access_token"]


def _send(video, meta, auth):
    size = video.stat().st_size
    init = requests.post(
        "https://www.googleapis.com/upload/youtube/v3/videos",
        params={"uploadType": "resumable", "part": "snippet,status"},
        headers={**auth, "Content-Type": "application/json; charset=UTF-8",
                 "X-Upload-Content-Type": "video/mp4", "X-Upload-Content-Length": str(size)},
        data=json.dumps(meta), timeout=60)
    if init.status_code != 200:
        sys.exit(f"Upload-Start fehlgeschlagen: {init.text}")
    with open(video, "rb") as fh:
        put = requests.put(init.headers["Location"], data=fh, timeout=3600,
                           headers={**auth, "Content-Type": "video/mp4"})
    if put.status_code not in (200, 201):
        sys.exit(f"Upload fehlgeschlagen: {put.text}")
    return put.json()["id"]


def upload(ep_dir: Path):
    ep = json.loads((ep_dir / "episode.json").read_text(encoding="utf-8"))
    video = ep_dir / "build" / "video.mp4"
    token = access_token()
    auth = {"Authorization": f"Bearer {token}"}

    description = ep.get("description", "").strip()
    short = ep.get("format") == "short"
    K = json.loads(Path("kanal.json").read_text(encoding="utf-8")) if Path("kanal.json").exists() else {}
    if ep.get("visual", K.get("visual", "stock")) == "stock":
        # Credits vor die Hashtag-Zeile setzen, damit die Hashtags am Ende bleiben
        lines = description.split("\n")
        if lines and lines[-1].lstrip().startswith("#"):
            description = "\n".join(lines[:-1]).rstrip() + "\nVideomaterial: Pixabay (pixabay.com)\n\n" + lines[-1]
        else:
            description += "\n\nVideomaterial: Pixabay (pixabay.com)"
    title = ep["title"][:100]
    if short and "#shorts" not in title.lower():
        title = ep["title"][:88] + " #shorts"
    meta = {
        "snippet": {
            "title": title,
            "description": description[:4900],
            "tags": ep.get("tags", [])[:30],
            "categoryId": str(ep.get("category_id", 27)),  # 27 = Bildung
            "defaultLanguage": "de",
            "defaultAudioLanguage": "de",
        },
        "status": {
            "privacyStatus": "private",          # Freigabe machst du in der YouTube-App
            "selfDeclaredMadeForKids": False,
            "containsSyntheticMedia": True,      # KI-Stimme offenlegen
        },
    }
    vid = _send(video, meta, auth)
    print(f"Hochgeladen (privat): https://youtu.be/{vid}")

    thumb = ep_dir / "build" / "thumbnail.jpg"
    if thumb.exists() and not short:
        t = requests.post("https://www.googleapis.com/upload/youtube/v3/thumbnails/set",
                          params={"videoId": vid}, headers={**auth, "Content-Type": "image/jpeg"},
                          data=thumb.read_bytes(), timeout=120)
        if t.status_code != 200:
            print(f"Hinweis: Thumbnail nicht gesetzt ({t.status_code}): {t.text[:300]}")

    # Shorts (privat), verweisen aufs ganze Video
    shorts = []
    for n, sp in enumerate(ep.get("shorts", []), 1):
        f = ep_dir / "build" / "shorts" / f"short_{n}.mp4"
        if not f.exists():
            continue
        title = (sp.get("title") or ep["title"])[:60] + " #shorts"
        tags_line = " ".join(sp.get("hashtags", []))
        smeta = {"snippet": {**meta["snippet"], "title": title,
                             "description": f"Die ganze Geschichte: https://youtu.be/{vid}\n\n"
                                            + ep.get("description", "")[:3000] + "\n\n#shorts " + tags_line},
                 "status": meta["status"]}
        sid = _send(f, smeta, auth)
        print(f"Short {n} hochgeladen (privat): https://youtu.be/{sid}")
        shorts.append(f"https://youtu.be/{sid}")

    if short:
        # Fertiger Text fuer TikTok / Instagram (zum Kopieren)
        cap = ep.get("social_caption") or ep.get("title", "")
        tags = " ".join(ep.get("social_hashtags") or ep.get("hashtags", []))
        (ep_dir / "build" / "social.txt").write_text(f"{cap}\n\n{tags}".strip() + "\n", encoding="utf-8")

    (ep_dir / "uploaded.json").write_text(json.dumps({
        "shorts": shorts,
        "video_id": vid, "url": f"https://youtu.be/{vid}",
        "uploaded_at": datetime.now(timezone.utc).isoformat()}, indent=2))


if __name__ == "__main__":
    upload(Path(sys.argv[1]))
