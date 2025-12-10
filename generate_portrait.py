import cv2
import numpy as np
from PIL import Image, ImageDraw, ImageFont
import uuid
import os

def cartoonize(image_path):
    """Basic cartoon effect using OpenCV."""
    img = cv2.imread(image_path)
    if img is None:
        return image_path

    # Edge detection
    gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
    gray = cv2.medianBlur(gray, 5)
    edges = cv2.adaptiveThreshold(gray, 255,
                                  cv2.ADAPTIVE_THRESH_MEAN_C,
                                  cv2.THRESH_BINARY, 9, 9)

    # Color smoothing
    color = cv2.bilateralFilter(img, 9, 250, 250)

    # Combine
    cartoon = cv2.bitwise_and(color, color, mask=edges)

    out_path = f"static/cartoon_{uuid.uuid4()}.png"
    cv2.imwrite(out_path, cartoon)

    return out_path


def add_watermark(image_path, text="SUPERHERO EDITION"):
    img = Image.open(image_path).convert("RGBA")
    width, height = img.size

    # Transparent layer
    watermark_layer = Image.new("RGBA", img.size, (0, 0, 0, 0))
    draw = ImageDraw.Draw(watermark_layer)

    # Load default font
    font = ImageFont.load_default()

    # Position & style
    draw.text((width * 0.02, height * 0.9), text,
              font=font, fill=(255, 255, 255, 180))

    # Merge layers
    final_img = Image.alpha_composite(img, watermark_layer)

    out_path = f"static/watermarked_{uuid.uuid4()}.png"
    final_img.save(out_path)

    return out_path


def generate_portrait(image_path):
    """Full pipeline: cartoon + watermark."""
    cartoon_path = cartoonize(image_path)
    watermarked_path = add_watermark(cartoon_path)

    return watermarked_path
