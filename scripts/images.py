"""The page images: in full size for the translators (bacher-pal-img, beside the real folder of openseforim-scans; not in git), and for the site (docs/scans, 820 px).

  py -3.13 scripts/images.py 1 1-11 [--full]      volume, printed pages; --full: only the full size. A page that is there is kept."""
import io
import sys
import zipfile
from pathlib import Path

from PIL import Image
from oskit import scans

ROOT = Path(__file__).resolve().parents[1]
JUDAICA = (ROOT.parent / "openseforim-scans").resolve().parent
OFFSET = {1: 20, 2: 12, 3: 16}               # number of the image file = printed page + OFFSET

vol = int(sys.argv[1])
pages = [p for p in scans.parse_pages(sys.argv[2])]
name = f"dieagadaderpalas0{vol}bach"
z = zipfile.ZipFile(JUDAICA / f"openseforim-scans/scans/bacher-agada-der-palaestinensischen-amoraeer/{name}_jp2.zip")
for i, p in enumerate(pages):
    if i % 50 == 0:
        print(f"{i}/{len(pages)}", flush=True)
    large, small = JUDAICA / f"bacher-pal-img/v{vol}-p{p:03}.jpg", ROOT / f"docs/scans/v{vol}-p{p:03}.jpg"
    if large.exists() and ("--full" in sys.argv or small.exists()):
        continue
    img = Image.open(io.BytesIO(z.read(f"{name}_jp2/{name}_{p + OFFSET[vol]:04}.jp2"))).convert("L")
    if not large.exists():
        img.save(large, "JPEG", quality=90)
    if "--full" not in sys.argv and not small.exists():
        scans.process(img, width=820)[0].save(small, "JPEG", quality=66, optimize=True, progressive=True)
print(f"vol. {vol}: {len(pages)} pages")
