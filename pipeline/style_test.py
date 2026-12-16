"""Erzeugt Stilproben in style-tests/ (4 Stile x 3 Motive) und misst die Rechenzeit."""
import time
from pathlib import Path

from images import generate

STYLES = {
    "a_flat": "flat 2D vector animation style, bold clean outlines, limited color palette, "
              "minimalist explainer video illustration, smooth gradients",
    "b_graphic_novel": "dark graphic novel illustration, ink lines, high contrast, muted colors, "
                       "dramatic shadows, comic panel art",
    "c_clay": "3D claymation render, soft studio lighting, pastel colors, cute miniature diorama, "
              "tilt shift",
    "d_anime": "anime background art, cinematic lighting, detailed, vibrant colors, "
               "studio quality animation still",
}
SCENES = [
    "a young man sitting alone in a completely dark empty room, faint glowing faces appearing in the darkness around him",
    "a human brain with glowing neurons firing, cross-section view",
    "a person walking down an empty city street at night, streetlights, long shadow",
]

out = Path("style-tests")
out.mkdir(exist_ok=True)
lines = []
for sname, style in STYLES.items():
    for i, scene in enumerate(SCENES, 1):
        t0 = time.time()
        generate(scene, out / f"{sname}_{i}.jpg", seed=100 + i, style=style)
        lines.append(f"{sname}_{i}: {time.time() - t0:.1f}s")
        print(lines[-1], flush=True)
(out / "zeiten.txt").write_text("\n".join(lines) + "\n")
