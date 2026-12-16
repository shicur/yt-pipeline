#!/usr/bin/env python3
"""Clipping: aus einem langen Video automatisch Hochformat-Clips schneiden.

Ordner: clips/<auftrag>/
  source.mp4            Ausgangsvideo (im Repo nur verschluesselt als source.mp4.enc)
  transcript.json       Mitschrift mit Wortzeiten   (Schritt 1: transcribe)
  transcript.txt        lesbare Mitschrift mit Zeitstempeln (zum Momente-Aussuchen)
  clips.json            ausgesuchte Momente          (Schritt 2: Claude)
  build/clip_N.mp4      fertige Clips                (Schritt 3: cut)

clips.json:
  {"clips": [{"start": 812.4, "end": 861.0, "hook": "Er hat ALLES verloren",
              "title": "...", "caption": "...", "hashtags": ["#..."]}]}

Aufruf:
  python pipeline/clip.py transcribe clips/<auftrag>
  python pipeline/clip.py cut clips/<auftrag>
"""
import json
import os
import subprocess
import sys
from pathlib import Path

OUT_W, OUT_H, FPS = 1080, 1920, 30
ROOT = Path(__file__).resolve().parent.parent
FONT_FILE = ROOT / "fonts" / "ArchivoBlack-Regular.ttf"
FONT_NAME = "Archivo Black"
WHISPER_MODEL = os.environ.get("WHISPER_MODEL", "small")


def run(cmd, **kw):
    r = subprocess.run(cmd, capture_output=True, text=True, **kw)
    if r.returncode != 0:
        sys.stderr.write(r.stderr[-3000:])
        raise RuntimeError(f"Befehl fehlgeschlagen: {' '.join(map(str, cmd[:3]))}")
    return r.stdout


def probe(src):
    out = run(["ffprobe", "-v", "error", "-select_streams", "v:0", "-show_entries",
               "stream=width,height,r_frame_rate:format=duration", "-of", "json", str(src)])
    j = json.loads(out)
    s = j["streams"][0]
    num, den = s["r_frame_rate"].split("/")
    return int(s["width"]), int(s["height"]), float(num) / float(den), float(j["format"]["duration"])


# ---------------- Schritt 1: Mitschrift ----------------
def transcribe(d: Path):
    from faster_whisper import WhisperModel
    src = d / "source.mp4"
    wav = d / "build" / "audio16k.wav"
    wav.parent.mkdir(exist_ok=True)
    run(["ffmpeg", "-y", "-i", str(src), "-vn", "-ar", "16000", "-ac", "1", str(wav)])
    model = WhisperModel(WHISPER_MODEL, device="cpu", compute_type="int8",
                         cpu_threads=os.cpu_count() or 4)
    segs, info = model.transcribe(str(wav), word_timestamps=True, vad_filter=True, beam_size=5)
    out, lines = [], []
    for s in segs:
        words = [{"w": w.word.strip(), "s": round(w.start, 2), "e": round(w.end, 2)}
                 for w in (s.words or []) if w.word.strip()]
        out.append({"s": round(s.start, 2), "e": round(s.end, 2), "text": s.text.strip(), "words": words})
        m, sec = divmod(s.start, 60)
        lines.append(f"[{int(m):02d}:{sec:04.1f} | {s.start:.1f}-{s.end:.1f}] {s.text.strip()}")
        print(lines[-1], flush=True)
    (d / "transcript.json").write_text(json.dumps({"language": info.language, "segments": out},
                                                  ensure_ascii=False), encoding="utf-8")
    (d / "transcript.txt").write_text(f"Sprache: {info.language}\n" + "\n".join(lines) + "\n",
                                      encoding="utf-8")


# ---------------- Bildausschnitt: Gesicht verfolgen ----------------
def face_track(src, start, end, w, h):
    """Liefert fuer jede Sekunde die x-Mitte des wichtigsten Gesichts (oder None)."""
    import cv2
    casc = cv2.CascadeClassifier(cv2.data.haarcascades + "haarcascade_frontalface_default.xml")
    if casc.empty():
        print("Hinweis: Gesichtserkennung nicht verfuegbar, nutze Unschaerfe-Layout")
        return []
    cap = cv2.VideoCapture(str(src))
    xs, t = [], start
    while t < end:
        cap.set(cv2.CAP_PROP_POS_MSEC, t * 1000)
        ok, fr = cap.read()
        x = None
        if ok:
            scale = 480 / fr.shape[1]
            small = cv2.resize(fr, None, fx=scale, fy=scale)
            gray = cv2.cvtColor(small, cv2.COLOR_BGR2GRAY)
            faces = casc.detectMultiScale(gray, 1.1, 5, minSize=(24, 24))
            if len(faces):
                fx, fy, fw, fh = max(faces, key=lambda f: f[2] * f[3])  # groesstes Gesicht
                x = (fx + fw / 2) / scale
        xs.append(x)
        t += 0.5
    cap.release()
    return xs


def smooth_track(xs, w, crop_w):
    """Luecken fuellen, glaetten und nur bei deutlichem Sprung neu ausrichten (ruhige Kamera)."""
    if not any(v is not None for v in xs):
        return None
    last = next(v for v in xs if v is not None)
    filled = []
    for v in xs:
        last = v if v is not None else last
        filled.append(last)
    # Median-Glaettung ueber 2 Sekunden
    k = 4
    med = []
    for i in range(len(filled)):
        win = sorted(filled[max(0, i - k):i + k + 1])
        med.append(win[len(win) // 2])
    # ruhig halten: erst bei > 12 % Bildbreite nachziehen
    steady, cur = [], med[0]
    for v in med:
        if abs(v - cur) > 0.12 * w:
            cur = v
        steady.append(cur)
    half = crop_w / 2
    return [min(max(v - half, 0), w - crop_w) for v in steady]


# ---------------- Untertitel (Wort fuer Wort) ----------------
def ass_time(t):
    t = max(0, t)
    h, rem = divmod(t, 3600)
    m, s = divmod(rem, 60)
    return f"{int(h)}:{int(m):02d}:{s:05.2f}"


def words_in(tr, start, end):
    ws = []
    for seg in tr["segments"]:
        if seg["e"] < start or seg["s"] > end:
            continue
        for w in seg["words"]:
            if w["s"] >= start - 0.05 and w["e"] <= end + 0.3:
                ws.append(w)
    return ws


def write_ass(words, start, end, hook, path):
    """Grosse Woerter in Gruppen von 1-3, aktuelles Wort gelb. Hook oben in den ersten Sekunden."""
    head = f"""[Script Info]
ScriptType: v4.00+
PlayResX: {OUT_W}
PlayResY: {OUT_H}
WrapStyle: 2

[V4+ Styles]
Format: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, Bold, Italic, Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV, Encoding
Style: Cap,{FONT_NAME},100,&H00FFFFFF,&H00FFFFFF,&H00000000,&H64000000,0,0,0,0,100,100,0,0,1,7,3,2,60,60,560,1
Style: Hook,{FONT_NAME},66,&H00000000,&H00000000,&H00FFFFFF,&H00FFFFFF,0,0,0,0,100,100,0,0,3,18,0,8,70,70,270,1

[Events]
Format: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text
"""
    ev = []
    if hook:
        ev.append(f"Dialogue: 1,{ass_time(0)},{ass_time(min(end - start, 4.5))},Hook,,0,0,0,,"
                  + hook.upper().replace("\n", "\\N"))
    # Woerter gruppieren: max 3 Woerter / 14 Zeichen, Bruch an Satzzeichen
    groups, cur = [], []
    for w in words:
        cur.append(w)
        txt = " ".join(x["w"] for x in cur)
        if len(cur) >= 3 or len(txt) > 14 or w["w"][-1:] in ".?!,":
            groups.append(cur)
            cur = []
    if cur:
        groups.append(cur)
    for gi, g in enumerate(groups):
        g_end = groups[gi + 1][0]["s"] if gi + 1 < len(groups) else g[-1]["e"] + 0.3
        for i, w in enumerate(g):
            s = w["s"]
            e = g[i + 1]["s"] if i + 1 < len(g) else g_end
            parts = []
            for j, x in enumerate(g):
                t = x["w"].upper().replace("{", "").replace("}", "")
                parts.append("{\\c&H00E6FF&}" + t + "{\\c&HFFFFFF&}" if j == i else t)
            ev.append(f"Dialogue: 0,{ass_time(s - start)},{ass_time(e - start)},Cap,,0,0,0,,"
                      + " ".join(parts))
    path.write_text(head + "\n".join(ev) + "\n", encoding="utf-8")


# ---------------- Schritt 3: Clips schneiden ----------------
def cut_one(src, tr, c, n, d):
    import cv2
    # "parts": mehrere Stuecke hintereinander, z. B. die staerkste Zeile als Teaser vorne
    parts = [(float(a), float(b)) for a, b in c.get("parts") or [(c["start"], c["end"])]]
    w, h, fps, _ = probe(src)
    crop_w = int(h * 9 / 16) // 2 * 2
    tmp = d / "build" / f"tmp_{n}"
    tmp.mkdir(parents=True, exist_ok=True)
    seg = tmp / "seg.mp4"
    pieces, words, off = [], [], 0.0
    for k, (a, b) in enumerate(parts):
        pc = tmp / f"part_{k}.mp4"
        run(["ffmpeg", "-y", "-ss", f"{a:.3f}", "-i", str(src), "-t", f"{b - a:.3f}",
             "-r", str(FPS), "-c:v", "libx264", "-preset", "veryfast", "-crf", "16",
             "-c:a", "aac", "-b:a", "192k", "-ar", "48000", "-ac", "2", str(pc)])
        pieces.append(pc)
        words += [{"w": x["w"], "s": x["s"] - a + off, "e": min(x["e"], b) - a + off} for x in words_in(tr, a, b)]
        off += b - a
    if len(pieces) == 1:
        pieces[0].rename(seg)
    else:
        inp = sum((["-i", str(pc)] for pc in pieces), [])
        fc = "".join(f"[{k}:v][{k}:a]" for k in range(len(pieces))) + f"concat=n={len(pieces)}:v=1:a=1[v][a]"
        run(["ffmpeg", "-y", *inp, "-filter_complex", fc, "-map", "[v]", "-map", "[a]",
             "-c:v", "libx264", "-preset", "veryfast", "-crf", "16", "-c:a", "aac", "-b:a", "192k", str(seg)])
    start, end = 0.0, off
    track = None if c.get("layout") == "blur" or crop_w >= w else smooth_track(
        face_track(seg, 0, end - start, w, h), w, crop_w)
    video = tmp / "video.mp4"
    if track:
        # Gesicht folgen: Frame fuer Frame ausschneiden (ruhig, nur bei Sprung nachziehen)
        cap = cv2.VideoCapture(str(seg))
        enc = subprocess.Popen(["ffmpeg", "-y", "-f", "rawvideo", "-pix_fmt", "bgr24", "-s", f"{OUT_W}x{OUT_H}",
                                "-r", str(FPS), "-i", "-", "-c:v", "libx264", "-preset", "veryfast",
                                "-crf", "18", "-pix_fmt", "yuv420p", str(video)],
                               stdin=subprocess.PIPE, stderr=subprocess.DEVNULL)
        i, cur_x = 0, track[0]
        while True:
            ok, fr = cap.read()
            if not ok:
                break
            target = track[min(int(i / FPS / 0.5), len(track) - 1)]
            cur_x += (target - cur_x) * 0.15  # weiches Nachziehen
            x = int(cur_x)
            fr = cv2.resize(fr[:, x:x + crop_w], (OUT_W, OUT_H), interpolation=cv2.INTER_LANCZOS4)
            enc.stdin.write(fr.tobytes())
            i += 1
        enc.stdin.close()
        enc.wait()
        cap.release()
    elif w / h < 0.7:
        # Quelle ist schon Hochformat: nur auf 1080x1920 bringen
        run(["ffmpeg", "-y", "-i", str(seg), "-vf",
             f"scale={OUT_W}:{OUT_H}:force_original_aspect_ratio=increase,crop={OUT_W}:{OUT_H},format=yuv420p",
             "-an", "-c:v", "libx264", "-preset", "veryfast", "-crf", "18", str(video)])
    else:
        # kein Gesicht: ganzes Bild mittig, Hintergrund unscharf aufgefuellt
        run(["ffmpeg", "-y", "-i", str(seg), "-filter_complex",
             f"[0:v]scale={OUT_W}:{OUT_H}:force_original_aspect_ratio=increase,crop={OUT_W}:{OUT_H},"
             f"gblur=sigma=30,eq=brightness=-0.12[bg];[0:v]scale={OUT_W}:-2[fg];"
             "[bg][fg]overlay=(W-w)/2:(H-h)/2,format=yuv420p",
             "-an", "-c:v", "libx264", "-preset", "veryfast", "-crf", "18", str(video)])
    ass = tmp / "subs.ass"
    write_ass(words, start, end, c.get("hook", ""), ass)
    out = d / "build" / f"clip_{n}.mp4"
    run(["ffmpeg", "-y", "-i", str(video), "-i", str(seg), "-map", "0:v", "-map", "1:a",
         "-vf", f"subtitles='{ass}':fontsdir='{FONT_FILE.parent}'",
         "-af", "loudnorm=I=-14:TP=-1.5:LRA=11",
         "-c:v", "libx264", "-preset", "veryfast", "-crf", "20", "-c:a", "aac", "-b:a", "192k",
         "-shortest", "-movflags", "+faststart", str(out)])
    print(f"Clip {n}: {end - start:.1f}s, {'Gesicht verfolgt' if track else ('Hochformat' if w / h < 0.7 else 'Unschaerfe-Layout')} -> {out}")
    return out


def cut(d: Path):
    src = d / "source.mp4"
    tr = json.loads((d / "transcript.json").read_text(encoding="utf-8"))
    spec = json.loads((d / "clips.json").read_text(encoding="utf-8"))
    for n, c in enumerate(spec["clips"], 1):
        cut_one(src, tr, c, n, d)


if __name__ == "__main__":
    {"transcribe": transcribe, "cut": cut}[sys.argv[1]](Path(sys.argv[2]))
