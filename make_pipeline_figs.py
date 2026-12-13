from pathlib import Path
import numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter, ImageOps

src = Path(r"G:\Mon Drive\urbanmap_gen\maps_prepared_256\train")
out = Path(r"c:\Users\mehdi\OneDrive\Desktop\urban gen\figures")
out.mkdir(parents=True, exist_ok=True)

files = sorted(src.glob("*.jpg"))
if not files:
    raise SystemExit("No prepared images found")

img = Image.open(files[0]).convert("RGB")
w, h = img.size
aerial = img.crop((0, 0, w // 2, h))
road = img.crop((w // 2, 0, w, h))
aerial.save(out / "pipeline_aerial.png")
road.save(out / "pipeline_map.png")

arr = np.asarray(road).astype(np.float32)
r, g, b = arr[:, :, 0], arr[:, :, 1], arr[:, :, 2]
mn = arr.min(axis=2)
mx = arr.max(axis=2)
spread = mx - mn

# Sur Maps : routes = blanc quasi pur (~255) ; fond beige (~230) ; parcs = verts
is_white = (mn >= 247) & (spread <= 20)
is_green = (g > r + 12) & (g > b + 8)
mask = (is_white & ~is_green).astype(np.uint8) * 255

m = Image.fromarray(mask, mode="L")
m = m.filter(ImageFilter.MedianFilter(3))
# léger épaississement pour lisibilité dans le schéma
m = m.filter(ImageFilter.MaxFilter(3))

# Fond noir, routes blanches (masque classique)
mask_rgb = Image.merge("RGB", (m, m, m))
mask_rgb.save(out / "pipeline_mask.png")

# Pix2Pix visual card
badge = Image.new("RGB", (256, 256), (15, 110, 86))
draw = ImageDraw.Draw(badge)
draw.rounded_rectangle((18, 48, 238, 208), radius=16, fill=(231, 245, 240))
try:
    font_big = ImageFont.truetype("arial.ttf", 28)
    font_small = ImageFont.truetype("arial.ttf", 16)
except OSError:
    font_big = ImageFont.load_default()
    font_small = ImageFont.load_default()
draw.text((48, 95), "Pix2Pix", fill=(15, 110, 86), font=font_big)
draw.text((42, 135), "U-Net + PatchGAN", fill=(31, 41, 51), font=font_small)
badge.save(out / "pipeline_pix2pix.png")

print("OK", files[0].name)
print("mask white ratio:", float((np.asarray(m) > 0).mean()))
