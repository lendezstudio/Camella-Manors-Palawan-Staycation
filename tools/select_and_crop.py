"""Step A: pick the photos used on the site, trim edges (removes the corner watermark), save PNGs for upscaling.

Usage: python tools/select_and_crop.py OUTDIR
Each entry: output-name -> source path (relative to assets/originals/).
"""
import os, sys
from PIL import Image

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'assets', 'originals')
A = 'airbnb/'
SEL = {
    # Studio Deluxe (listing 1399874955582038740)
    'studio-living': A + '1399874955582038740/001_living-area.png',
    'studio-bed': A + '1399874955582038740/118_bedroom-area.png',
    'studio-dining': A + '1399874955582038740/025_dining-area.png',
    'studio-kitchen': A + '1399874955582038740/008_full-kitchen.png',
    'studio-balcony': A + '1399874955582038740/040_balcony.png',
    'studio-bath': A + '1399874955582038740/038_full-bathroom.png',
    # One-Bedroom with Balcony (listing 914965264204792862)
    'onebed-living': A + '914965264204792862/000_living-room.png',
    'onebed-bedroom': A + '914965264204792862/038_bedroom.png',
    'onebed-dining': A + '914965264204792862/029_dining-area.png',
    'onebed-kitchen': A + '914965264204792862/013_full-kitchen.png',
    'onebed-balcony': A + '914965264204792862/055_balcony.png',
    'onebed-bath': A + '914965264204792862/052_full-bathroom.jpeg',
    # Twin-Bed One-Bedroom (listing 922294367295545038)
    'twin-living': A + '922294367295545038/002_living-room.png',
    'twin-bedroom': A + '922294367295545038/039_bedroom.png',
    'twin-dining': A + '922294367295545038/029_dining-area.png',
    'twin-kitchen': A + '922294367295545038/012_full-kitchen.png',
    'twin-balcony': A + '922294367295545038/061_balcony.png',
    'twin-bath': A + '922294367295545038/057_full-bathroom.png',
    # Two-Bedroom (listing 895391446651746518)
    'twobed-living': A + '895391446651746518/000_living-room.png',
    'twobed-bedroom1': A + '895391446651746518/054_bedroom-1.png',
    'twobed-bedroom2': A + '895391446651746518/062_bedroom-2.png',
    'twobed-dining': A + '895391446651746518/042_dining-area.png',
    'twobed-kitchen': A + '895391446651746518/027_full-kitchen.png',
    'twobed-balcony': A + '895391446651746518/069_balcony.jpeg',
    # Grounds (listing 1316548399119412606)
    'grounds-pool': A + '1316548399119412606/154_pool.png',
    'grounds-pool-garden': A + '1316548399119412606/159_pool.png',
    'grounds-pool-aerial': A + '1316548399119412606/165_pool.png',
    'grounds-building': A + '1316548399119412606/137_exterior.png',
    'grounds-tower': A + '1316548399119412606/140_exterior.png',
    'grounds-sign': A + '1316548399119412606/147_exterior.png',
    'grounds-view': A + '1316548399119412606/151_exterior.png',
    'grounds-garden': A + '1316548399119412606/111_garden.png',
    'grounds-path': A + '1316548399119412606/113_garden.png',
    'grounds-playground': A + '1316548399119412606/108_garden.png',
    'grounds-gym': A + '1316548399119412606/129_gym.png',
    'grounds-lounge': A + '1316548399119412606/171_event-room.png',
    # Facebook (real room photos)
    'fb-twobed-living': 'facebook/photo_1089351384159481.jpg',
    'fb-bedroom': 'facebook/photo_1079964595098160.jpg',
}
TRIM = 0.09
# Extra trim (left, top, right, bottom as fractions) where a watermark sits further in.
EXTRA = {
    'grounds-garden': (0, 0, .94, .92),
    'grounds-path': (0, 0, .94, .92),
    'twobed-dining': (0, .07, .93, 1),
    # RENTAL FINDER logo sits top-centre / bottom-centre on the two-bedroom listing photos
    'twobed-living': (0, .11, 1, 1),
    'twobed-bedroom1': (0, 0, 1, .86),
    'twobed-balcony': (0, 0, 1, .86),
    # Collages: keep a single panel
    'onebed-bath': (0, 0, .31, 1),
    'studio-bath': (0, 0, .5, 1),
    'twin-bath': (.5, 0, 1, 1),
    'twin-balcony': (0, 0, .52, 1),
}
# Dropped: grounds-view (carries the developer's own watermark; likely their marketing photo)
SEL.pop('grounds-view', None)

out = sys.argv[1]
os.makedirs(out, exist_ok=True)
for name, rel in SEL.items():
    src = os.path.join(ROOT, rel)
    if not os.path.exists(src):
        print('MISSING', name, rel)
        continue
    im = Image.open(src).convert('RGB')
    w, h = im.size
    t = TRIM if rel.startswith('airbnb') else 0.03
    im = im.crop((int(w * t), int(h * t), int(w * (1 - t)), int(h * (1 - t))))
    if name in EXTRA:
        l, tp, r, b = EXTRA[name]
        w, h = im.size
        im = im.crop((int(w * l), int(h * tp), int(w * r), int(h * b)))
    im.save(os.path.join(out, name + '.png'))
    print(name, im.size)
