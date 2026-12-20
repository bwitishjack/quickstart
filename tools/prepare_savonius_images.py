import cv2
import numpy as np
from pathlib import Path
import math

folder = Path("static/images/projects/savonius-turbine")
video_path = folder / "IMG_9692.mp4"

if not video_path.exists():
    raise FileNotFoundError(video_path)

# Extract four frames from different portions of the video.
cap = cv2.VideoCapture(str(video_path))

if not cap.isOpened():
    raise RuntimeError("Could not open the turbine demonstration video.")

frame_count = int(cap.get(cv2.CAP_PROP_FRAME_COUNT))

if frame_count < 4:
    raise RuntimeError("Video does not contain enough frames.")

positions = [0.15, 0.40, 0.65, 0.90]
extracted = []

for i, position in enumerate(positions, start=1):
    frame_number = min(int(frame_count * position), frame_count - 1)
    cap.set(cv2.CAP_PROP_POS_FRAMES, frame_number)
    success, frame = cap.read()

    if not success:
        raise RuntimeError(f"Could not extract frame {i}.")

    filename = f"turbine-video-frame-{i:02d}.jpg"
    output = folder / filename

    if not cv2.imwrite(str(output), frame):
        raise RuntimeError(f"Could not save {output}")

    extracted.append(output)
    print(f"Saved: {output}")

cap.release()

# Create a contact sheet containing all still images.
images = sorted([
    p for p in folder.iterdir()
    if p.suffix.lower() in [".jpg", ".jpeg", ".png"]
    and p.name != "contact-sheet.jpg"
])

cell_w, cell_h = 560, 390
columns = 2
rows = math.ceil(len(images) / columns)

sheet = np.full(
    (rows * cell_h, columns * cell_w, 3),
    245,
    dtype=np.uint8
)

for index, path in enumerate(images):
    image = cv2.imread(str(path))

    if image is None:
        continue

    h, w = image.shape[:2]
    scale = min(520 / w, 320 / h)
    resized = cv2.resize(
        image,
        (int(w * scale), int(h * scale))
    )

    x = (index % columns) * cell_w
    y = (index // columns) * cell_h

    image_x = x + (cell_w - resized.shape[1]) // 2
    image_y = y + 10

    sheet[
        image_y:image_y + resized.shape[0],
        image_x:image_x + resized.shape[1]
    ] = resized

    label = path.name
    cv2.putText(
        sheet,
        label,
        (x + 12, y + 365),
        cv2.FONT_HERSHEY_SIMPLEX,
        0.48,
        (25, 25, 25),
        1,
        cv2.LINE_AA
    )

output_sheet = Path("backups/savonius-image-contact-sheet.jpg")
cv2.imwrite(str(output_sheet), sheet)

print("\nContact sheet created:", output_sheet)
print("Total still images:", len(images))
