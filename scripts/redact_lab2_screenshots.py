from pathlib import Path
from PIL import Image, ImageDraw

ROOT = Path("02-iam-least-privilege-access/screenshots")

# These rectangles cover only the AWS identity/session area in the top-right
# console header. Coordinates are proportional so original image dimensions
# and all technical evidence remain unchanged.
wide_header = [
    "01-create-support-engineers-group-ec2-readonly.png",
    "02-create-support-engineer-iam-user.png",
    "03-add-user-to-support-engineers-group.png",
    "04-review-iam-user-permissions.png",
    "05-iam-user-created-successfully.png",
    "09-attach-rds-readonly-policy.png",
    "10-support-engineers-group-final-policies.png",
]
account_only = [
    "06-ec2-webserver-visible-to-support-engineer.png",
    "08-ec2-termination-denied.png",
]

def redact(name, mode):
    path = ROOT / name
    with Image.open(path) as source:
        image = source.convert("RGB")
        draw = ImageDraw.Draw(image)
        w, h = image.size
        if mode == "wide":
            # Covers account ID and the AWSLabsUser session/lab identifier.
            box = (round(w * 0.73), 0, w - 1, round(h * 0.095))
        else:
            # Covers only account ID; preserves the support-engineer username.
            box = (round(w * 0.855), 0, w - 1, round(h * 0.045))
        draw.rectangle(box, fill=(35, 42, 52))
        image.save(path, format="PNG", optimize=True)

for filename in wide_header:
    redact(filename, "wide")
for filename in account_only:
    redact(filename, "account")
print("Redacted 9 Lab 02 screenshots; untouched overview and termination dialog.")

# Re-run redaction after workflow activation.
