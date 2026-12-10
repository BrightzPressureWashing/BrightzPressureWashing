"""Shared config and page parts for the three sections of the site:

  /                   home page (pick a business)
  /pressure-washing/  Brightz Pressure Washing
  /detailing/         Detail Buddy Auto Care

Every page-building helper takes a site dict `S` (see SITES) so one set of header, footer,
form and head markup serves all three sections.
"""
import html, json, os, re

# ---------------------------------------------------------------- CONFIG
# Edit these, then run:  python3 tools/build.py
CITY = 'Myrtle Beach, SC'
PHONE_DISPLAY = '(850) 582-5861'
PHONE_TEL = '+18505825861'
EMAIL = 'Gonzaloposas3@gmail.com'
MADE_BY = ('<p class="madeby">Website created by Luciano Alfano. Want an affordable website like this? '
           '<a href="https://nextdaydigital.org/card/" target="_blank" rel="noopener">Contact me</a>.</p>')
FORM_ENDPOINT = ''    # e.g. a Formspree/Basin URL. Empty = the form opens a text message instead.
DESIGN_SAMPLE = True  # shows "Design sample" in the footer; set False at launch

SLOGAN = 'We clean it like we mean it'
SLOGAN_HTML = '<p class="slogan"><span>We clean it like we</span> <em>mean it</em></p>'
PRICE_NOTE = 'Prices shown are starting prices. The final price goes up with the level of dirt and grime, and we confirm it before we start.'
HOURS_HTML = ('Monday to Saturday, 9 am to 7 pm, whenever you book. Closed Sunday.')
AREA_NOTE = ('Based in Socastee and working mainly across Horry County. For jobs of $500 or more we will travel up to about 100 miles.')

AREAS = ['Myrtle Beach', 'Surfside Beach', 'Garden City', 'Murrells Inlet', 'Socastee',
         'Carolina Forest', 'Conway', 'North Myrtle Beach', 'Little River', 'Pawleys Island']

BUILD = {'launch': False, 'url': ''}   # filled in by build.py


def asset_v(rel):
    """Content hash for css/js so phones and CDNs never serve a stale file."""
    import hashlib, pathlib
    f = pathlib.Path(__file__).resolve().parent.parent / rel
    return hashlib.md5(f.read_bytes()).hexdigest()[:8] if f.exists() else '0'


def esc(t):
    return html.escape(t)


# ---------------------------------------------------------------- ICONS
_P = {
 'phone': '<path d="M22 16.9v3a2 2 0 0 1-2.2 2 19.8 19.8 0 0 1-8.6-3.1 19.5 19.5 0 0 1-6-6A19.8 19.8 0 0 1 2.1 4.2 2 2 0 0 1 4.1 2h3a2 2 0 0 1 2 1.7c.1 1 .4 1.9.7 2.8a2 2 0 0 1-.5 2.1L8 9.9a16 16 0 0 0 6 6l1.3-1.3a2 2 0 0 1 2.1-.4c.9.3 1.8.6 2.8.7a2 2 0 0 1 1.7 2z"/>',
 'sms': '<path d="M21 15a2 2 0 0 1-2 2H8l-5 4V5a2 2 0 0 1 2-2h14a2 2 0 0 1 2 2z"/>',
 'msg': '<path d="M21 15a2 2 0 0 1-2 2H8l-5 4V5a2 2 0 0 1 2-2h14a2 2 0 0 1 2 2z"/>',
 'check': '<circle cx="12" cy="12" r="10"/><path d="m8 12.5 3 3 5-6"/>',
 'pin': '<path d="M20 10c0 6-8 12-8 12S4 16 4 10a8 8 0 0 1 16 0z"/><circle cx="12" cy="10" r="3"/>',
 'arrow': '<path d="M5 12h14M13 6l6 6-6 6"/>',
 'menu': '<path d="M4 7h16M4 12h16M4 17h16"/>',
 'spark': '<path d="M12 3l1.8 5.2L19 10l-5.2 1.8L12 17l-1.8-5.2L5 10l5.2-1.8zM19 16l.8 2.2L22 19l-2.2.8L19 22l-.8-2.2L16 19l2.2-.8z"/>',
 'clock': '<circle cx="12" cy="12" r="10"/><path d="M12 6v6l4 2"/>',
 'home': '<path d="M3 11l9-8 9 8M5 10v10h14V10"/>',
 'drop': '<path d="M12 2.5s6 6.2 6 10.6a6 6 0 0 1-12 0C6 8.7 12 2.5 12 2.5z"/><path d="M9.5 14a2.6 2.6 0 0 0 2.2 2.2"/>',
 'car': '<path d="M5 15l1.5-4.6A2 2 0 0 1 8.4 9h7.2a2 2 0 0 1 1.9 1.4L19 15"/><rect x="3" y="15" width="18" height="5" rx="2"/><path d="M6.5 17.5h.01M17.5 17.5h.01"/><path d="M4 11h2M18 11h2"/>',
 'wheel': '<circle cx="12" cy="12" r="9"/><circle cx="12" cy="12" r="2.4"/><path d="M12 14.4V21M9.7 11 3.4 9.4M14.3 11l6.3-1.6"/>',
 'shield': '<path d="M12 3l8 3v6c0 4.5-3.2 8-8 9-4.8-1-8-4.5-8-9V6z"/><path d="m8.5 12 2.5 2.5 4.5-5"/>',
 'plus': '<circle cx="12" cy="12" r="9"/><path d="M12 8v8M8 12h8"/>',
 'star': '<path d="m12 3 2.7 5.6 6.1.9-4.4 4.3 1 6.1L12 17l-5.4 2.9 1-6.1-4.4-4.3 6.1-.9z"/>',
 'leaf': '<path d="M5 19c0-8 5-14 15-14 0 10-6 15-14 15"/><path d="M5 19c3-4 6-6 10-8"/>',
 'paw': '<circle cx="6.5" cy="10" r="2"/><circle cx="17.5" cy="10" r="2"/><circle cx="10" cy="5.5" r="2"/><circle cx="14" cy="5.5" r="2"/><path d="M12 11c-3 0-5.5 3-5.5 5.5 0 1.7 1.3 2.5 2.8 2.5 1 0 1.7-.5 2.7-.5s1.7.5 2.7.5c1.5 0 2.8-.8 2.8-2.5C17.5 14 15 11 12 11z"/>',
 'sun': '<circle cx="12" cy="12" r="4"/><path d="M12 2v3M12 19v3M2 12h3M19 12h3M4.9 4.9 7 7M17 17l2.1 2.1M4.9 19.1 7 17M17 7l2.1-2.1"/>',
}


def svg(name, size=24, sw=2, fill='none'):
    return (f'<svg aria-hidden="true" width="{size}" height="{size}" viewBox="0 0 24 24" fill="{fill}" stroke="currentColor" '
            f'stroke-width="{sw}" stroke-linecap="round" stroke-linejoin="round">{_P[name]}</svg>')


IC = {k: svg(k) for k in _P}
IC['phone'] = svg('phone', 19)
IC['sms'] = svg('sms', 19)
IC['pin'] = svg('pin', 18)
IC['arrow'] = svg('arrow', 18, 2.4)
IC['menu'] = svg('menu', 22, 2.2)
IC['check'] = svg('check', 20, 2.4)

# ---------------------------------------------------------------- SITES
SITES = {
 'home': dict(key='home', folder='', up='', theme='theme-home', name='Brightz & Detail Buddy', short='Home',
              color='#0A1B40', fav='media/favicon-brightz-32.png', touch='media/apple-touch-brightz.png',
              og='media/og-home.jpg', ico='favicon.ico'),
 'pw': dict(key='pw', folder='pressure-washing', up='../', theme='theme-pw', name='Brightz', full='Brightz Pressure Washing',
            sub='Pressure Washing', color='#06214F', fav='media/favicon-brightz-32.png', touch='media/apple-touch-brightz.png',
            og='media/og-brightz.jpg', ico='favicon.ico', icon='media/brightz-house.webp', icon_wh=(640, 456), icon_h=46,
            logo='media/brightz-logo.webp', logo_wh=(640, 557)),
 'db': dict(key='db', folder='detailing', up='../', theme='theme-db', name='Detail Buddy', full='Detail Buddy Auto Care',
            sub='Auto Care', color='#0A1B40', fav='media/favicon-detail-32.png', touch='media/apple-touch-detail.png',
            og='media/og-detail.jpg', ico='favicon.ico', icon='media/detail-buddy-icon.webp', icon_wh=(234, 240), icon_h=50,
            logo='media/detail-buddy-logo.webp', logo_wh=(640, 656)),
}


def page_path(S, page):
    """Site-relative URL path (no leading slash) for a page in section S."""
    if S['folder']:
        return S['folder'] + '/' + ('' if page == 'index.html' else page)
    return '' if page == 'index.html' else page


# ---------------------------------------------------------------- HEAD
def head(S, title, desc, page, schema=None, noindex=False, extra_css=''):
    L, U = BUILD['launch'], BUILD['url']
    robots = '<meta name="robots" content="noindex">\n' if (noindex or not L) else ''
    canon = f'<link rel="canonical" href="{U}/{page_path(S, page)}">\n' if (L and not noindex) else ''
    ogimg = (f'{U}/' if L else S['up']) + S['og']
    ogurl = f'<meta property="og:url" content="{U}/{page_path(S, page)}">\n' if L else ''
    sch = ''.join('<script type="application/ld+json">' + json.dumps(s, separators=(',', ':')) + '</script>\n' for s in (schema or []))
    up = S['up']
    return f'''<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{esc(title)}</title>
<meta name="description" content="{esc(desc)}">
{robots}{canon}<meta name="theme-color" content="{S['color']}">
<meta property="og:type" content="website">
<meta property="og:site_name" content="{esc(S.get('full', S['name']))}">
<meta property="og:title" content="{esc(title)}">
<meta property="og:description" content="{esc(desc)}">
<meta property="og:image" content="{ogimg}">
{ogurl}<meta name="twitter:card" content="summary_large_image">
<link rel="icon" href="{up}favicon.ico?v=3" sizes="any">
<link rel="icon" type="image/png" sizes="32x32" href="{up}{S['fav']}?v=3">
<link rel="apple-touch-icon" href="{up}{S['touch']}?v=3">
<link rel="preload" href="{up}fonts/plus-jakarta-sans-latin-600-normal.woff2" as="font" type="font/woff2" crossorigin>
<link rel="preload" href="{up}fonts/plus-jakarta-sans-latin-800-normal.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="{up}css/site.css?v={asset_v("css/site.css")}">
{sch}<script>document.documentElement.classList.add('js')</script>
</head>
<body class="{S['theme']}">
<a class="skip" href="#main">Skip to content</a>
'''


def business_schema(S, kind='LocalBusiness', area=CITY):
    img = (BUILD['url'] + '/' if BUILD['launch'] else S['up']) + S['og']
    d = {'@context': 'https://schema.org', '@type': kind, 'name': S['name'], 'telephone': PHONE_TEL,
         'areaServed': {'@type': 'City', 'name': area}, 'image': img}
    if BUILD['url']:
        d['url'] = f"{BUILD['url']}/{page_path(S, 'index.html')}"
    if EMAIL:
        d['email'] = EMAIL
    return d


# ---------------------------------------------------------------- CHROME
def bizbar(S):
    up = S['up']
    def a(label, href, key):
        cur = ' aria-current="true"' if S['key'] == key else ''
        return f'<a href="{href}"{cur}>{label}</a>'
    return f'''<div class="bizbar"><div class="wrap">
<nav aria-label="Our businesses">{a('All services', up or './', 'home')}{a('Pressure Washing', up + 'pressure-washing/', 'pw')}{a('Auto Detailing', up + 'detailing/', 'db')}</nav>
<span class="loc">{IC['pin']}Serving {CITY}</span>
</div></div>
'''


def brand(S, cls='brand'):
    w, h = S['icon_wh']
    if S['key'] == 'pw':   # house mascot + BRIGHTZ lettering
        return (f'<a class="{cls} bz" href="index.html" aria-label="{S["full"]} home">'
                f'<img class="bz-house" src="{S["up"]}{S["icon"]}" alt="" width="{w}" height="{h}">'
                f'<span class="bt"><img class="bz-word" src="{S["up"]}media/brightz-text.webp" alt="Brightz" width="900" height="282"><small>{S["sub"]}</small></span></a>')
    return (f'<a class="{cls}" href="index.html" aria-label="{S["full"]} home">'
            f'<img src="{S["up"]}{S["icon"]}" alt="" width="{w}" height="{h}" style="height:{S["icon_h"]}px;width:auto">'
            f'<span class="bt"><b>{S["name"]}</b><small>{S["sub"]}</small></span></a>')


def header(S, nav, cur):
    cp = ' aria-current="page"'
    links = ''.join(f'<a href="{h}"{cp if h == cur else ""}>{t}</a>' for t, h in nav)
    return bizbar(S) + f'''<header class="hdr">
<div class="wrap">
{brand(S)}
<nav id="site-nav" class="nav" aria-label="Main">{links}</nav>
<div class="hdr-right">
<a class="btn btn-primary" href="tel:{PHONE_TEL}" aria-label="Call {PHONE_DISPLAY}">{IC['phone']}<span class="num">{PHONE_DISPLAY}</span></a>
<button class="menu-btn" type="button" aria-expanded="false" aria-controls="site-nav" aria-label="Menu">{IC['menu']}</button>
</div>
</div>
</header>
'''


def other_biz_card(S):
    up = S['up']
    if S['key'] == 'pw':
        return (f'<a class="xlink" href="{up}detailing/"><img src="{up}media/detail-buddy-icon.webp" alt="" width="234" height="240">'
                f'<span><b>Need your car cleaned too?</b>Visit Detail Buddy Auto Care {IC["arrow"]}</span></a>')
    return (f'<a class="xlink" href="{up}pressure-washing/"><img src="{up}media/brightz-house.webp" alt="" width="640" height="456">'
            f'<span><b>Need your home or driveway cleaned?</b>Visit Brightz Pressure Washing {IC["arrow"]}</span></a>')


def footer(S, nav, services, blurb, quote_href='contact.html#quote'):
    svc = ''.join(f'<li><a href="{h}">{t}</a></li>' for t, h in services)
    pages = ''.join(f'<li><a href="{h}">{t}</a></li>' for t, h in nav)
    mail = f'<li><a href="mailto:{EMAIL}">{EMAIL}</a></li>' if EMAIL else ''
    sample = ' Design sample.' if DESIGN_SAMPLE else ''
    up = S['up']
    return f'''<footer class="ftr">
<div class="wrap">
{other_biz_card(S)}
<div class="cols">
<div>
{brand(S, 'brand on-dark')}
<p>{blurb}</p>
</div>
<div><h3>Services</h3><ul>{svc}</ul></div>
<div><h3>Company</h3><ul>{pages}</ul></div>
<div><h3>Contact</h3><ul>
<li><a href="tel:{PHONE_TEL}">{PHONE_DISPLAY}</a></li>
<li><a href="sms:{PHONE_TEL}">Text us</a></li>
{mail}
<li><a href="{up or './'}">Brightz &amp; Detail Buddy home</a></li>
</ul></div>
</div>
<div class="bottom"><span>&copy; {S['full']}.{sample}</span>{('<span class="credits">' + S['credits'] + '</span>') if S.get('credits') else ''}</div>
{MADE_BY}
</div>
</footer>
<div class="sticky" role="region" aria-label="Quick contact">
<a class="btn btn-primary" href="tel:{PHONE_TEL}">{IC['phone']}Call Now</a>
<a class="btn btn-white" href="{quote_href}">Get a quote</a>
</div>
<script src="{up}js/site.js?v={asset_v("js/site.js")}" defer></script>
</body>
</html>
'''


def cta(h, p, quote_href='contact.html#quote', label='Get a quote'):
    return f'''<section class="cta" aria-labelledby="cta-h">
<div class="wrap reveal">
<h2 id="cta-h">{h}</h2>
<p>{p}</p>
<div class="btnrow">
<a class="btn btn-white" href="tel:{PHONE_TEL}">{IC['phone']}Call {PHONE_DISPLAY}</a>
<a class="btn btn-ghost on-dark" href="{quote_href}">{label}</a>
</div>
</div>
</section>
'''


def quote_form(biz, options_html, vehicle=False, service_label='Service needed', form_id='quote-form', msg_label='Anything we should know?'):
    ep = f' data-endpoint="{esc(FORM_ENDPOINT)}"' if FORM_ENDPOINT else ''
    if vehicle == 'both':
        veh = ('<div class="fld"><label for="q-where">City, or your vehicle</label>'
               '<input id="q-where" name="where" type="text" autocomplete="off"></div>')
    elif vehicle:
        veh = ('<div class="fld"><label for="q-veh">Vehicle (year, make, model)</label>'
               '<input id="q-veh" name="vehicle" type="text" autocomplete="off"></div>')
    else:
        veh = ('<div class="fld"><label for="q-addr">Address or city</label>'
               '<input id="q-addr" name="address" type="text" autocomplete="address-level2"></div>')
    return f'''<form id="{form_id}" class="formcard"{ep} data-sms="{PHONE_TEL}" data-biz="{esc(biz)}" data-phone="{PHONE_DISPLAY}">
<div class="fgrid">
<div class="fld"><label for="q-name">Name</label><input id="q-name" name="name" type="text" autocomplete="name" required></div>
<div class="fld"><label for="q-phone">Phone</label><input id="q-phone" name="phone" type="tel" autocomplete="tel" required></div>
{veh}
<div class="fld"><label for="q-svc">{service_label}</label><select id="q-svc" name="service"><option value="">Choose one</option>{options_html}</select></div>
<div class="fld full"><label for="q-msg">{msg_label}</label><textarea id="q-msg" name="message" rows="4"></textarea></div>
<div class="hp" aria-hidden="true"><label>Leave blank <input type="text" name="website" tabindex="-1" autocomplete="off"></label></div>
</div>
<div class="btnrow" style="margin-top:22px;align-items:center">
<button class="btn btn-primary" type="submit">Send my request</button>
<span class="fine">Or call <a href="tel:{PHONE_TEL}">{PHONE_DISPLAY}</a></span>
</div>
<p id="quote-status" class="status" role="status" tabindex="-1" hidden></p>
</form>
'''


def phero(h1, p, crumbs=None, bg_html=''):
    c = ''
    if crumbs:
        c = ('<nav class="crumbs" aria-label="Breadcrumb">' + ' / '.join(f'<a href="{h}">{t}</a>' for t, h in crumbs[:-1])
             + (' / ' if len(crumbs) > 1 else '') + f'<span aria-current="page">{crumbs[-1][0]}</span></nav>')
    cls = ' has-img' if bg_html else ''
    return f'<section class="phero{cls}">{bg_html}<div class="wrap">{c}<h1>{h1}</h1><p>{p}</p></div></section>\n'


def steps_grid(steps):
    return '<div class="grid g3">' + ''.join(
        f'<div class="step card pad reveal"><div class="n" aria-hidden="true">{n}</div><h3>{t}</h3><p>{d}</p></div>'
        for n, t, d in steps) + '</div>'


def feat_grid(items, cls='g4'):
    return f'<div class="grid {cls}">' + ''.join(
        f'<div class="feat card pad reveal"><div class="ic">{IC[i]}</div><h3>{t}</h3><p>{d}</p></div>' for i, t, d in items) + '</div>'


def chips(areas, style=''):
    return ''.join(f'<span class="chip"{style}>{IC["pin"]}{a}</span>' for a in areas)


def booking_url(S, page=''):
    """Booking link for this business/page from booking.json ('' = keep quote buttons).

    booking.json values are either a link string or {"default": link, "pages": {"file.html": link}}."""
    import json
    try:
        with open(os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'booking.json')) as fh:
            v = json.load(fh).get(S.get('key', '')) or ''
    except (OSError, ValueError):
        return ''
    if isinstance(v, dict):
        u = (v.get('pages', {}).get(page) or v.get('default') or '').strip()
    else:
        u = str(v).strip()
    return u if (u.startswith('https://') or re.fullmatch(r'[\w-]+\.html', u)) else ''


def _booking_services(S):
    import json
    try:
        with open(os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'booking.json')) as fh:
            v = json.load(fh).get(S.get('key', '')) or {}
    except (OSError, ValueError):
        return []
    items = v.get('services', []) if isinstance(v, dict) else []
    return [i for i in items if str(i.get('url', '')).startswith('https://')]


def _mins(m):
    m = int(m)
    if m < 60:
        return f'{m} minutes'
    h, r = divmod(m, 60)
    return f'{h} hour' + ('s' if h != 1 else '') if r == 0 else f'{h + r / 60:g} hours'


def booking_chooser(S):
    """Body for book.html: one big row per bookable service (from booking.json 'services'). '' when none."""
    items = _booking_services(S)
    if not items:
        return ''
    def row(i):
        pr = ''
        if i.get('prices'):
            pr = ('<p class="bk-from">Starting at</p><ul class="bk-prices">'
                  + ''.join(f'<li><span>{html.escape(a)}</span><b>{html.escape(b)}</b></li>' for a, b in i['prices']) + '</ul>')
        t = html.escape(i['time']) if i.get('time') else 'About ' + _mins(i['minutes'])
        return (f'<a class="bk reveal" href="{html.escape(i["url"], quote=True)}" target="_blank" rel="noopener">'
                f'<div class="bk-main"><h3>{html.escape(i["name"])}</h3><p class="bk-desc">{html.escape(i.get("blurb", ""))}</p>{pr}</div>'
                f'<div class="bk-side"><span class="bk-time">{t}</span><span class="btn btn-primary">Book this</span></div></a>')
    rows = ''.join(row(i) for i in items)
    b = _booking_builder(S)
    if b:
        cfg = dict(b, phone=PHONE_DISPLAY, tel=PHONE_TEL)
        attr = html.escape(json.dumps(cfg, separators=(',', ':')), quote=True)
        body = (f'<div class="bkb" id="bkb" data-cfg="{attr}"></div>'
                f'<noscript><div class="bk-list">{rows}</div></noscript>')
    else:
        body = f'<div class="bk-list">{rows}</div>'
    return (f'<section class="sec"><div class="wrap narrow">{body}'
            f'<p class="bk-note"><b>Nothing is charged when you book.</b> You pay after the job. Prices shown are starting prices and go up with the level of dirt and grime. We confirm the final price before we start.</p>'
            f'<p class="bk-note" style="margin-top:10px">Not sure which one you need? Call or text <a href="tel:{PHONE_TEL}">{PHONE_DISPLAY}</a> and we will help.</p></div></section>\n')


def _booking_builder(S):
    try:
        with open(os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'booking.json')) as fh:
            v = json.load(fh).get(S.get('key', '')) or {}
    except (OSError, ValueError):
        return None
    b = v.get('builder') if isinstance(v, dict) else None
    return b if isinstance(b, dict) and str(b.get('url', '')).startswith('https://') and b.get('services') else None


def price_table(rows, note='', title='Pricing'):
    """Small price list card. rows = [(label, price)]. Used on service pages and the packages page."""
    r = ''.join(f'<li><span>{html.escape(a)}</span><b>{html.escape(b)}</b></li>' for a, b in rows)
    n = f'<p class="fine">{note}</p>' if note else ''
    return f'<div class="card pad pricebox reveal"><h3>{html.escape(title)}</h3><ul class="pt">{r}</ul>{n}</div>'


def apply_booking(html, S, page=''):
    """Point the 'Get a quote' buttons at the booking link when one is set."""
    url = booking_url(S, page)
    if not url:
        return html
    import re
    pat = re.compile(r'<a([^>]*?)href="(?:contact\.html)?#quote"([^>]*)>(\s*(?:<svg.*?</svg>)?\s*)Get a (?:free )?quote</a>', re.S)
    ext = ' target="_blank" rel="noopener"' if url.startswith('https://') else ''
    return pat.sub(lambda m: f'<a{m.group(1)}href="{url}"{ext}{m.group(2)}>{m.group(3)}Book online</a>', html)


def assemble(S, title, desc, page, nav, services, blurb, body, schema=None, cur=None, noindex=False):
    html = (head(S, title, desc, page, schema or [business_schema(S)], noindex=noindex)
            + header(S, nav, cur or page) + '<main id="main">\n' + body + '</main>\n'
            + footer(S, nav, services, blurb))
    return apply_booking(html, S, page)
