"""Bilder per SDXL Turbo (Stability AI Community License: kostenlos kommerziell nutzbar < 1 Mio $ Umsatz/Jahr).

Laeuft auf der CPU der kostenlosen GitHub-Cloud. Fester Stil-Prompt + fester Seed pro Szene = einheitlicher Look.
"""
import os

_pipe = None
STYLES = {
    "flat": "flat 2D vector animation style, bold clean outlines, limited color palette, "
            "minimalist explainer video illustration, smooth gradients",
    "graphic_novel": "dark graphic novel illustration, ink lines, high contrast, muted colors, "
                     "dramatic shadows, comic panel art",
    "clay": "3D claymation render, soft studio lighting, pastel colors, cute miniature diorama, tilt shift",
    "blocky": "blocky 3D game character style, square heads, toy-like low-poly world, bright saturated colors, "
              "soft cinematic lighting, clean 3D render, video game cutscene",
    "anime": "anime background art, cinematic lighting, detailed, vibrant colors, "
             "studio quality animation still",
}
STYLE = os.environ.get("IMAGE_STYLE", "")
NEGATIVE = "text, letters, watermark, logo, signature, blurry, deformed"


def _load():
    global _pipe
    if _pipe is None:
        import torch
        from diffusers import AutoPipelineForText2Image
        torch.set_num_threads(os.cpu_count() or 4)
        _pipe = AutoPipelineForText2Image.from_pretrained(
            "stabilityai/sdxl-turbo", torch_dtype=torch.bfloat16, variant="fp16")
        _pipe.to("cpu")
        _pipe.set_progress_bar_config(disable=True)
    return _pipe


def generate(prompt, out_path, seed=0, style=None, width=768, height=432, steps=2):
    """Erzeugt ein 16:9-Bild. 2 Schritte = deutlich bessere Details als 1, kaum langsamer."""
    import torch
    p = _load()
    g = torch.Generator("cpu").manual_seed(seed)
    full = f"{prompt}, {style if style is not None else STYLE}".strip(", ")
    img = p(prompt=full, num_inference_steps=steps, guidance_scale=0.0,
            width=width, height=height, generator=g).images[0]
    img.save(out_path, quality=95)
    return out_path
