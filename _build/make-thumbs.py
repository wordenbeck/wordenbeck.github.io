"""Verkleinert die Bilder für die Kacheln und das Karussell der Startseite.

Die Startseite zeigt die Screens höchstens rund 450 px breit, die Originale haben 1440 bis 1600 px.
Dieses Skript legt passende WebP-Fassungen unter img/kachel/ ab (Website-Screenshots nur bis zum sichtbaren Teil).
core.js nutzt sie automatisch. Nach jedem neuen Bild in content.js einmal aufrufen:

    python3 _build/make-thumbs.py   (aus dem Portfolio-Ordner, braucht Pillow)
"""
from pathlib import Path
import re
from PIL import Image

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "img/kachel"
OUT.mkdir(exist_ok=True)

text = (ROOT / "content.js").read_text(encoding="utf-8") + (ROOT / "assets/core.js").read_text(encoding="utf-8")
total = 0
for src in sorted(set(re.findall(r'["\'](img/[^"\']+\.jpg)["\']', text))):
    im = Image.open(ROOT / src).convert("RGB")
    if im.width > 700:                                   # Desktop: 960 breit, Höhe wie das Browserfenster
        im = im.crop((0, 0, im.width, min(im.height, round(im.width * .68))))
        im = im.resize((960, round(im.height * 960 / im.width)), Image.LANCZOS)
    out = OUT / (src[4:-4].replace("/", "-") + ".webp")
    im.save(out, quality=80, method=6)
    total += out.stat().st_size
im = Image.open(ROOT / "img/ueber-mich/headshot.jpg").convert("RGB")
im.resize((264, round(im.height * 264 / im.width)), Image.LANCZOS).save(OUT / "avatar.webp", quality=84, method=6)
print("Kachelbilder:", round(total / 1024), "KB")
