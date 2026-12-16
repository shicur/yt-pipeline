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


def upload(ep_dir: Path):
    ep = json.loads((ep_dir / "episode.json").read_text(encoding="utf-8"))
    video = ep_dir / "build" / "video.mp4"
    token = access_token()
    auth = {"Authorization": f"Bearer {token}"}

    description = ep.get("description", "").strip()
    description += "\n\nVideomaterial: Pixabay (pixabay.com)"
    meta = {
        "snippet": {
            "title": ep["title"][:100],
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
    vid = put.json()["id"]
    print(f"Hochgeladen (privat): https://youtu.be/{vid}")

    thumb = ep_dir / "build" / "thumbnail.jpg"
    if thumb.exists():
        t = requests.post("https://www.googleapis.com/upload/youtube/v3/thumbnails/set",
                          params={"videoId": vid}, headers={**auth, "Content-Type": "image/jpeg"},
                          data=thumb.read_bytes(), timeout=120)
        if t.status_code != 200:
            print("Hinweis: Thumbnail nicht gesetzt (Kanal evtl. noch nicht per Telefon "
                  "verifiziert). Video ist trotzdem hochgeladen.")

    (ep_dir / "uploaded.json").write_text(json.dumps({
        "video_id": vid, "url": f"https://youtu.be/{vid}",
        "uploaded_at": datetime.now(timezone.utc).isoformat()}, indent=2))


if __name__ == "__main__":
    upload(Path(sys.argv[1]))
