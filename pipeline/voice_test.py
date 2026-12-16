"""Erzeugt Hoerproben der neuen Stimme in voice-tests/ und misst die Dauer."""
import subprocess
import time
from pathlib import Path

from tts_chatterbox import synth

TEXT = ("Fünfzehn Minuten. Mehr braucht es nicht. Du sitzt in einem Raum, in dem es vollkommen dunkel "
        "und vollkommen still ist. Am Anfang passiert nichts. Dann siehst du einen Lichtpunkt. "
        "Dann ein Gesicht. Und das Unheimliche daran: Dein Gehirn hat es sich gerade selbst ausgedacht. "
        "Neunzehnhundertsiebenundachtzig kapert ein Unbekannter mit Maske einen Fernsehsender in Chicago. "
        "Gefunden wurde er nie.")

VARIANTS = {
    "a_ruhig": dict(exaggeration=0.4, cfg=0.5),
    "b_lebendig": dict(exaggeration=0.65, cfg=0.4),
    "c_intensiv": dict(exaggeration=0.85, cfg=0.3),
}

out = Path("voice-tests")
out.mkdir(exist_ok=True)
report = []
for name, kw in VARIANTS.items():
    t0 = time.time()
    wav = out / f"{name}.wav"
    synth(TEXT, wav, **kw)
    secs = float(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of",
                                 "csv=p=0", str(wav)], capture_output=True, text=True).stdout)
    took = time.time() - t0
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", str(wav), "-b:a", "128k", str(wav.with_suffix(".mp3"))])
    wav.unlink()
    report.append(f"{name}: {secs:.1f}s Audio in {took:.0f}s Rechenzeit (Faktor {took / secs:.1f})")
    print(report[-1], flush=True)
(out / "bericht.txt").write_text("\n".join(report) + "\n", encoding="utf-8")
