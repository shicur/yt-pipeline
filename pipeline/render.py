#!/usr/bin/env python3
"""Baut aus einer episode.json ein fertiges YouTube-Video.

Ablauf pro Szene:
  1. Sprechertext -> Piper TTS (kostenlos, offline) -> WAV
  2. Suchbegriff -> Pexels-Stockvideos (kostenlos) -> Clips, zugeschnitten auf die Szenenlaenge
Danach: alles zusammenfuegen, Untertitel einbrennen, Thumbnail erzeugen.

Aufruf:  python pipeline/render.py episodes/<ordner>
Ergebnis: episodes/<ordner>/build/video.mp4 und thumbnail.jpg

Testmodus (ohne Internet/Piper):  DRY_RUN=1 python pipeline/render.py <ordner>
"""
import json
import os
import random
import re
import shutil
import subprocess
import sys
import textwrap
from pathlib import Path

W, H, FPS = 1920, 1080, 30
SCENE_GAP = 0.2        # Pause zwischen Szenen (Sekunden)
DRY = os.environ.get("DRY_RUN") == "1"
PIPER_BIN = os.environ.get("PIPER_BIN", "piper/piper")
PIPER_MODEL = os.environ.get("PIPER_MODEL", "voices/de_DE-thorsten-high.onnx")
PEXELS_KEY = os.environ.get("PEXELS_API_KEY", "")
FONT = os.environ.get("SUB_FONT", "DejaVu Sans")


def kanal():
    p = Path(__file__).resolve().parent.parent / "kanal.json"
    try:
        return json.loads(p.read_text(encoding="utf-8"))
    except Exception:
        return {}


K = kanal()
MAX_SHOT_IMG = float(K.get("sekunden_pro_bild", 5.0))
MAX_SHOT = float(K.get("sekunden_pro_clip", 3.5))


def run(cmd, **kw):
    r = subprocess.run(cmd, capture_output=True, text=True, **kw)
    if r.returncode != 0:
        sys.stderr.write(r.stderr[-3000:])
        raise RuntimeError(f"Befehl fehlgeschlagen: {cmd[0]}")
    return r.stdout


def duration(path):
    out = run(["ffprobe", "-v", "error", "-show_entries", "format=duration",
               "-of", "default=nw=1:nk=1", str(path)])
    return float(out.strip())


# ---------- Stimme ----------
def tts(text, out_wav):
    if os.environ.get("TTS_ENGINE") == "chatterbox" and not DRY:
        sys.path.insert(0, str(Path(__file__).parent))
        from tts_chatterbox import synth
        synth(text, out_wav)
        return
    if DRY:
        secs = max(1.5, len(text) / 14.0)   # grobe Sprechgeschwindigkeit
        run(["ffmpeg", "-y", "-f", "lavfi", "-i", f"sine=frequency=220:duration={secs}",
             "-ar", "22050", "-ac", "1", str(out_wav)])
        return
    r = subprocess.run([PIPER_BIN, "--model", PIPER_MODEL, "--output_file", str(out_wav),
                        "--sentence_silence", "0.2", "--length_scale", "1.0",
                        "--noise_scale", "0.667", "--noise_w", "0.8"],
                       input=text, capture_output=True, text=True)
    if r.returncode != 0 or not Path(out_wav).exists():
        sys.stderr.write(r.stderr[-2000:])
        raise RuntimeError("Piper TTS fehlgeschlagen")


# ---------- Stockvideos ----------
_used_ids = set()


def pexels_clips(query, n, dest_dir):
    """Laedt bis zu n unterschiedliche Querformat-Clips zum Suchbegriff."""
    import requests
    hdr = {"Authorization": PEXELS_KEY}
    found = []
    for q in [query, " ".join(query.split()[:2]), "abstract background"]:
        resp = requests.get("https://api.pexels.com/videos/search", headers=hdr, timeout=30,
                            params={"query": q, "orientation": "landscape", "per_page": 30})
        resp.raise_for_status()
        vids = [v for v in resp.json().get("videos", []) if v["id"] not in _used_ids]
        for v in vids:
            files = [f for f in v["video_files"]
                     if f.get("width") and f["width"] >= 1280 and f.get("file_type") == "video/mp4"]
            if not files:
                continue
            best = min(files, key=lambda f: abs(f["width"] - W))
            _used_ids.add(v["id"])
            found.append((v["id"], best["link"]))
            if len(found) >= n:
                break
        if len(found) >= n:
            break
    paths = []
    for vid, link in found:
        p = dest_dir / f"pexels_{vid}.mp4"
        if not p.exists():
            with requests.get(link, stream=True, timeout=120) as r:
                r.raise_for_status()
                with open(p, "wb") as fh:
                    for chunk in r.iter_content(1 << 20):
                        fh.write(chunk)
        paths.append(p)
    return paths


PIXABAY_KEY = os.environ.get("PIXABAY_API_KEY", "")


def pixabay_clips(query, n, dest_dir):
    """Wie pexels_clips, aber ueber die kostenlose Pixabay-API."""
    import requests
    found = []
    for q in [query, " ".join(query.split()[:2]), "nature landscape"]:
        resp = requests.get("https://pixabay.com/api/videos/", timeout=30, params={
            "key": PIXABAY_KEY, "q": q[:100], "per_page": 50, "safesearch": "true"})
        resp.raise_for_status()
        hits = [h for h in resp.json().get("hits", []) if h["id"] not in _used_ids]
        for h in hits:
            v = h.get("videos", {})
            best = next((v[s] for s in ("large", "medium")
                         if v.get(s, {}).get("url") and v[s].get("width", 0) >= 1280), None)
            if not best:
                continue
            _used_ids.add(h["id"])
            found.append((h["id"], best["url"]))
            if len(found) >= n:
                break
        if len(found) >= n:
            break
    paths = []
    for vid, link in found:
        p = dest_dir / f"pixabay_{vid}.mp4"
        if not p.exists():
            with requests.get(link, stream=True, timeout=120) as r:
                r.raise_for_status()
                with open(p, "wb") as fh:
                    for chunk in r.iter_content(1 << 20):
                        fh.write(chunk)
        paths.append(p)
    return paths


def stock_clips(query, n, dest_dir):
    if PIXABAY_KEY:
        return pixabay_clips(query, n, dest_dir)
    if PEXELS_KEY:
        return pexels_clips(query, n, dest_dir)
    raise RuntimeError("Kein Stockvideo-Schluessel: GitHub-Secret PIXABAY_API_KEY fehlt.")


def dummy_clips(n, dest_dir, tag):
    paths = []
    for i in range(n):
        p = dest_dir / f"dummy_{tag}_{i}.mp4"
        hue = random.randint(0, 360)
        run(["ffmpeg", "-y", "-f", "lavfi", "-i", f"testsrc2=size=1280x720:rate=30:duration=8",
             "-vf", f"hue=h={hue}", "-pix_fmt", "yuv420p", str(p)])
        paths.append(p)
    return paths


FX = {
    # ruhig-unheimlich: dunkler, entsaettigt, Vignette
    "dark": "eq=brightness=-0.08:contrast=1.12:saturation=0.55,vignette=PI/4",
    # traumartig: weich, Nachzieheffekt, leicht ueberstrahlt
    "dream": "lagfun=decay=0.94,gblur=sigma=2.2,eq=brightness=0.03:saturation=0.8,vignette=PI/5",
    # Wahrnehmung kippt: Farbverschiebung, Koernung, leichtes Pulsieren
    "distort": ("rgbashift=rh=-6:bh=6,noise=alls=14:allf=t,"
                "eq=saturation=1.25:contrast=1.1,vignette=angle='PI/4+0.08*sin(2*PI*t)'"),
    # Signalstoerung: harte Farbverschiebung + Rauschen + Flackern
    "glitch": ("rgbashift=rh=-14:gv=4:bh=14,noise=alls=28:allf=t+u,"
               "eq=brightness='0.06*sin(37*t)':contrast=1.2:eval=frame,vignette=PI/4"),
    # Tunnelblick: starke Vignette, Mitte scharf, Rand verschwimmt
    "tunnel": "vignette=angle=PI/2.6,eq=saturation=0.7:contrast=1.08",
}


def make_image_shot(img, secs, out, fx=None, variant=0):
    """Standbild animieren: langsame Kamerafahrt/Zoom (Ken-Burns), dann Effekt."""
    frames = max(1, int(round(secs * FPS)))
    moves = [  # (zoom-ausdruck, x, y)
        ("1+0.10*on/{n}", "iw/2-(iw/zoom/2)", "ih/2-(ih/zoom/2)"),            # rein in die Mitte
        ("1.10-0.10*on/{n}", "iw/2-(iw/zoom/2)", "ih/2-(ih/zoom/2)"),         # raus
        ("1.08", "(iw-iw/zoom)*on/{n}", "ih/2-(ih/zoom/2)"),                  # Schwenk nach rechts
        ("1.08", "(iw-iw/zoom)*(1-on/{n})", "ih/2-(ih/zoom/2)"),              # Schwenk nach links
    ]
    z, x, y = moves[variant % len(moves)]
    big = "2160:3840" if H > W else "3840:2160"
    vf = (f"scale={big}:flags=lanczos,"
          f"zoompan=z='{z.format(n=frames)}':x='{x.format(n=frames)}':y='{y.format(n=frames)}':"
          f"d={frames}:s={W}x{H}:fps={FPS},eq=contrast=1.03")
    if fx and fx in FX:
        vf += "," + FX[fx]
    vf += ",format=yuv420p"
    run(["ffmpeg", "-y", "-loop", "1", "-i", str(img), "-t", f"{secs:.3f}", "-vf", vf,
         "-c:v", "libx264", "-preset", "veryfast", "-crf", "22", "-r", str(FPS), str(out)])


def make_shot(src, secs, out, fx=None, w=W, h=H):
    """Clip auf Laenge bringen (bei Bedarf loopen), zuschneiden, einheitlicher Look + optionaler Effekt."""
    vf = (f"scale={w}:{h}:force_original_aspect_ratio=increase,crop={w}:{h},"
          f"fps={FPS},eq=contrast=1.04:saturation=0.92")
    if fx and fx in FX:
        vf += "," + FX[fx]
    vf += ",format=yuv420p"
    run(["ffmpeg", "-y", "-stream_loop", "-1", "-i", str(src), "-t", f"{secs:.3f}",
         "-vf", vf, "-an", "-c:v", "libx264", "-preset", "veryfast", "-crf", "22",
         "-r", str(FPS), str(out)])


# ---------- Untertitel ----------
def fmt_ts(t):
    h, rem = divmod(t, 3600)
    m, s = divmod(rem, 60)
    return f"{int(h):02d}:{int(m):02d}:{s:06.3f}".replace(".", ",")


def subtitle_chunks(text, max_words=7):
    """Erst nach Saetzen trennen, dann jeden Satz in gleich grosse Haeppchen."""
    chunks = []
    for sent in re.split(r"(?<=[.!?])\s+", text.strip()):
        words = sent.split()
        if not words:
            continue
        n = -(-len(words) // max_words)          # aufrunden
        size = -(-len(words) // n)
        chunks += [" ".join(words[i:i + size]) for i in range(0, len(words), size)]
    return chunks


def write_srt(timeline, path, max_words=7):
    """timeline: Liste (start, dauer, text). Zeit wird nach Zeichenanzahl verteilt."""
    idx, lines = 1, []
    for start, dur, text in timeline:
        chunks = subtitle_chunks(text, max_words)
        total = sum(len(c) for c in chunks) or 1
        t = start
        for c in chunks:
            d = dur * len(c) / total
            lines += [str(idx), f"{fmt_ts(t)} --> {fmt_ts(t + d)}", c, ""]
            idx += 1
            t += d
    path.write_text("\n".join(lines), encoding="utf-8")


# ---------- Thumbnail ----------
def make_thumbnail(video, title, out):
    t = min(20.0, duration(video) / 3)
    frame = out.with_name("thumb_frame.jpg")
    run(["ffmpeg", "-y", "-ss", f"{t}", "-i", str(video), "-frames:v", "1", "-vf",
         "scale=1280:720", str(frame)])
    wrapped = textwrap.fill(title.upper(), width=18)
    txt = out.with_name("thumb_text.txt")
    txt.write_text(wrapped, encoding="utf-8")
    font = shutil.which("fc-match") and run(["fc-match", "-f", "%{file}", "DejaVu Sans:bold"]).strip()
    run(["ffmpeg", "-y", "-i", str(frame), "-vf",
         "eq=brightness=-0.15:saturation=1.3,"
         f"drawtext=fontfile='{font}':textfile='{txt}':fontsize=96:fontcolor=white:"
         "borderw=8:bordercolor=black:line_spacing=10:x=60:y=(h-text_h)/2",
         "-q:v", "2", str(out)])
    frame.unlink(missing_ok=True)
    txt.unlink(missing_ok=True)


# ---------- Hauptablauf ----------
def build(ep_dir: Path):
    ep = json.loads((ep_dir / "episode.json").read_text(encoding="utf-8"))
    work = ep_dir / "build"
    tmp = work / "tmp"
    tmp.mkdir(parents=True, exist_ok=True)
    random.seed(ep.get("title", ""))
    visual = ep.get("visual", K.get("visual", "stock"))
    short = ep.get("format") == "short"
    global W, H, SCENE_GAP
    if short:
        W, H, SCENE_GAP = 1080, 1920, 0.08   # Hochformat, hohes Tempo

    shots, audio_parts, timeline, overlays, scene_times = [], [], [], [], []
    t = 0.0
    gap = tmp / "gap.wav"
    run(["ffmpeg", "-y", "-f", "lavfi", "-i", "anullsrc=r=44100:cl=mono", "-t", str(SCENE_GAP), str(gap)])

    for i, sc in enumerate(ep["scenes"]):
        print(f"Szene {i + 1}/{len(ep['scenes'])}: {sc.get('search') or sc.get('image', '')[:60]}", flush=True)
        raw = tmp / f"s{i:03d}_raw.wav"
        cached = work / "audio" / f"s{i:03d}.wav"
        if cached.exists():
            shutil.copy(cached, raw)
        else:
            tts(sc["text"], raw)
        wav = tmp / f"s{i:03d}.wav"   # einheitlich 44,1 kHz mono, damit das Zusammenfuegen sauber ist
        run(["ffmpeg", "-y", "-i", str(raw), "-ar", "44100", "-ac", "1", str(wav)])
        secs = duration(wav) + SCENE_GAP
        audio_parts += [wav, gap]
        timeline.append((t, secs - SCENE_GAP, sc["text"]))
        scene_times.append((t, t + secs))
        if sc.get("overlay"):
            end = t + secs - 0.05 if short else min(t + secs - 0.2, t + 4.5)
            overlays.append((t + (0.1 if short else 0.3), end, sc["overlay"]))

        if visual == "images":
            # gezeichneter Stil: 1 Bild pro ~5 s, animiert
            imgs = sorted((work / "images").glob(f"img_{i:03d}_*.jpg"))
            if not imgs:
                if not DRY:
                    raise RuntimeError(f"Keine Bilder fuer Szene {i + 1} (gen_images.py vorher laufen lassen)")
                img = tmp / f"img_{i:03d}_00.jpg"
                run(["ffmpeg", "-y", "-f", "lavfi", "-i", f"testsrc2=size={'432x768' if short else '768x432'}",
                     "-frames:v", "1", str(img)])
                imgs = [img]
            n = len(imgs)
            per = secs / n
            for k, img in enumerate(imgs):
                out = tmp / f"shot_{i:03d}_{k:02d}.mp4"
                make_image_shot(img, per, out, fx=sc.get("fx"), variant=i + k)
                shots.append(out)
        else:
            n = max(1, int(secs // MAX_SHOT) + (1 if secs % MAX_SHOT > 1.2 else 0))
            clips = dummy_clips(n, tmp, i) if DRY else stock_clips(sc["search"], n, tmp)
            if not clips:
                raise RuntimeError(f"Keine Clips gefunden fuer: {sc['search']}")
            per = secs / n
            for k in range(n):
                out = tmp / f"shot_{i:03d}_{k:02d}.mp4"
                make_shot(clips[k % len(clips)], per, out, fx=sc.get("fx"))
                shots.append(out)
        t += secs

    # Ton zusammenfuegen
    alist = tmp / "audio.txt"
    alist.write_text("".join(f"file '{p.resolve()}'\n" for p in audio_parts))
    narration = tmp / "narration.wav"
    run(["ffmpeg", "-y", "-f", "concat", "-safe", "0", "-i", str(alist), "-ar", "44100", str(narration)])

    # Bild zusammenfuegen
    vlist = tmp / "video.txt"
    vlist.write_text("".join(f"file '{p.resolve()}'\n" for p in shots))
    silent = tmp / "silent.mp4"
    run(["ffmpeg", "-y", "-f", "concat", "-safe", "0", "-i", str(vlist), "-c", "copy", str(silent)])

    # Bild-Filter: Einblendungen fuer Schluesselzahlen, optional Untertitel
    font = run(["fc-match", "-f", "%{file}", "DejaVu Sans:bold"]).strip()
    vf = []
    for k, (start, end, text) in enumerate(overlays):
        tf = tmp / f"overlay_{k}.txt"
        tf.write_text(text, encoding="utf-8")
        fade = (f"if(lt(t,{start}+0.4),(t-{start})/0.4,if(gt(t,{end}-0.4),({end}-t)/0.4,1))")
        fs, ypos = (110, "h*0.20") if short else (78, "h*0.80")
        vf.append(f"drawtext=fontfile='{font}':textfile='{tf}':fontsize={fs}:fontcolor=white:borderw=6:bordercolor=black:"
                  f"x=(w-text_w)/2:y={ypos}-text_h/2:alpha='{fade}':"
                  f"enable='between(t,{start:.2f},{end:.2f})'")
    srt = work / "untertitel.srt"
    write_srt(timeline, srt, max_words=3 if short else 7)   # immer erzeugt (fuer spaeter / Shorts)
    if short:
        # Shorts: grosse, kurze Untertitel in der unteren Mitte (wie auf TikTok/Reels ueblich)
        style = (f"FontName={FONT},FontSize=19,Bold=1,PrimaryColour=&H00FFFFFF,"
                 "OutlineColour=&H00000000,BorderStyle=1,Outline=3,Shadow=0,Alignment=2,MarginV=70")
        vf.append(f"subtitles='{srt}':force_style='{style}'")
    elif ep.get("subtitles", False):
        style = (f"FontName={FONT},FontSize=20,Bold=1,PrimaryColour=&H00FFFFFF,"
                 "OutlineColour=&H00000000,BorderStyle=1,Outline=2.5,Shadow=0,MarginV=40")
        vf.append(f"subtitles='{srt}':force_style='{style}'")
    vf.append("format=yuv420p")

    # Ton: Sprecher + leise Hintergrundmusik (falls Dateien in music/ liegen)
    music = sorted(Path("music").glob("*.mp3")) if Path("music").is_dir() else []
    inputs = ["-i", str(silent), "-i", str(narration)]
    amb = ep.get("ambience", "none")
    if amb in ("drone", "dark") and not music:
        # selbst erzeugtes, tiefes Brummen als unheimliche Klangkulisse (kein Urheberrecht)
        drone = tmp / "drone.wav"
        total = duration(narration) + 1
        run(["ffmpeg", "-y", "-f", "lavfi", "-i", f"anoisesrc=color=brown:amplitude=0.6:duration={total}",
             "-f", "lavfi", "-i", f"sine=frequency=55:duration={total}",
             "-filter_complex", "[0]lowpass=f=220,tremolo=f=0.15:d=0.5[n];[1]volume=0.35[s];"
             "[n][s]amix=inputs=2:normalize=0,afade=t=in:d=3,aecho=0.8:0.7:900:0.3",
             "-ar", "44100", str(drone)])
        music = [drone]
    if music:
        track = random.choice(music)
        print(f"Klangteppich: {track.name}")
        inputs += ["-stream_loop", "-1", "-i", str(track)]
        mvol = 0.16 if track.name == "drone.wav" else 0.07
        af = ("[1:a]loudnorm=I=-16:TP=-1.5:LRA=11[v];"
              f"[2:a]volume={mvol},afade=t=in:d=2[m];"
              "[v][m]amix=inputs=2:duration=first:dropout_transition=0:normalize=0[a]")
    else:
        af = "[1:a]loudnorm=I=-14:TP=-1.5:LRA=11[a]"
    video = work / "video.mp4"
    run(["ffmpeg", "-y", *inputs, "-filter_complex", f"[0:v]{','.join(vf)}[vo];{af}",
         "-map", "[vo]", "-map", "[a]",
         "-c:v", "libx264", "-preset", "veryfast", "-crf", "21",
         "-c:a", "aac", "-b:a", "192k", "-shortest", "-movflags", "+faststart", str(video)])

    (work / "timeline.json").write_text(json.dumps({"scenes": scene_times}), encoding="utf-8")
    if not short:
        make_thumbnail(silent, ep.get("thumbnail_text") or ep["title"], work / "thumbnail.jpg")
    shutil.rmtree(tmp, ignore_errors=True)
    print(f"Fertig: {video} ({duration(video) / 60:.1f} min)")
    return video


if __name__ == "__main__":
    build(Path(sys.argv[1]))
