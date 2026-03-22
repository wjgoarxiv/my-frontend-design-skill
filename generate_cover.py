#!/usr/bin/env python3
"""Generate cover image for my-frontend-design-skill.

Creates a 2560x1280 cover with deep black base, dramatic warm accent,
distinctive typography, film grain, and rounded corners.
Follows the PIL+NumPy pattern from skills 13-15 but visually differentiated.
"""

import os
import sys

try:
    from PIL import Image, ImageDraw, ImageFont, ImageFilter
    import numpy as np
except ImportError:
    print("Required: pip install Pillow numpy")
    sys.exit(1)

# Canvas — narrower height
W, H = 2560, 900
DPI = 400

# Color palette — deep black base with warm amber accent (NOT navy/crimson like other skills)
BASE = (12, 12, 14)  # near-black
ACCENT_WARM = (212, 118, 42, 180)    # amber/copper
ACCENT_COOL = (42, 140, 180, 120)    # teal accent
ACCENT_ROSE = (180, 60, 80, 100)     # muted rose

# Blob definitions: (r, g, b, a, cx, cy, rx, ry, blur_radius) — adjusted for narrower canvas
BLOBS = [
    (*ACCENT_WARM, int(W * 0.25), int(H * 0.30), 450, 300, 120),
    (*ACCENT_COOL, int(W * 0.72), int(H * 0.50), 400, 280, 100),
    (*ACCENT_ROSE, int(W * 0.50), int(H * 0.70), 350, 250, 90),
    (255, 200, 120, 60, int(W * 0.15), int(H * 0.55), 280, 200, 80),
    (80, 180, 160, 70, int(W * 0.80), int(H * 0.25), 320, 230, 100),
]


def create_blob(w, h, r, g, b, a, cx, cy, rx, ry, blur_radius):
    """Create a single color blob with Gaussian blur."""
    layer = Image.new("RGBA", (w, h), (0, 0, 0, 0))
    draw = ImageDraw.Draw(layer)
    draw.ellipse(
        [cx - rx, cy - ry, cx + rx, cy + ry],
        fill=(r, g, b, a),
    )
    return layer.filter(ImageFilter.GaussianBlur(radius=blur_radius))


def add_film_grain(img, opacity=0.22):
    """Add film grain noise overlay."""
    arr = np.array(img).astype(np.float32)
    noise = np.random.normal(128, 30, (H, W)).clip(0, 255)
    noise_rgba = np.stack([noise, noise, noise, np.full((H, W), 255)], axis=-1)
    blended = arr * (1 - opacity) + noise_rgba * opacity
    return Image.fromarray(blended.clip(0, 255).astype(np.uint8), "RGBA")


def add_text_centered_with_glow(img, text, y, font, color, glow_color, glow_layers=3):
    """Add centered text with progressive glow effect."""
    # Measure text width for centering
    temp_draw = ImageDraw.Draw(img)
    bbox = temp_draw.textbbox((0, 0), text, font=font)
    text_w = bbox[2] - bbox[0]
    x = (img.width - text_w) // 2

    for i in range(glow_layers, 0, -1):
        glow = Image.new("RGBA", img.size, (0, 0, 0, 0))
        draw = ImageDraw.Draw(glow)
        draw.text((x, y), text, font=font, fill=(*glow_color, 30 * i))
        glow = glow.filter(ImageFilter.GaussianBlur(radius=8 * i))
        img = Image.alpha_composite(img, glow)

    draw = ImageDraw.Draw(img)
    draw.text((x, y), text, font=font, fill=color)
    return img


def apply_rounded_corners(img, radius=80):
    """Apply rounded corner mask."""
    mask = Image.new("L", img.size, 0)
    draw = ImageDraw.Draw(mask)
    draw.rounded_rectangle([0, 0, img.width, img.height], radius=radius, fill=255)
    result = Image.new("RGBA", img.size, (0, 0, 0, 0))
    result.paste(img, mask=mask)
    return result


def find_font(names, size):
    """Try to find a font from a list of names."""
    search_paths = [
        "/System/Library/Fonts/",
        "/Library/Fonts/",
        os.path.expanduser("~/Library/Fonts/"),
        "/usr/share/fonts/truetype/",
        "/usr/share/fonts/",
    ]
    for name in names:
        for path in search_paths:
            for ext in (".ttf", ".otf", ".ttc"):
                full = os.path.join(path, name + ext)
                if os.path.exists(full):
                    try:
                        return ImageFont.truetype(full, size)
                    except (OSError, IOError):
                        continue
        # Try direct truetype load
        try:
            return ImageFont.truetype(name, size)
        except (OSError, IOError):
            continue
    return ImageFont.load_default()


def main():
    # Base canvas
    img = Image.new("RGBA", (W, H), (*BASE, 255))

    # Composite blobs
    for blob_args in BLOBS:
        blob = create_blob(W, H, *blob_args)
        img = Image.alpha_composite(img, blob)

    # Film grain
    img = add_film_grain(img, opacity=0.18)

    # Typography — use a distinctive font, break from Menlo pattern
    title_font = find_font(
        ["SFMono-Bold", "JetBrainsMono-Bold", "FiraCode-Bold", "Menlo-Bold", "Monaco"],
        120,
    )
    subtitle_font = find_font(
        ["SFMono-Regular", "JetBrainsMono-Regular", "FiraCode-Regular", "Menlo", "Monaco"],
        42,
    )
    # Title: "frontend-design" — centered
    title_text = "frontend-design"
    img = add_text_centered_with_glow(
        img,
        title_text,
        H // 2 - 120,
        title_font,
        color=(255, 248, 240, 255),
        glow_color=(212, 118, 42),
        glow_layers=3,
    )

    # Subtitle — centered, more space below title
    subtitle_text = "Frontends that look human-designed. Because they are."
    img = add_text_centered_with_glow(
        img,
        subtitle_text,
        H // 2 + 60,
        subtitle_font,
        color=(200, 195, 188, 220),
        glow_color=(180, 160, 140),
        glow_layers=2,
    )

    # Rounded corners
    img = apply_rounded_corners(img, radius=80)

    # Final polish blur
    img = img.filter(ImageFilter.GaussianBlur(radius=1))

    # Save
    out_path = os.path.join(os.path.dirname(os.path.abspath(__file__)), "cover.png")
    img.save(out_path, "PNG", dpi=(DPI, DPI))
    print(f"Cover saved to {out_path} ({W}x{H} @ {DPI} DPI)")


if __name__ == "__main__":
    main()
