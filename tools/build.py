"""Build every HTML page from data/site.json, data/units.json and tools/content.py.

Usage:  python tools/build.py
Edit the data files (or content.py for copy), run this, then commit. No other dependencies than Pillow.
"""
import json, os, html, datetime, sys
from PIL import Image

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.normpath(os.path.join(HERE, '..'))
sys.path.insert(0, HERE)
import content as C  # noqa: E402

SITE = json.load(open(os.path.join(ROOT, 'data', 'site.json'), encoding='utf-8'))
UNITS = [u for u in json.load(open(os.path.join(ROOT, 'data', 'units.json'), encoding='utf-8'))['units'] if not u.get('hidden')]
BASE = SITE['baseUrl']
YEAR = datetime.date.today().year
e = html.escape


def write(rel, text):
    p = os.path.join(ROOT, rel)
    os.makedirs(os.path.dirname(p), exist_ok=True)
    with open(p, 'w', encoding='utf-8', newline='\n') as f:
        f.write(text)
    print('wrote', rel)


def tbc(text):
    """Wrap [BRACKETED] placeholders so they are easy to spot."""
    import re
    return re.sub(r'\[([A-Z0-9 \-/,&\'.]+TBC)\]', r'<span class="tbc">[\1]</span>', text)


# ---------- images ----------
_dims = {}


def widths(name):
    return [w for w in (560, 960, 1600) if os.path.exists(os.path.join(ROOT, 'assets', 'img', f'{name}-{w}.webp'))]


def dims(name, w):
    k = (name, w)
    if k not in _dims:
        with Image.open(os.path.join(ROOT, 'assets', 'img', f'{name}-{w}.webp')) as im:
            _dims[k] = im.size
    return _dims[k]


def src_of(name, r, prefer=960):
    ws = widths(name)
    w = max([x for x in ws if x <= prefer] or ws[:1])
    return f'{r}assets/img/{name}-{w}.webp'


def full_of(name, r):
    return f'{r}assets/img/{name}-{max(widths(name))}.webp'


def img(name, alt, r, sizes='100vw', cls='', eager=False, prefer=960):
    ws = widths(name)
    if not ws:
        raise SystemExit(f'missing image {name}')
    w = max([x for x in ws if x <= prefer] or ws[:1])
    W, H = dims(name, w)
    srcset = ', '.join(f'{r}assets/img/{name}-{x}.webp {x}w' for x in ws)
    load = 'fetchpriority="high"' if eager else 'loading="lazy" decoding="async"'
    c = f' class="{cls}"' if cls else ''
    return (f'<img{c} src="{r}assets/img/{name}-{w}.webp" srcset="{srcset}" sizes="{sizes}" '
            f'width="{W}" height="{H}" alt="{e(alt)}" {load}>')


# ---------- icons ----------
def icon(n):
    p = C.ICONS[n]
    return f'<svg viewBox="0 0 24 24" aria-hidden="true" focusable="false">{p}</svg>'


# ---------- shared parts ----------
def wa_link(text=None):
    u = f"https://wa.me/{SITE['contact']['whatsapp']}"
    if text:
        from urllib.parse import quote
        u += '?text=' + quote(text)
    return u


def head(title, desc, path, r, image='og-image.jpg', schema=None, noindex=False):
    url = BASE + path
    full_title = title if 'Palawan Staycation' in title else f'{title} · Palawan Staycation'
    sch = ''
    for s in (schema or []):
        sch += '<script type="application/ld+json">' + json.dumps(s, ensure_ascii=False) + '</script>\n'
    robots = '<meta name="robots" content="noindex">\n' if noindex else ''
    return f'''<!DOCTYPE html>
<html lang="en" class="no-js">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<title>{e(full_title)}</title>
<meta name="description" content="{e(desc)}">
<link rel="canonical" href="{url}">
{robots}<meta name="theme-color" content="#3F5E4E">
<meta property="og:type" content="website">
<meta property="og:site_name" content="Palawan Staycation">
<meta property="og:title" content="{e(full_title)}">
<meta property="og:description" content="{e(desc)}">
<meta property="og:url" content="{url}">
<meta property="og:image" content="{BASE}{image}">
<meta property="og:image:alt" content="Palawan Staycation at Camella Manors Verdant, Puerto Princesa">
<meta property="og:locale" content="en_PH">
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:title" content="{e(full_title)}">
<meta name="twitter:description" content="{e(desc)}">
<meta name="twitter:image" content="{BASE}{image}">
<link rel="icon" href="{r}favicon.ico" sizes="32x32">
<link rel="icon" href="{r}assets/brand/icon-192.png" type="image/png" sizes="192x192">
<link rel="apple-touch-icon" href="{r}assets/brand/apple-touch-icon.png">
<link rel="manifest" href="{r}site.webmanifest">
<link rel="preload" href="{r}fonts/cormorant.woff2" as="font" type="font/woff2" crossorigin>
<link rel="preload" href="{r}fonts/jost.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="{r}css/site.css">
{sch}</head>
'''


def wordmark(r, tag='a'):
    return (f'<a class="wordmark" href="{r}index.html" aria-label="Palawan Staycation, home">'
            '<span class="wordmark__top" aria-hidden="true">PALAWAN</span>'
            '<span class="wordmark__main" aria-hidden="true">Staycation</span></a>')


def promo(r):
    p = SITE.get('promo') or {}
    if not p.get('show'):
        return ''
    return (f'<div class="ribbon" id="promo" data-ends="{e(p["endsAfter"])}" hidden>'
            f'{e(p["text"])} <a href="{r}index.html#inquire">{e(p["cta"])}</a>'
            '<button class="ribbon__close" type="button" aria-label="Close offer">&times;</button></div>')


def header(r):
    return f'''<a class="skip" href="#main">Skip to content</a>
<header class="site-header">
{promo(r)}
<div class="site-header__bar">
  <button class="menu-btn" type="button" data-open-menu aria-controls="drawer" aria-expanded="false"><span class="menu-btn__icon" aria-hidden="true"></span><span class="menu-btn__label">Menu</span><span class="sr-only">Open menu</span></button>
  {wordmark(r)}
  <div class="header-book"><a class="btn btn--primary" href="{r}index.html#inquire">Book direct</a></div>
</div>
</header>
<div class="drawer" id="drawer" aria-hidden="true">
  <div class="drawer__scrim" data-close-menu></div>
  <div class="drawer__panel" role="dialog" aria-modal="true" aria-label="Menu">
    <button class="drawer__close" type="button" data-close-menu><span aria-hidden="true">&times;</span> Close</button>
    <nav aria-label="Main">
      <ul>
        <li><a href="{r}index.html">Home</a></li>
        <li><a href="{r}index.html#stays">The stays</a></li>
        <li><a href="{r}index.html#inside">Inside your stay</a></li>
        <li><a href="{r}index.html#grounds">The grounds</a></li>
        <li><a href="{r}index.html#gallery">Gallery</a></li>
        <li><a href="{r}journal/index.html">Explore Puerto Princesa</a></li>
        <li><a href="{r}index.html#reviews">Guest reviews</a></li>
        <li><a href="{r}index.html#location">Location</a></li>
        <li><a href="{r}house-rules.html">House rules &amp; FAQ</a></li>
      </ul>
    </nav>
    <div class="drawer__foot">
      <p>{e(SITE['locationLine'][3:])}<br>{e(SITE['address']['locality'])}</p>
      <p><a href="{wa_link()}" target="_blank" rel="noopener">WhatsApp {e(SITE['contact']['whatsappDisplay'])}</a><br>
      <a href="mailto:{SITE['contact']['email']}">{e(SITE['contact']['email'])}</a></p>
      <a class="btn btn--light" href="{r}index.html#inquire">Book direct</a>
    </div>
  </div>
</div>
'''


def footer(r):
    s = SITE['social']
    soc = []
    for key, label in (('facebook', 'Facebook'), ('instagram', 'Instagram'), ('threads', 'Threads'), ('pinterest', 'Pinterest'), ('airbnb', 'Airbnb')):
        if s.get(key):
            soc.append(f'<a href="{e(s[key])}" target="_blank" rel="noopener" aria-label="Palawan Staycation on {label}">{icon(key)}</a>')
    c = SITE['contact']
    links = [('Stays', 'index.html#stays'), ('Inside', 'index.html#inside'), ('Explore', 'journal/index.html'),
             ('Reviews', 'index.html#reviews'), ('Location', 'index.html#location'), ('FAQ', 'house-rules.html#faq'),
             ('House rules', 'house-rules.html'), ('Privacy', 'privacy.html')]
    lk = ''.join(f'<li><a href="{r}{h}">{t}</a></li>' for t, h in links)
    return f'''<footer class="site-footer">
  <div class="wrap">
    <div class="footer-top">
      <div>
        {wordmark(r)}
        <p>{e(SITE['address']['street'])},<br>{e(SITE['address']['locality'])}, {SITE['address']['region']} {SITE['address']['postalCode']}</p>
        <p class="small">{e(SITE['managedBy'])}</p>
      </div>
      <div class="footer-contact">
        <span class="eyebrow eyebrow--light">Reservations</span>
        <a href="{wa_link()}" target="_blank" rel="noopener">WhatsApp {e(c['whatsappDisplay'])}</a>
        <a href="tel:{c['phone']}">Call {e(c['phoneDisplay'])}</a>
        <a href="mailto:{c['email']}">{e(c['email'])}</a>
      </div>
      <div>
        <span class="eyebrow eyebrow--light">Follow</span>
        <div class="socials">{''.join(soc)}</div>
      </div>
    </div>
    <nav aria-label="Footer" style="margin-top:44px"><ul class="footer-links">{lk}</ul></nav>
    <div class="footer-bottom">
      <span>&copy; {YEAR} Palawan Staycation</span>
      <span aria-hidden="true">·</span>
      <a href="{SITE['lendez']['url']}" target="_blank" rel="noopener">{e(SITE['lendez']['label'])}</a>
    </div>
  </div>
</footer>
'''


def chrome_end(r, with_direct_card=True):
    c = SITE['contact']
    card = ''
    if with_direct_card:
        items = ''.join(f'<li>{x}</li>' for x in C.DIRECT_SHORT)
        card = f'''<aside class="direct-card" id="direct-card" hidden aria-label="Why book direct">
  <button class="direct-card__close" type="button" aria-label="Close">&times;</button>
  <span class="eyebrow">Book direct</span>
  <h2>Talk to us, not a platform</h2>
  <ul class="ticks">{items}</ul>
  <a class="btn btn--primary btn--sm" href="{r}index.html#inquire">Send an inquiry</a>
</aside>'''
    return f'''<a class="wa-float" href="{wa_link('Hello Palawan Staycation, I would like to ask about a stay.')}" target="_blank" rel="noopener" aria-label="Chat with us on WhatsApp">{icon('whatsapp')}</a>
{card}
<div class="lightbox" id="lightbox" aria-hidden="true" role="dialog" aria-modal="true" aria-label="Photo viewer">
  <div class="lightbox__stage"></div>
  <p class="lightbox__cap"></p>
  <button class="lightbox__btn lightbox__close" type="button" aria-label="Close">{icon('close')}</button>
  <button class="lightbox__btn lightbox__prev" type="button" aria-label="Previous">{icon('left')}</button>
  <button class="lightbox__btn lightbox__next" type="button" aria-label="Next">{icon('right')}</button>
</div>
<script>window.PS_CONFIG={{"whatsapp":"{c['whatsapp']}","email":"{c['email']}"}};</script>
<script src="{r}js/site.js" defer></script>
</body>
</html>
'''


def page(path, r, title, desc, body, solid=False, schema=None, image='og-image.jpg', noindex=False, direct_card=True):
    cls = ' class="solid-header"' if solid else ''
    return (head(title, desc, path, r, image, schema, noindex) + f'<body{cls}>\n' + header(r) +
            f'<main id="main">\n{body}\n</main>\n' + footer(r) + chrome_end(r, direct_card))


# ---------- schema ----------
def business_schema():
    a, c, s = SITE['address'], SITE['contact'], SITE['social']
    return {
        '@context': 'https://schema.org', '@type': 'LodgingBusiness', '@id': BASE + '#business',
        'name': SITE['name'], 'url': BASE, 'image': [BASE + 'og-image.jpg', BASE + 'assets/img/grounds-pool-1600.webp'],
        'description': C.META_HOME,
        'telephone': c['phone'], 'email': c['email'],
        'address': {'@type': 'PostalAddress', 'streetAddress': a['street'], 'addressLocality': 'Puerto Princesa City',
                    'addressRegion': a['region'], 'postalCode': a['postalCode'], 'addressCountry': a['country']},
        'checkinTime': '14:00', 'checkoutTime': '12:00', 'petsAllowed': True, 'smokingAllowed': False,
        'amenityFeature': [{'@type': 'LocationFeatureSpecification', 'name': n, 'value': True} for n in C.SCHEMA_AMENITIES],
        'sameAs': [v for k, v in s.items() if v],
    }


def unit_schema(u):
    return {
        '@context': 'https://schema.org', '@type': 'Apartment', 'name': f"{u['name']}, Palawan Staycation",
        'url': BASE + f"stays/{u['slug']}.html", 'description': u['summary'],
        'image': [BASE + 'assets/img/' + p['src'] + '-960.webp' for p in u['photos'][:3]],
        'occupancy': {'@type': 'QuantitativeValue', 'maxValue': u['guests']},
        'numberOfBedrooms': u['bedrooms'] if isinstance(u['bedrooms'], int) else 0,
        'numberOfBathroomsTotal': u['baths'],
        'containedInPlace': {'@id': BASE + '#business'},
    }


# ---------- components ----------
def spec_items(u):
    br = u['bedrooms'] if isinstance(u['bedrooms'], str) else f"{u['bedrooms']} bedroom{'s' if u['bedrooms'] > 1 else ''}"
    return [f"Up to {u['guests']} guests", br, f"{u['beds']} bed{'s' if u['beds'] > 1 else ''}", f"{u['baths']} bath"]


def rate_html(u):
    if not SITE.get('showRates'):
        return '<span class="rate">Rates on request</span>'
    return f'<span class="rate">from ₱{tbc(e(u["rateFrom"])) if "TBC" in u["rateFrom"] else e(u["rateFrom"])} <small>/ night, to confirm</small></span>'


def carousel(u, r, sizes, label, eager_first=False):
    slides = ''.join(
        f'<div class="carousel__slide">{img(p["src"], p["alt"], r, sizes, eager=(eager_first and i == 0), prefer=1600 if eager_first else 960)}</div>'
        for i, p in enumerate(u['photos']))
    return (f'<div class="carousel" data-carousel data-label="{e(label)}">'
            f'<div class="carousel__track" tabindex="0" aria-label="{e(u["name"])} photos">{slides}</div>'
            f'<button class="carousel__btn carousel__btn--prev" type="button" aria-label="Previous photo">{icon("left")}</button>'
            f'<button class="carousel__btn carousel__btn--next" type="button" aria-label="Next photo">{icon("right")}</button>'
            '<div class="carousel__dots"></div></div>')


def unit_card(u, r):
    specs = ''.join(f'<li>{e(x)}</li>' for x in spec_items(u))
    chips = ''.join(f'<li>{e(x)}</li>' for x in u['features'])
    badge = f'<span class="tag badge">{e(u["badge"])}</span>' if u.get('badge') else ''
    rt = u.get('rating')
    stars = f'<span class="stars"><b>★ {rt["value"]:.2f}</b> · {rt["count"]} reviews</span>' if rt else ''
    return f'''<article class="unit-card reveal">
  <div style="position:relative">{badge}{carousel(u, r, "(min-width: 900px) 580px, 100vw", "photo")}</div>
  <div class="unit-card__body">
    <h3><a href="{r}stays/{u['slug']}.html">{e(u['name'])}</a></h3>
    <p class="unit-card__kicker">{e(u['kicker'])}</p>
    <ul class="specs">{specs}</ul>
    <p class="muted">{e(u['summary'])}</p>
    <ul class="chips">{chips}</ul>
    <div class="unit-card__meta">{rate_html(u)}{stars}</div>
    <div class="btn-row">
      <a class="btn btn--primary" href="{r}index.html#inquire" data-inquire="{e(u['name'])}">Inquire</a>
      <a class="btn btn--line" href="{e(u['airbnb'])}" target="_blank" rel="noopener">View on Airbnb</a>
    </div>
    <p style="margin:16px 0 0"><a class="link-arrow" href="{r}stays/{u['slug']}.html">See the {e(u['name'].split(' with')[0])}</a></p>
  </div>
</article>'''


def faq_html(items):
    return '<div class="faq">' + ''.join(
        f'<details><summary>{e(q)}</summary><div class="answer">{tbc(a)}</div></details>' for q, a in items) + '</div>'


def inquiry_form():
    opts = ''.join(f'<option>{e(u["name"])}</option>' for u in UNITS)
    guests = ''.join(f'<option{" selected" if g == 2 else ""}>{g}</option>' for g in range(1, 7))
    return f'''<form class="inquiry reveal" id="inquiry-form" novalidate>
  <div class="form-grid">
    <div class="field"><label for="f-in">Check-in</label><input id="f-in" name="checkin" type="date" required></div>
    <div class="field"><label for="f-out">Check-out</label><input id="f-out" name="checkout" type="date" required></div>
    <div class="field"><label for="f-guests">Guests</label><select id="f-guests" name="guests">{guests}</select></div>
    <div class="field"><label for="f-unit">Unit</label><select id="f-unit" name="unit">{opts}<option>Not sure yet</option></select></div>
    <div class="field field--full"><label for="f-name">Your name</label><input id="f-name" name="name" type="text" autocomplete="name" required></div>
    <div class="field field--full"><label for="f-msg">Message <span style="text-transform:none;letter-spacing:0">(optional)</span></label><textarea id="f-msg" name="message" placeholder="Arrival time, airport pickup, tours, a cot for the little one…"></textarea></div>
  </div>
  <p class="form-error" role="alert" aria-live="polite"></p>
  <div class="form-actions">
    <button class="btn btn--primary" type="submit">{icon('whatsapp')} Send on WhatsApp</button>
    <button class="btn btn--line" type="button" data-send-email>{icon('mail')} Send by email</button>
  </div>
  <p class="form-hint">Your message opens in WhatsApp or your email app, ready to send. Nothing is stored on this website. We usually reply within the day.</p>
</form>'''


def hero_video(r):
    return f'''<div class="hero__media">
  <img src="{r}assets/video/hero-poster-960.webp" srcset="{r}assets/video/hero-poster-960.webp 960w, {r}assets/video/hero-poster.webp 1600w" sizes="100vw" width="1600" height="900" alt="Aerial view of turquoise water and a white-sand beach in Palawan" fetchpriority="high">
  <video data-hero muted loop playsinline preload="none" aria-hidden="true" style="opacity:0;transition:opacity 1.2s">
    <source data-src="{r}assets/video/hero-1600.webm" data-src-sm="{r}assets/video/hero-960.webm" type="video/webm">
    <source data-src="{r}assets/video/hero-1600.mp4" data-src-sm="{r}assets/video/hero-960.mp4" type="video/mp4">
  </video>
</div>'''


# Large tiles in the 4-column gallery: 2 big (4 cells each) + 16 small = 24 cells = 6 full rows
GALLERY_BIG = {'grounds-pool'}


# ---------- pages ----------
def build_home():
    r = ''
    cards = '\n'.join(unit_card(u, r) for u in UNITS)
    inside = ''.join(
        f'''<article class="feature-card reveal"><div class="feature-card__img">{img(src, alt, r, "(min-width: 900px) 380px, 100vw")}<span class="feature-card__label">{e(t)}</span></div>
<ul>{''.join(f"<li>{e(x)}</li>" for x in items)}</ul></article>''' for t, src, alt, items in C.INSIDE)
    grounds_list = ''.join(f'<li>{e(x)}</li>' for x in C.GROUNDS)
    mosaic = ''.join(f'<figure>{img(s, a, r, "(min-width: 900px) 400px, 50vw")}<figcaption class="tag">{e(cap)}</figcaption></figure>' for s, a, cap in C.GROUNDS_PHOTOS)
    direct = ''.join(f'<li>{x}</li>' for x in C.DIRECT)
    gal = []
    for g in C.GALLERY:
        if g[0] == 'video':
            _, base, alt = g
            gal.append(f'''<button class="gallery__item gallery__item--big" type="button" data-video="assets/video/{base}.mp4" data-webm="assets/video/{base}.webm" data-poster="assets/video/{base}-poster.webp" data-alt="{e(alt)}" aria-label="Play video: {e(alt)}">
<img src="assets/video/{base}-poster.webp" width="720" height="720" alt="{e(alt)}" loading="lazy" decoding="async"><span class="gallery__play"><span>{icon('play')}</span></span></button>''')
        else:
            s, alt = g
            gal.append(f'<button class="gallery__item{" gallery__item--big" if s in GALLERY_BIG else ""}" type="button" data-full="{full_of(s, r)}" data-alt="{e(alt)}" aria-label="Open photo: {e(alt)}">{img(s, alt, r, "(min-width: 1200px) 580px, (min-width: 600px) 33vw, 50vw", prefer=960 if s in GALLERY_BIG else 560)}</button>')
    explore = ''.join(f'''<a class="explore-card reveal" href="journal/{a['slug']}.html">
<div class="explore-card__img">{img(a['image'], a['image_alt'], r, "(min-width: 900px) 280px, (min-width: 600px) 50vw, 100vw")}</div>
<span class="explore-card__meta">{e(a['category'])} · {a['read']} min read</span><h3>{e(a['title'])}</h3><p>{e(a['dek'])}</p></a>''' for a in C.ARTICLES)
    reviews = ''.join(f'''<figure class="review reveal"><div class="review__stars" aria-label="5 out of 5 stars">★★★★★</div>
<blockquote>“{e(t)}”</blockquote><figcaption><b>{e(n)}</b>{e(loc)} · Airbnb · {e(dt)}</figcaption></figure>''' for n, loc, dt, t in C.REVIEWS)
    rt = SITE['rating']
    c = SITE['contact']
    body = f'''
<section class="hero" aria-label="Welcome">
{hero_video(r)}
  <div class="hero__content">
    <p class="hero__eyebrow">Camella Manors Verdant · Puerto Princesa</p>
    <h1>A calm home base in <em>Puerto Princesa</em></h1>
    <p class="hero__sub">Fully furnished condo stays in a quiet, gated community, 10–15 minutes from the airport. Pool, gym and parking included.</p>
    <div class="btn-row"><a class="btn btn--glass" href="#inquire">Book direct</a><a class="btn btn--glass" href="#stays">View the stays</a></div>
  </div>
  <a class="hero__scroll" href="#welcome">Scroll</a>
</section>

<section class="section" id="welcome">
  <div class="wrap split">
    <div class="split__media reveal">{img('grounds-pool-garden', 'The pool at Camella Manors Verdant with the clubhouse and pine trees behind', r, '(min-width: 900px) 560px, 100vw')}</div>
    <div class="reveal">
      <span class="eyebrow">Welcome</span>
      <h2>Your quiet corner of Palawan</h2>
      <p class="lead">Palawan Staycation is a small collection of furnished condo homes inside Camella Manors Verdant, a green, gated community in Bancao-Bancao.</p>
      <p>Come back from the islands to a cool, clean apartment with your own kitchen and a balcony. The airport is 4.8 km away and the city centre a short tricycle ride, yet the grounds stay calm, with a pool, a gym and gardens to wander.</p>
      <p>Each stay is looked after by a local team who answer your messages, sort out the small things and help you plan the rest: airport pickup, tours and rentals.</p>
      <p class="signature">Maayong pag-abot. Welcome.</p>
    </div>
  </div>
</section>

<section class="trust" aria-label="At a glance">
  <div class="wrap"><ul>
    <li><strong>{rt['value']}</strong><span>Airbnb host rating</span></li>
    <li><strong>{rt['count']}</strong><span>Guest reviews</span></li>
    <li><strong>Guest Favorite</strong><span>One-Bedroom on Airbnb</span></li>
    <li><strong>4.8 km</strong><span>From the airport</span></li>
  </ul></div>
</section>

<section class="section" id="stays">
  <div class="wrap">
    <div class="section-head reveal"><span class="eyebrow">The stays</span><h2>Four ways to stay</h2><p>From a studio for two to a two-bedroom for the whole family. Every unit has air conditioning, Wi-Fi, a kitchen and a smart TV.</p></div>
    <div class="units">{cards}</div>
  </div>
</section>

<section class="section section--shell" id="inside">
  <div class="wrap">
    <div class="section-head reveal"><span class="eyebrow">Inside your stay</span><h2>Everything for slow mornings</h2><p>What you will find in every unit.</p></div>
    <div class="cards-3">{inside}</div>
    <p class="note reveal" style="max-width:640px;margin:32px auto 0">The units don't have a washing machine. Message us and we'll point you to laundry options nearby.</p>
  </div>
</section>

<section class="section" id="grounds">
  <div class="wrap split">
    <div class="reveal">
      <span class="eyebrow">The grounds</span>
      <h2>Pool, gym and gardens, all included</h2>
      <p>Camella Manors Verdant is a gated community with security at the gate day and night. Take an early swim, use the gym, or walk the jogging trail while the kids try the play park.</p>
      <ul class="ticks ticks--2">{grounds_list}</ul>
    </div>
    <div class="mosaic reveal">{mosaic}</div>
  </div>
</section>

<section class="section" style="padding-top:0" id="book-direct">
  <div class="wrap">
    <div class="direct reveal">
      <div>
        <span class="eyebrow">Book direct</span>
        <h2>Speak with the people who look after your stay</h2>
        <p>Send us your dates and we'll reply with availability and the best rate for your stay.</p>
        <div class="btn-row" style="margin-top:24px"><a class="btn btn--light" href="#inquire">Send an inquiry</a><a class="btn btn--glass" href="{wa_link('Hello Palawan Staycation, I would like to ask about a stay.')}" target="_blank" rel="noopener">{icon('whatsapp')} WhatsApp</a></div>
      </div>
      <ul class="ticks">{direct}</ul>
      <span class="direct__monogram" aria-hidden="true">PS</span>
    </div>
  </div>
</section>

<section class="section section--shell" id="gallery">
  <div class="wrap">
    <div class="section-head reveal"><span class="eyebrow">Gallery</span><h2>A look around</h2><p>Real photos of our units and the grounds. Tap any photo to see it larger.</p></div>
    <div class="gallery" data-lightbox>{''.join(gal)}</div>
  </div>
</section>

<section class="section" id="explore">
  <div class="wrap">
    <div class="section-head reveal"><span class="eyebrow">Explore Puerto Princesa</span><h2>Days out from your door</h2><p>Short guides to the places our guests ask about most. We can help arrange tours and transport for any of them.</p></div>
    <div class="explore">{explore}</div>
    <p class="gallery-more reveal"><a class="link-arrow" href="journal/index.html">All guides</a></p>
  </div>
</section>

<section class="section section--sea" id="reviews">
  <div class="wrap">
    <div class="section-head reveal"><span class="eyebrow">Guest reviews</span><h2>In our guests' words</h2>
      <div class="rating-head"><strong>{rt['value']}</strong><span>★ {rt['source']} · {rt['count']} reviews</span></div></div>
    <div class="reviews">{reviews}</div>
  </div>
</section>

<section class="band section" id="location">
  <div class="band__media">{img('grounds-building', '', r, '100vw', prefer=960)}</div>
  <div class="wrap">
    <div class="section-head reveal"><span class="eyebrow eyebrow--light">Location</span><h2>Find your way home</h2><p>{e(SITE['address']['street'])}, {e(SITE['address']['locality'])}, Palawan {SITE['address']['postalCode']}</p></div>
    <div class="circles">
      <div class="reveal"><div class="circle__icon">{icon('pin')}</div><h3>The address</h3><p>Camella Manors Verdant, Gabinete Road, Bancao-Bancao. Show the guard at the main gate your booking name.</p><a class="btn btn--glass btn--sm" href="https://www.google.com/maps/dir/?api=1&amp;destination=Camella+Manors+Verdant,+Gabinete+Road,+Puerto+Princesa" target="_blank" rel="noopener">Get directions</a></div>
      <div class="reveal"><div class="circle__icon">{icon('plane')}</div><h3>From the airport</h3><p>Puerto Princesa International Airport is 4.8 km away, about 10–15 minutes by taxi, tricycle or van. Airport pickup can be arranged on request at an extra cost.</p></div>
      <div class="reveal"><div class="circle__icon">{icon('chat')}</div><h3>Reservations</h3><p><a href="{wa_link()}" target="_blank" rel="noopener">WhatsApp {e(c['whatsappDisplay'])}</a><br><a href="tel:{c['phone']}">Call {e(c['phoneDisplay'])}</a><br><a href="mailto:{c['email']}">{e(c['email'])}</a></p></div>
    </div>
    <div class="map reveal"><iframe title="Map of Camella Manors Verdant, Puerto Princesa" src="https://maps.google.com/maps?q=Camella%20Manors%20Verdant%2C%20Gabinete%20Road%2C%20Puerto%20Princesa&amp;z=15&amp;output=embed" loading="lazy" referrerpolicy="no-referrer-when-downgrade"></iframe></div>
  </div>
</section>

<section class="section" id="faq">
  <div class="wrap wrap--narrow">
    <div class="section-head reveal"><span class="eyebrow">House rules &amp; FAQ</span><h2>Good to know</h2><p>Honest answers to what guests ask before booking.</p></div>
    <div class="reveal">{faq_html(C.FAQ[:8])}</div>
    <p class="gallery-more reveal"><a class="link-arrow" href="house-rules.html">Full house rules and FAQ</a></p>
  </div>
</section>

<section class="section section--shell" id="inquire">
  <div class="wrap wrap--narrow">
    <div class="section-head reveal"><span class="eyebrow">Inquire</span><h2>Plan your stay</h2><p>Tell us your dates and who's coming. Your message opens in WhatsApp, ready to send, and we'll reply with availability and rates.</p></div>
    {inquiry_form()}
  </div>
</section>
'''
    write('index.html', page('', r, 'Palawan Staycation · Condo stays at Camella Manors Verdant, Puerto Princesa',
                             C.META_HOME, body, schema=[business_schema()]))


def build_unit(i, u):
    r = '../'
    prev_u, next_u = UNITS[i - 1], UNITS[(i + 1) % len(UNITS)]
    specs = [('users', f"{u['guests']}", 'Guests' + (f" ({u['guestsNote']})" if u.get('guestsNote') else '')),
             ('door', str(u['bedrooms']), 'Bedrooms' if not isinstance(u['bedrooms'], str) else 'Layout'),
             ('bed', str(u['beds']), 'Beds'), ('bath', str(u['baths']), 'Bathroom'),
             ('balcony', 'Yes' if u.get('balcony') else 'No', 'Balcony'), ('leaf', 'Included', 'Pool & gym')]
    spec = ''.join(f'<div class="spec">{icon(ic)}<b>{e(v)}</b><span>{e(l)}</span></div>' for ic, v, l in specs)
    intro = ''.join(f'<p{" class=\"lead\"" if k == 0 else ""}>{e(p)}</p>' for k, p in enumerate(u['intro']))
    acc = [('In the unit', '<ul class="ticks">' + ''.join(f'<li>{e(x)}</li>' for x in C.IN_UNIT) + '</ul>'),
           ('Building amenities', '<ul class="ticks">' + ''.join(f'<li>{e(x)}</li>' for x in C.GROUNDS) + '</ul>'),
           ('Good to know', '<ul class="ticks">' + ''.join(f'<li>{tbc(x)}</li>' for x in C.GOOD_TO_KNOW + [f"Bed size: {u['bedSize']}"]) + '</ul>')]
    accordion = '<div class="faq">' + ''.join(f'<details{" open" if k == 0 else ""}><summary>{t}</summary><div class="answer">{tbc(b)}</div></details>' for k, (t, b) in enumerate(acc)) + '</div>'
    photos = ''.join(f'<button type="button" data-full="{full_of(p["src"], r)}" data-alt="{e(p["alt"])}" aria-label="Open photo: {e(p["alt"])}">{img(p["src"], p["alt"], r, "(min-width: 900px) 260px, 50vw", prefer=560)}</button>' for p in u['photos'])
    rt = u.get('rating')
    stars = f'<p class="stars" style="margin:6px 0 0"><b>★ {rt["value"]:.2f}</b> · {rt["count"]} reviews on Airbnb</p>' if rt else ''
    badge = f'<p><span class="tag" style="background:var(--sea-soft)">{e(u["badge"])}</span></p>' if u.get('badge') else ''
    body = f'''
<section class="unit-hero" aria-label="{e(u['name'])} photos">
  {carousel(u, r, '100vw', 'photo', eager_first=True)}
  <div class="unit-hero__title"><div class="wrap" style="padding:0"><span class="eyebrow">{e(u['kicker'])}</span><h1>{e(u['name'])}</h1></div></div>
</section>
<div class="wrap">
  <nav class="prevnext" aria-label="Other stays">
    <a href="{prev_u['slug']}.html">{icon('left')}<span>{e(prev_u['name'])}</span></a>
    <a href="{next_u['slug']}.html"><span>{e(next_u['name'])}</span>{icon('right')}</a>
  </nav>
</div>
<section class="section" style="padding-top:clamp(40px,6vw,72px)">
  <div class="wrap unit-layout">
    <div>
      <p class="breadcrumb"><a href="../index.html">Home</a> / <a href="../index.html#stays">Stays</a> / {e(u['name'])}</p>
      {intro}
      <div class="spec-grid">{spec}</div>
      {accordion}
      <div class="unit-photos" data-lightbox>{photos}</div>
    </div>
    <aside class="aside-card">
      <span class="eyebrow">Your stay</span>
      <h2 style="font-size:1.9rem">{e(u['name'])}</h2>
      {badge}
      {rate_html(u)}
      {stars}
      <ul class="specs" style="margin-top:14px">{''.join(f"<li>{e(x)}</li>" for x in spec_items(u))}</ul>
      <a class="btn btn--primary" href="../index.html#inquire" data-inquire="{e(u['name'])}">Inquire</a>
      <a class="btn btn--line" href="{e(u['airbnb'])}" target="_blank" rel="noopener">View on Airbnb</a>
      <p class="small muted" style="margin:14px 0 0">Check-in after 2:00 PM · Check-out 12:00 PM</p>
    </aside>
  </div>
</section>
<section class="book-band">
  <div class="wrap">
    <span class="eyebrow eyebrow--light">Book your stay</span>
    <h2>Ready when you are</h2>
    <p>Send your dates on WhatsApp and we'll confirm availability and the rate for the {e(u['name'])}.</p>
    <div class="btn-row"><a class="btn btn--light" href="{wa_link('Hello Palawan Staycation, I would like to ask about the ' + u['name'] + '.')}" target="_blank" rel="noopener">{icon('whatsapp')} Inquire on WhatsApp</a><a class="btn btn--glass" href="{e(u['airbnb'])}" target="_blank" rel="noopener">View on Airbnb</a></div>
  </div>
</section>
'''
    desc = f"{u['name']} at Camella Manors Verdant, Puerto Princesa: {u['summary']} Pool, gym and parking included."
    write(f"stays/{u['slug']}.html", page(f"stays/{u['slug']}.html", r, f"{u['name']} · Puerto Princesa condo", desc, body,
                                          schema=[unit_schema(u)], image='og-image.jpg'))


def build_journal():
    r = '../'
    cards = ''.join(f'''<a class="explore-card reveal" href="{a['slug']}.html">
<div class="explore-card__img" style="aspect-ratio:3/2">{img(a['image'], a['image_alt'], r, "(min-width: 900px) 560px, (min-width: 600px) 50vw, 100vw")}</div>
<span class="explore-card__meta">{e(a['category'])} · {e(a['date'])} · {a['read']} min read</span><h3>{e(a['title'])}</h3><p>{e(a['dek'])}</p></a>''' for a in C.ARTICLES)
    body = f'''
<section class="page-hero" aria-label="Explore Puerto Princesa">
  <div class="page-hero__media">{img('stock-nagtabon-aerial', 'Aerial view of Nagtabon Beach, Puerto Princesa, with palm forest and calm blue water', r, '100vw', eager=True, prefer=1600)}</div>
  <div class="page-hero__content"><span class="eyebrow">Travel journal</span><h1>Explore Puerto Princesa</h1></div>
</section>
<section class="section">
  <div class="wrap">
    <p class="lead" style="max-width:720px;margin:0 auto clamp(40px,6vw,64px);text-align:center">Short, practical guides to the city and the bay, written for guests staying with us in Bancao-Bancao.</p>
    <h2 class="sr-only">All guides</h2>
    <div class="journal-list">{cards}</div>
  </div>
</section>'''
    write('journal/index.html', page('journal/', r, 'Explore Puerto Princesa · Travel journal',
                                     'Short guides to the Underground River, Honda Bay, the Baywalk and where to eat in Puerto Princesa, from Palawan Staycation.', body))
    for a in C.ARTICLES:
        toc = ''.join(f'<li><a href="#{sid}">{e(h)}</a></li>' for sid, h, _ in a['sections'])
        secs = ''.join(f'<h2 id="{sid}">{e(h)}</h2>{tbc(b)}' for sid, h, b in a['sections'])
        body = f'''
<header class="article-head wrap wrap--narrow">
  <p class="breadcrumb"><a href="../index.html">Home</a> / <a href="index.html">Journal</a> / {e(a['category'])}</p>
  <span class="eyebrow">{e(a['category'])} · Puerto Princesa guide</span>
  <h1 style="font-size:clamp(2.4rem,6vw,4rem)">{e(a['title'])}</h1>
  <p class="byline">By the Palawan Staycation team · {e(a['date'])} · {a['read']} min read</p>
</header>
<figure class="article-hero">{img(a['image'], a['image_alt'], r, '(min-width: 1100px) 1050px, 100vw', eager=True, prefer=1600)}<figcaption>{e(a['image_alt'])}</figcaption></figure>
<article class="wrap wrap--narrow prose" style="padding-bottom:var(--pad)">
  <p class="lead">{e(a['lead'])}</p>
  <nav class="toc" aria-label="In this story"><span class="eyebrow">In this story</span><ol>{toc}</ol></nav>
  {secs}
  <div class="direct" style="margin-top:48px"><div><span class="eyebrow">Staying with us?</span><h2 style="font-size:2rem">We can help you plan it</h2><p>Ask us about tours, transfers and rentals when you book.</p><a class="btn btn--light" href="{wa_link('Hello Palawan Staycation, I have a question about ' + a['title'] + '.')}" target="_blank" rel="noopener">{icon('whatsapp')} Ask on WhatsApp</a></div></div>
  <p style="margin-top:40px"><a class="link-arrow" href="index.html">More guides</a></p>
</article>'''
        write(f"journal/{a['slug']}.html", page(f"journal/{a['slug']}.html", r, a['title'], a['dek'], body, solid=True))


def build_rules():
    r = ''
    rules = ''.join(f'<li>{tbc(x)}</li>' for x in C.HOUSE_RULES)
    body = f'''
<section class="page-intro wrap wrap--narrow">
  <span class="eyebrow">House rules &amp; FAQ</span>
  <h1>Good to know before you arrive</h1>
  <p class="lead" style="margin-top:18px">A few simple rules keep the community quiet and safe for everyone, and the answers below cover what guests ask us most.</p>
</section>
<section class="section" style="padding-top:0">
  <div class="wrap wrap--narrow">
    <h2>House rules</h2>
    <ul class="ticks" style="margin-top:24px">{rules}</ul>
    <h2 id="faq" style="margin-top:64px">Frequently asked questions</h2>
    {faq_html(C.FAQ)}
  </div>
</section>'''
    write('house-rules.html', page('house-rules.html', r, 'House rules & FAQ',
                                   'Check-in times, house rules, pets, visitors, power, Wi-Fi and payment: honest answers for guests of Palawan Staycation in Puerto Princesa.', body, solid=True))


def build_privacy():
    body = f'''
<section class="page-intro wrap wrap--narrow"><span class="eyebrow">Privacy</span><h1>Privacy policy</h1><p class="muted">Last updated 5 December 2026</p></section>
<section class="wrap wrap--narrow legal prose">{C.PRIVACY.format(email=SITE['contact']['email'], wa=SITE['contact']['whatsappDisplay'])}</section>'''
    write('privacy.html', page('privacy.html', '', 'Privacy policy', 'How Palawan Staycation handles the details you send through this website.', body, solid=True))


def build_404():
    body = '''<section class="page-intro wrap wrap--narrow" style="padding-bottom:var(--pad)"><span class="eyebrow">Page not found</span><h1>This page has wandered off</h1>
<p class="lead" style="margin:18px 0 32px">The link may be old. Let's get you back on track.</p><div class="btn-row" style="justify-content:center"><a class="btn btn--primary" href="/Camella-Manors-Palawan-Staycation/index.html">Go to the homepage</a></div></section>'''
    # 404 is served from any depth, so it uses absolute paths for the GitHub Pages project URL
    r = '/Camella-Manors-Palawan-Staycation/'
    write('404.html', page('404.html', r, 'Page not found', 'This page could not be found.', body, solid=True, noindex=True, direct_card=False))


def build_meta():
    urls = ['', 'journal/', 'house-rules.html', 'privacy.html'] + [f"stays/{u['slug']}.html" for u in UNITS] + [f"journal/{a['slug']}.html" for a in C.ARTICLES]
    today = datetime.date.today().isoformat()
    sm = '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' + ''.join(
        f'  <url><loc>{BASE}{u}</loc><lastmod>{today}</lastmod></url>\n' for u in urls) + '</urlset>\n'
    write('sitemap.xml', sm)
    write('robots.txt', f'User-agent: *\nAllow: /\n\nSitemap: {BASE}sitemap.xml\n')
    write('site.webmanifest', json.dumps({
        'name': 'Palawan Staycation', 'short_name': 'Palawan Stay', 'start_url': './index.html', 'display': 'browser',
        'background_color': '#F6F1E8', 'theme_color': '#3F5E4E',
        'icons': [{'src': 'assets/brand/icon-192.png', 'sizes': '192x192', 'type': 'image/png'},
                  {'src': 'assets/brand/icon-512.png', 'sizes': '512x512', 'type': 'image/png'}]}, indent=1))


if __name__ == '__main__':
    build_home()
    for i, u in enumerate(UNITS):
        build_unit(i, u)
    build_journal()
    build_rules()
    build_privacy()
    build_404()
    build_meta()
