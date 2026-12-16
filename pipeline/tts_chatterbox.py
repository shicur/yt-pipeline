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
MAX_CHARS = 160  # kuerzere Stuecke = stabiler, weniger verschluckte Enden
CHARS_PER_SEC = 14.0  # grobe Sprechgeschwindigkeit fuer die Plausibilitaetspruefung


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


def _fade(wav, sr):
    """Weiche Kanten: kein Knacken/abgehacktes Ende am Stueckuebergang."""
    n_in, n_out = int(sr * 0.01), int(sr * 0.04)
    if wav.shape[1] > n_in + n_out:
        wav[:, :n_in] *= torch.linspace(0, 1, n_in)
        wav[:, -n_out:] *= torch.linspace(1, 0, n_out)
    return wav


def _trim(wav, sr, thr=0.01):
    """Stille am Anfang/Ende entfernen, damit die Laengenpruefung stimmt."""
    idx = (wav.abs() > thr).nonzero()
    if len(idx) == 0:
        return wav
    a = max(0, int(idx[0, 1]) - int(sr * 0.03))
    b = min(wav.shape[1], int(idx[-1, 1]) + int(sr * 0.12))
    return wav[:, a:b]


def synth(text, out_wav, **overrides):
    m = _load()
    parts = []
    for chunk in _chunks(text):
        expect = len(chunk) / CHARS_PER_SEC
        best = None
        # Versuch 1 immer mit festem Seed (gleicher Klang). Nur wenn das Ergebnis
        # abgeschnitten (zu kurz) oder verlabert (zu lang) ist, neu wuerfeln.
        for attempt in range(3):
            torch.manual_seed(SEED + attempt * 101)
            wav = m.generate(chunk, language_id="de", audio_prompt_path=REF,
                             exaggeration=overrides.get("exaggeration", EXAGGERATION),
                             cfg_weight=overrides.get("cfg", CFG),
                             temperature=overrides.get("temperature", TEMPERATURE))
            wav = _trim(wav, m.sr)
            ratio = (wav.shape[1] / m.sr) / max(expect, 0.5)
            score = abs(1 - ratio)
            if best is None or score < best[0]:
                best = (score, wav)
            if 0.6 <= ratio <= 1.7:
                break
            print(f"    Stimme: Stueck klang {ratio:.2f}x so lang wie erwartet, neuer Versuch", flush=True)
        parts.append(_fade(best[1], m.sr))
        parts.append(torch.zeros(1, int(m.sr * 0.18)))
    ta.save(str(out_wav), torch.cat(parts, dim=1), m.sr)
