"""Bước 6 — Visual overlay: Gold box (xanh lá) + Predicted box (đỏ)."""
from __future__ import annotations

from pathlib import Path

from PIL import Image, ImageDraw, ImageFont, ImageOps

GOLD_COLOR = (0, 200, 0)
PRED_COLOR = (230, 0, 0)


def norm1000_to_pixels(box, img_w: int, img_h: int) -> list[int]:
    """[xmin, ymin, xmax, ymax] 0–1000 -> pixel của ảnh kích thước (img_w, img_h)."""
    if not isinstance(box, (list, tuple)) or len(box) != 4 or img_w <= 0 or img_h <= 0:
        raise ValueError("Expected four coordinates and positive image dimensions")
    return [max(0, min(limit, round(float(coord) * limit / 1000)))
            for coord, limit in zip(box, (img_w, img_h, img_w, img_h))]


def draw_overlay(image_path, gold_box, pred_box, out_path, caption: str = "") -> Path:
    """Vẽ gold (xanh lá) và pred (đỏ) lên ảnh gốc, lưu PNG vào out_path.

    - gold_box / pred_box: box 0–1000 hoặc None (bỏ qua box None).
    - Độ dày nét tỉ lệ với kích thước ảnh (≥ 3 px), có nhãn "GOLD"/"PRED".
    - caption (tuỳ chọn) in ở góc trên trái trên nền đen.
    """
    out_path = Path(out_path)
    out_path.parent.mkdir(parents=True, exist_ok=True)
    with Image.open(image_path) as source:
        image = ImageOps.exif_transpose(source).convert("RGB")
    draw = ImageDraw.Draw(image)
    width = max(3, round(min(image.size) / 200))
    font = ImageFont.load_default()

    for box, color, label in ((gold_box, GOLD_COLOR, "GOLD"),
                              (pred_box, PRED_COLOR, "PRED")):
        if box is None or box == []:
            continue
        x1, y1, x2, y2 = norm1000_to_pixels(box, *image.size)
        # PIL draws on pixels [0, width-1] and [0, height-1].
        x1, x2 = min(x1, image.width - 1), min(x2, image.width - 1)
        y1, y2 = min(y1, image.height - 1), min(y2, image.height - 1)
        draw.rectangle((x1, y1, x2, y2), outline=color, width=width)
        label_box = draw.textbbox((0, 0), label, font=font)
        label_h = label_box[3] - label_box[1] + 4
        label_w = label_box[2] - label_box[0] + 6
        label_top = y1 - label_h if y1 >= label_h else min(image.height - label_h, y1 + width)
        draw.rectangle((x1, label_top, min(image.width - 1, x1 + label_w),
                        label_top + label_h), fill=color)
        draw.text((x1 + 3, label_top + 2), label, fill=(255, 255, 255), font=font)

    if caption:
        label = str(caption)
        bounds = draw.textbbox((0, 0), label, font=font)
        draw.rectangle((0, 0, min(image.width - 1, bounds[2] + 8), bounds[3] + 7),
                       fill=(0, 0, 0))
        draw.text((4, 3), label, fill=(255, 255, 255), font=font)
    image.save(out_path, format="PNG")
    return out_path
