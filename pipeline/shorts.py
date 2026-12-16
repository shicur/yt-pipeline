#!/usr/bin/env python3
"""Schneidet aus dem fertigen Video automatisch Shorts (Hochformat, mit grossen Untertiteln).

episode.json kann enthalten:
  "shorts": [{"from": 1, "to": 9, "title": "...", "end_text": "..."}]
  (Szenennummern ab 1, Ziel 25-55 Sekunden)
Ergebnis: episodes/<ordner>/build/shorts/short_1.mp4, ...
"""
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from render import SCENE_GAP, run, write_srt  # noqa: E402

SW, SH = 1080, 1920
MAX_LEN = 58.0


def build_shorts(ep_dir: Path):
    ep = json.loads((ep_dir / "episode.json").read_text(encoding="utf-8"))
    specs = ep.get("shorts", [])
    if not specs:
        print("Keine Shorts definiert.")
        return []
    work = ep_dir / "build"
    times = json.loads((work / "timeline.json").read_text())["scenes"]
    video = work / "video.mp4"
    out_dir = work / "shorts"
    out_dir.mkdir(exist_ok=True)
    font = run(["fc-match", "-f", "%{file}", "DejaVu Sans:bold"]).strip()
    made = []
    for n, sp in enumerate(specs, 1):
        a, b = max(1, int(sp["from"])), min(len(times), int(sp["to"]))
        start, end = times[a - 1][0], times[b - 1][1]
        end = min(end, start + MAX_LEN)
        length = end - start
        # Untertitel nur fuer diesen Abschnitt, Zeiten relativ zum Short
        tl = []
        for i in range(a - 1, b):
            s0, s1 = times[i]
            if s0 >= end:
                break
            tl.append((s0 - start, min(s1, end) - s0 - SCENE_GAP, ep["scenes"][i]["text"]))
        t_end = max(0.0, length - 2.6)
        tl = [(s0, min(d, t_end - s0), txt) for s0, d, txt in tl if s0 < t_end - 0.3]
        srt = out_dir / f"short_{n}.srt"
        write_srt(tl, srt)
        style = ("FontName=DejaVu Sans,FontSize=15,Bold=1,PrimaryColour=&H00FFFFFF,"
                 "OutlineColour=&H00000000,BorderStyle=1,Outline=3,Shadow=0,Alignment=2,MarginV=95")
        end_txt = out_dir / f"short_{n}_end.txt"
        end_txt.write_text(sp.get("end_text", "Die ganze Geschichte:\nim Video auf CutSignal"), encoding="utf-8")
        vf = (f"crop=ih*9/16:ih,scale={SW}:{SH},"
              f"subtitles='{srt}':force_style='{style}',"
              f"drawbox=x=0:y=0:w=iw:h=ih:color=black@0.75:t=fill:enable='gte(t,{t_end:.2f})',"
              f"drawtext=fontfile='{font}':textfile='{end_txt}':fontsize=72:fontcolor=white:"
              f"x=(w-text_w)/2:y=(h-text_h)/2:line_spacing=18:enable='gte(t,{t_end:.2f})',"
              "format=yuv420p")
        out = out_dir / f"short_{n}.mp4"
        run(["ffmpeg", "-y", "-ss", f"{start:.3f}", "-i", str(video), "-t", f"{length:.3f}",
             "-vf", vf, "-af", "afade=t=out:st=%.2f:d=0.6" % max(0, length - 0.6),
             "-c:v", "libx264", "-preset", "veryfast", "-crf", "21",
             "-c:a", "aac", "-b:a", "160k", "-movflags", "+faststart", str(out)])
        print(f"Short {n}: Szenen {a}-{b}, {length:.0f}s -> {out}")
        made.append(out)
    return made


if __name__ == "__main__":
    build_shorts(Path(sys.argv[1]))
