import io
from pathlib import Path
from PIL import Image

src = Path("hero-mobile.png")
out = Path("images/hero-mobile.webp")
out.parent.mkdir(exist_ok=True)

img = Image.open(src).convert("RGB")
img.thumbnail((828, 1472), Image.Resampling.LANCZOS)

target = 98 * 1024
lo, hi = 35, 88
best = None

while lo <= hi:
    q = (lo + hi) // 2
    buf = io.BytesIO()
    img.save(buf, format="WEBP", quality=q, method=6)
    data = buf.getvalue()
    if len(data) <= target:
        best = data
        lo = q + 1
    else:
        hi = q - 1

if best is None:
    # Last resort: step down width slightly if still > target
    w, h = img.size
    img = img.resize((int(w * 0.8), int(h * 0.8)), Image.Resampling.LANCZOS)
    buf = io.BytesIO()
    img.save(buf, format="WEBP", quality=65, method=6)
    best = buf.getvalue()

out.write_bytes(best)
print(f"Saved {out}: {len(best) / 1024:.1f} KB, size={img.size}")