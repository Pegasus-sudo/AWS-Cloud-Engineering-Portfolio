from pathlib import Path
from PIL import Image, ImageDraw

path = Path("02-iam-least-privilege-access/screenshots/01-create-support-engineers-group-ec2-readonly.png")
with Image.open(path) as src:
    im = src.convert("RGB")
    w, h = im.size
    draw = ImageDraw.Draw(im)
    # Redact the full upper-right AWS console identity/header area, including
    # any account, lab, or session identifiers that may sit below the first row.
    draw.rectangle((round(w * 0.70), 0, w - 1, round(h * 0.17)), fill=(35, 42, 52))
    im.save(path, format="PNG", optimize=True)

# Trigger one-time correction.

# Retry after syncing the repository branch.
