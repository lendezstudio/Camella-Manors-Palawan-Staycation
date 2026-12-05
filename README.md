# Palawan Staycation website

Static site (HTML, CSS, a little JavaScript) for GitHub Pages:
https://lendezstudio.github.io/Camella-Manors-Palawan-Staycation/

## Editing
1. **Units:** `data/units.json`. One entry per unit type. Delete an entry or set `"hidden": true` to remove it; copy an entry to add one.
2. **Contacts, social links, rates on/off, promo:** `data/site.json`.
   - `"showRates": true` shows the "from ₱… / night" prices on cards and unit pages.
   - The promo ribbon hides itself after `promo.endsAfter`; set `"show": false` to remove it sooner.
   - Threads and Pinterest icons appear once their URLs are filled in.
3. **Copy, FAQ, house rules, reviews, journal articles:** `tools/content.py`.
4. Rebuild: `python tools/build.py` (needs Python 3 and Pillow). This regenerates every HTML page, `sitemap.xml` and `robots.txt`.

Anything shown as `[SOMETHING TBC]` still needs the owner's confirmation; placeholders are styled so they are easy to spot.

## Images
- `tools/select_and_crop.py` picks and crops source photos, `tools/grade_export.py` grades and exports WebP to `assets/img/`.
- `tools/make_brand.py` makes the favicon, app icons and `og-image.jpg`.
- Sources and licences: `assets/CREDITS.md`.

Designed by Lendez Studio.
