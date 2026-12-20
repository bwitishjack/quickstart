from pathlib import Path
import cv2
import math

folder = Path("static/images/projects/water-tower")
output = Path("backups/water-tower-contact-sheet.jpg")
output.parent.mkdir(exist_ok=True)

files = sorted(folder.glob("*.png"))
if not files:
    raise SystemExit("No PNG images found.")

thumb_w, thumb_h = 700, 440
label_h = 55
columns = 2
rows = math.ceil(len(files) / columns)

sheet = 255 * __import__("numpy").ones(
    (rows * (thumb_h + label_h), columns * thumb_w, 3),
    dtype="uint8"
)

for i, path in enumerate(files):
    image = cv2.imread(str(path))
    if image is None:
        continue

    h, w = image.shape[:2]
    scale = min(thumb_w / w, thumb_h / h)
    resized = cv2.resize(image, (int(w * scale), int(h * scale)))

    x = (i % columns) * thumb_w
    y = (i // columns) * (thumb_h + label_h)

    px = x + (thumb_w - resized.shape[1]) // 2
    py = y + (thumb_h - resized.shape[0]) // 2

    sheet[py:py + resized.shape[0], px:px + resized.shape[1]] = resized
    cv2.putText(
        sheet, path.name, (x + 10, y + thumb_h + 35),
        cv2.FONT_HERSHEY_SIMPLEX, 0.65, (0, 0, 0), 2
    )

cv2.imwrite(str(output), sheet)
print(f"Created: {output.resolve()}")
