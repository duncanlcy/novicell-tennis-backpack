"""Recolor the photographed bag into solid green, blue, and red."""

from pathlib import Path

import numpy as np
from PIL import Image

ROOT = Path(__file__).resolve().parents[1]
SOURCE = ROOT / "docs" / "bags" / "01"
OUT = ROOT / "docs" / "colors"
TONES = {
    "green": (31, 77, 58),
    "blue": (28, 69, 120),
    "red": (214, 112, 112),
}
# Red sits lighter than the photographed shell so black stitching can show.
SHELL_VALUE = {"red": 0.82}


def hsv_to_rgb(h, s, v):
    h = np.mod(h, 1.0)
    i = np.floor(h * 6.0).astype(np.int32) % 6
    f = h * 6.0 - np.floor(h * 6.0)
    p = v * (1.0 - s)
    q = v * (1.0 - f * s)
    t = v * (1.0 - (1.0 - f) * s)
    r = np.choose(i, [v, q, p, p, t, v])
    g = np.choose(i, [t, v, v, q, p, p])
    b = np.choose(i, [p, p, t, v, v, q])
    return np.stack([r, g, b], axis=-1)


def rgb_to_hsv(rgb):
    r, g, b = rgb[:, :, 0], rgb[:, :, 1], rgb[:, :, 2]
    mx = np.maximum(np.maximum(r, g), b)
    mn = np.minimum(np.minimum(r, g), b)
    diff = mx - mn
    h = np.zeros_like(mx)
    mask = diff > 1e-6
    rm = mask & (mx == r)
    gm = mask & (mx == g)
    bm = mask & (mx == b)
    h[rm] = np.mod((g[rm] - b[rm]) / diff[rm], 6.0) / 6.0
    h[gm] = ((b[gm] - r[gm]) / diff[gm] + 2.0) / 6.0
    h[bm] = ((r[bm] - g[bm]) / diff[bm] + 4.0) / 6.0
    s = np.where(mx > 1e-6, diff / np.maximum(mx, 1e-6), 0.0)
    return h, s, mx


def border_fill(candidate):
    """Keep only candidate pixels that touch the edge of the picture."""
    filled = np.zeros(candidate.shape, dtype=bool)
    filled[0, :] = candidate[0, :]
    filled[-1, :] = candidate[-1, :]
    filled[:, 0] = candidate[:, 0]
    filled[:, -1] = candidate[:, -1]
    for _ in range(max(candidate.shape)):
        grown = filled.copy()
        grown[1:, :] |= filled[:-1, :]
        grown[:-1, :] |= filled[1:, :]
        grown[:, 1:] |= filled[:, :-1]
        grown[:, :-1] |= filled[:, 1:]
        grown &= candidate
        if np.array_equal(grown, filled):
            break
        filled = grown
    return filled


def recolor(path, target, shell_value=None):
    src = np.asarray(Image.open(path).convert("RGB")).astype(np.float32) / 255.0
    r, g, b = src[:, :, 0], src[:, :, 1], src[:, :, 2]
    warmth = r - b
    h, s, v = rgb_to_hsv(src)
    candidate = (s < 0.10) & (warmth < 0.045) & (v > 0.35)
    background = border_fill(candidate)
    bag = ~background

    lum = 0.2126 * r + 0.7152 * g + 0.0722 * b
    shell = bag & (g + 0.03 > r) & (g + 0.03 > b) & (lum < 0.58)
    panel = bag & ~shell
    shell_lum = np.median(lum[shell]) if shell.any() else 0.36
    panel_lum = np.median(lum[panel]) if panel.any() else shell_lum
    new_lum = lum.copy()
    if panel.any():
        new_lum[panel] = shell_lum + (lum[panel] - panel_lum) * 0.4
    new_lum = np.clip(new_lum, 0.04, 0.9)
    if shell_value is not None:
        new_lum = shell_value + (new_lum - shell_lum) * 0.45
        new_lum = np.clip(new_lum, 0.28, 0.94)

    th, ts, _ = rgb_to_hsv(np.array([[target]], dtype=np.float32) / 255.0)
    tinted = hsv_to_rgb(np.full_like(new_lum, th[0, 0]), np.full_like(new_lum, max(ts[0, 0], 0.45)), new_lum)
    out = src.copy()
    out[bag] = tinted[bag]
    return Image.fromarray(np.clip(out * 255.0, 0, 255).astype(np.uint8), "RGB")


def main():
    files = sorted(SOURCE.glob("*.jpg"))
    for name in TONES:
        (OUT / name).mkdir(parents=True, exist_ok=True)
    for path in files:
        for name, target in TONES.items():
            image = recolor(path, target, SHELL_VALUE.get(name))
            image.save(OUT / name / path.name, quality=90, optimize=True)
            print(name, path.name)


if __name__ == "__main__":
    main()
