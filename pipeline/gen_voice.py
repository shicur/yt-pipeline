#!/usr/bin/env python3
"""Erzeugt die Sprachaufnahmen aller Szenen vorab: <ordner>/build/audio/sSSS.wav"""
import json
import sys
from pathlib import Path

import os

sys.path.insert(0, str(Path(__file__).parent))
try:
    _k = json.loads((Path(__file__).resolve().parent.parent / "kanal.json").read_text(encoding="utf-8"))["stimme"]
    os.environ["VOICE_EXAGGERATION"] = str(_k["exaggeration"])
    os.environ["VOICE_CFG"] = str(_k["cfg"])
    os.environ["VOICE_TEMPERATURE"] = str(_k.get("temperature", 0.7))
except Exception:
    pass
from render import tts  # noqa: E402

ep_dir = Path(sys.argv[1])
ep = json.loads((ep_dir / "episode.json").read_text(encoding="utf-8"))
out = ep_dir / "build" / "audio"
out.mkdir(parents=True, exist_ok=True)
for i, sc in enumerate(ep["scenes"]):
    tts(sc["text"], out / f"s{i:03d}.wav")
    print(f"Szene {i + 1}/{len(ep['scenes'])} gesprochen", flush=True)
