#!/usr/bin/env python3
"""Wertet den Kanal aus: Aufrufe, Wiedergabedauer, Absprungstellen (welche Szene!), Kommentare.

Braucht einen Refresh-Token mit den Berechtigungen youtube + yt-analytics.readonly.
Schreibt analytics/JJJJ-MM-TT.md (lesbarer Bericht) und analytics/JJJJ-MM-TT.json (Rohdaten).
"""
import json
import sys
from datetime import date
from pathlib import Path

import requests

sys.path.insert(0, str(Path(__file__).parent))
from upload import access_token  # noqa: E402

API = "https://www.googleapis.com/youtube/v3"
ANA = "https://youtubeanalytics.googleapis.com/v2/reports"


def get(url, auth, **params):
    r = requests.get(url, headers=auth, params=params, timeout=60)
    if r.status_code != 200:
        print(f"Hinweis {r.status_code} bei {url.split('/')[-1]}: {r.text[:200]}")
        return {}
    return r.json()


def iso_secs(d):
    import re
    m = re.match(r"PT(?:(\d+)H)?(?:(\d+)M)?(?:(\d+)S)?", d or "")
    h, mi, s = (int(x) if x else 0 for x in m.groups()) if m else (0, 0, 0)
    return h * 3600 + mi * 60 + s


def episode_index():
    """video_id -> (episodenordner, art, shortnummer)"""
    idx = {}
    for up in Path("episodes").glob("*/uploaded.json"):
        u = json.loads(up.read_text())
        idx[u["video_id"]] = (up.parent, "video", 0)
        for n, s in enumerate(u.get("shorts", []), 1):
            idx[s.rsplit("/", 1)[-1]] = (up.parent, "short", n)
    return idx


def scene_at(ep_dir, t):
    tl = ep_dir / "timeline.json"
    if not tl.exists():
        return None
    times = json.loads(tl.read_text())["scenes"]
    ep = json.loads((ep_dir / "episode.json").read_text(encoding="utf-8"))
    for i, (a, b) in enumerate(times):
        if a <= t < b:
            return i + 1, ep["scenes"][i]["text"]
    return None


def main():
    auth = {"Authorization": f"Bearer {access_token()}"}
    today = date.today().isoformat()
    ch = get(f"{API}/channels", auth, part="contentDetails,statistics", mine="true")
    if not ch.get("items"):
        sys.exit("Kanal nicht lesbar – hat der Token die Berechtigung 'youtube'?")
    stats = ch["items"][0]["statistics"]
    uploads = ch["items"][0]["contentDetails"]["relatedPlaylists"]["uploads"]
    ids, token = [], None
    while True:
        pl = get(f"{API}/playlistItems", auth, part="contentDetails", playlistId=uploads,
                 maxResults=50, **({"pageToken": token} if token else {}))
        ids += [i["contentDetails"]["videoId"] for i in pl.get("items", [])]
        token = pl.get("nextPageToken")
        if not token:
            break
    idx = episode_index()
    videos = []
    for chunk in [ids[i:i + 50] for i in range(0, len(ids), 50)]:
        v = get(f"{API}/videos", auth, part="snippet,status,contentDetails,statistics", id=",".join(chunk))
        videos += v.get("items", [])

    report = {"datum": today, "kanal": stats, "videos": []}
    for v in videos:
        vid = v["id"]
        if v["status"]["privacyStatus"] != "public":
            continue
        dur = iso_secs(v["contentDetails"]["duration"])
        ep_dir, kind, n = idx.get(vid, (None, "short" if dur <= 180 else "video", 0))
        row = {"id": vid, "titel": v["snippet"]["title"], "art": kind, "dauer_s": dur,
               "veroeffentlicht": v["snippet"]["publishedAt"][:10], "statistik": v.get("statistics", {}),
               "episode": str(ep_dir) if ep_dir else None}
        base = dict(ids="channel==MINE", startDate="2020-01-01", endDate=today, filters=f"video=={vid}")
        m = get(ANA, auth, metrics="views,estimatedMinutesWatched,averageViewDuration,averageViewPercentage,"
                                   "subscribersGained,likes,comments,shares", **base)
        if m.get("rows"):
            row["kennzahlen"] = dict(zip([h["name"] for h in m["columnHeaders"]], m["rows"][0]))
        ret = get(ANA, auth, dimensions="elapsedVideoTimeRatio",
                  metrics="audienceWatchRatio,relativeRetentionPerformance", **base)
        curve = ret.get("rows", [])
        if curve:
            row["kurve"] = [[round(r[0], 2), round(r[1], 3)] for r in curve]
            # groesste Abfaelle finden und auf Szenen abbilden
            drops = []
            for a, b in zip(curve, curve[1:]):
                drops.append((a[1] - b[1], b[0]))
            drops.sort(reverse=True)
            row["absprung"] = []
            for d, ratio in drops[:4]:
                t = ratio * dur
                info = {"zeit_s": round(t), "verlust": round(d, 3)}
                if ep_dir and kind == "video":
                    sc = scene_at(ep_dir, t)
                    if sc:
                        info["szene"], info["text"] = sc
                row["absprung"].append(info)
            row["nach_30s"] = next((round(r[1], 3) for r in curve if r[0] * dur >= 30), None)
        cm = get(f"{API}/commentThreads", auth, part="snippet", videoId=vid, maxResults=50,
                 order="relevance", textFormat="plainText")
        row["kommentare"] = [c["snippet"]["topLevelComment"]["snippet"]["textDisplay"][:300]
                             for c in cm.get("items", [])]
        report["videos"].append(row)

    out = Path("analytics")
    out.mkdir(exist_ok=True)
    (out / f"{today}.json").write_text(json.dumps(report, ensure_ascii=False, indent=1), encoding="utf-8")
    md = [f"# Kanal-Auswertung {today}", "",
          f"Abonnenten: {stats.get('subscriberCount')} · Aufrufe gesamt: {stats.get('viewCount')} · "
          f"Videos: {stats.get('videoCount')}", ""]
    for r in sorted(report["videos"], key=lambda x: x["veroeffentlicht"], reverse=True):
        k = r.get("kennzahlen", {})
        md += [f"## {r['titel']} ({r['art']}, {r['veroeffentlicht']})",
               f"- Aufrufe: {k.get('views', r['statistik'].get('viewCount'))} · Ø gesehen: "
               f"{k.get('averageViewPercentage', '–')} % ({k.get('averageViewDuration', '–')} s von {r['dauer_s']} s) · "
               f"Abos: +{k.get('subscribersGained', 0)} · Likes: {k.get('likes', '–')} · Teilen: {k.get('shares', '–')}"]
        if r.get("nach_30s") is not None:
            md.append(f"- Nach 30 Sekunden noch dabei: {round(r['nach_30s'] * 100)} %")
        for a in r.get("absprung", []):
            s = f"- Absprung bei {a['zeit_s']} s (−{round(a['verlust'] * 100)} %)"
            if "szene" in a:
                s += f" – Szene {a['szene']}: „{a['text'][:140]}“"
            md.append(s)
        if r["kommentare"]:
            md.append("- Kommentare: " + " | ".join(c.replace("\n", " ") for c in r["kommentare"][:10]))
        md.append("")
    if not report["videos"]:
        md.append("Noch keine öffentlichen Videos mit Daten.")
    (out / f"{today}.md").write_text("\n".join(md), encoding="utf-8")
    (out / "LATEST.md").write_text("\n".join(md), encoding="utf-8")
    print("\n".join(md))


if __name__ == "__main__":
    main()
