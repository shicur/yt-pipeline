"""Stimme ueber Chatterbox Multilingual (Open Source, MIT-Lizenz).

Die Stimme wird aus voice/reference.wav (entschluesselt im Workflow) nachgebildet.
Fester Zufalls-Seed + feste Parameter = jedes Video klingt gleich.
"""
import os
import re

import torch
import torchaudio as ta

_model = None
REF = os.environ.get("VOICE_REF", "voice/reference.wav")
EXAGGERATION = float(os.environ.get("VOICE_EXAGGERATION", "0.5"))
CFG = float(os.environ.get("VOICE_CFG", "0.5"))
TEMPERATURE = float(os.environ.get("VOICE_TEMPERATURE", "0.7"))
SEED = 1337
MAX_CHARS = 250  # laengere Texte werden an Satzgrenzen geteilt


def _load():
    global _model
    if _model is None:
        _orig = torch.load
        torch.load = lambda *a, **k: _orig(*a, **{**k, "map_location": "cpu"})
        from chatterbox.mtl_tts import ChatterboxMultilingualTTS
        torch.set_num_threads(os.cpu_count() or 4)
        _model = ChatterboxMultilingualTTS.from_pretrained(device="cpu")
    return _model


def _chunks(text):
    sents = re.split(r"(?<=[.!?])\s+", text.strip())
    out, cur = [], ""
    for s in sents:
        if cur and len(cur) + len(s) + 1 > MAX_CHARS:
            out.append(cur)
            cur = s
        else:
            cur = f"{cur} {s}".strip()
    if cur:
        out.append(cur)
    return out


def synth(text, out_wav, **overrides):
    m = _load()
    parts = []
    for chunk in _chunks(text):
        torch.manual_seed(SEED)
        wav = m.generate(chunk, language_id="de", audio_prompt_path=REF,
                         exaggeration=overrides.get("exaggeration", EXAGGERATION),
                         cfg_weight=overrides.get("cfg", CFG),
                         temperature=overrides.get("temperature", TEMPERATURE))
        parts.append(wav)
        parts.append(torch.zeros(1, int(m.sr * 0.15)))
    ta.save(str(out_wav), torch.cat(parts, dim=1), m.sr)
