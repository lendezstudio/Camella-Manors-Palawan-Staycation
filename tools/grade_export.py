"""Step C: color-grade and export web images.

Usage: python tools/grade_export.py WORKDIR
  WORKDIR/up/*.png    Real-ESRGAN x2 output (preferred)
  WORKDIR/crop/*.png  trimmed originals (fallback: Lanczos x2 + light denoise)
  WORKDIR/skip/*.png  already large enough (no upscale)
Writes assets/img/<name>-{1600,960,560}.webp
"""
import os, sys, glob
import numpy as np
import cv2
from PIL import Image, ImageEnhance, ImageFilter

WORK = sys.argv[1]
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'assets', 'img')
os.makedirs(OUT, exist_ok=True)
WIDTHS = (1600, 960, 560)


def white_balance(im, strength=0.55, warmth=1.02):
    """Pull the strong yellow cast toward neutral, keeping a little warmth."""
    a = np.asarray(im).astype(np.float32)
    lum = a.mean(axis=2)
    mask = (lum > 60) & (lum < 230)            # mid-tones only
    means = a[mask].mean(axis=0) if mask.any() else a.reshape(-1, 3).mean(axis=0)
    gray = means.mean()
    gains = gray / means
    gains = 1 + (gains - 1) * strength
    gains *= np.array([warmth, 1.0, 1 / warmth])
    a = np.clip(a * gains, 0, 255)
    return Image.fromarray(a.astype(np.uint8))


def soft_curve(im):
    """Gentle highlight roll-off and lifted shadows (softer, calmer contrast)."""
    x = np.arange(256, dtype=np.float32) / 255
    y = x + 0.06 * np.sin(np.pi * x) * (1 - x) - 0.04 * x ** 6
    lut = np.clip(y * 255, 0, 255).astype(np.uint8).tolist()
    return im.point(lut * 3)


def grade(im, upscaled):
    if not upscaled:
        a = cv2.cvtColor(np.asarray(im), cv2.COLOR_RGB2BGR)
        a = cv2.fastNlMeansDenoisingColored(a, None, 3, 3, 7, 21)
        im = Image.fromarray(cv2.cvtColor(a, cv2.COLOR_BGR2RGB))
        im = im.resize((im.width * 2, im.height * 2), Image.LANCZOS)
    im = white_balance(im)
    im = ImageEnhance.Color(im).enhance(0.86)
    im = soft_curve(im)
    im = im.filter(ImageFilter.UnsharpMask(radius=1.4, percent=55, threshold=3))
    return im


names = {}
for d, up in (('crop', False), ('skip', True), ('up', True)):
    for f in glob.glob(os.path.join(WORK, d, '*.png')):
        names[os.path.splitext(os.path.basename(f))[0]] = (f, up)   # 'up' wins (processed last)

only = set(sys.argv[2:])
for name, (f, up) in sorted(names.items()):
    if only and name not in only:
        continue
    im = grade(Image.open(f).convert('RGB'), up)
    for w in WIDTHS:
        if im.width < w * 0.9 and w != WIDTHS[-1]:
            continue
        r = im.resize((w, round(im.height * w / im.width)), Image.LANCZOS) if im.width > w else im
        r.save(os.path.join(OUT, f'{name}-{w}.webp'), 'WEBP', quality=78, method=6)
    print(name, 'upscaled' if up else 'fallback', im.size)
