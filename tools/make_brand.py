"""Make the favicon, app icons and the social share image from the wordmark.
Usage: python tools/make_brand.py
"""
import os
from PIL import Image, ImageDraw, ImageFont, ImageFilter, ImageEnhance

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.normpath(os.path.join(HERE, '..'))
F = os.path.join(HERE, 'fonts')
OUT = os.path.join(ROOT, 'assets', 'brand')
os.makedirs(OUT, exist_ok=True)

VERDANT, DEEP, IVORY, SEA, TEAK = (63, 94, 78), (44, 68, 56), (246, 241, 232), (169, 196, 184), (176, 138, 91)


def font(name, size, weight=None):
    f = ImageFont.truetype(os.path.join(F, name), size)
    if weight:
        try:
            f.set_variation_by_axes([weight])
        except Exception:
            pass
    return f


def monogram(size):
    s = size * 4
    im = Image.new('RGBA', (s, s), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    d.ellipse((0, 0, s - 1, s - 1), fill=VERDANT)
    d.ellipse((s * .07, s * .07, s * .93, s * .93), outline=SEA, width=max(2, s // 90))
    f = font('cormorant.ttf', int(s * .44), 500)
    d.text((s / 2, s * .52), 'PS', font=f, fill=IVORY, anchor='mm')
    return im.resize((size, size), Image.LANCZOS)


for n in (180, 192, 512):
    monogram(n).save(os.path.join(OUT, 'apple-touch-icon.png' if n == 180 else f'icon-{n}.png'))
monogram(256).save(os.path.join(ROOT, 'favicon.ico'), sizes=[(16, 16), (32, 32), (48, 48)])

# Share image 1200x630: pool photo with a soft verdant panel and the wordmark
bg = Image.open(os.path.join(ROOT, 'assets', 'img', 'grounds-pool-garden-1600.webp')).convert('RGB')
W, H = 1200, 630
r = max(W / bg.width, H / bg.height)
bg = bg.resize((round(bg.width * r), round(bg.height * r)), Image.LANCZOS)
bg = bg.crop(((bg.width - W) // 2, (bg.height - H) // 2, (bg.width - W) // 2 + W, (bg.height - H) // 2 + H))
shade = Image.new('RGB', (W, H), DEEP)
import numpy as np
xs = np.linspace(0, 1, W)
alpha = np.clip(.88 - np.clip(xs - .42, 0, 1) * 1.6, .18, .88)   # strong panel on the left, light veil on the right
mask = Image.fromarray(np.tile((alpha * 255).astype(np.uint8), (H, 1)), 'L')
og = Image.composite(shade, bg, mask)
d = ImageDraw.Draw(og)
x = 84
d.text((x, 214), 'P A L A W A N', font=font('jost.ttf', 26, 500), fill=IVORY)
d.text((x - 4, 248), 'Staycation', font=font('cormorant-italic.ttf', 118, 300), fill=IVORY)
d.line((x, 400, x + 70, 400), fill=TEAK, width=2)
d.text((x, 424), 'Condo stays at Camella Manors Verdant', font=font('jost.ttf', 28, 400), fill=IVORY)
d.text((x, 462), 'Puerto Princesa, Palawan', font=font('jost.ttf', 28, 400), fill=SEA)
og.save(os.path.join(ROOT, 'og-image.jpg'), quality=86, optimize=True, progressive=True)
print('brand assets written')
