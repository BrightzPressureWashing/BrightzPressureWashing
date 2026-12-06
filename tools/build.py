#!/usr/bin/env python3
"""Builds the Brightz static site into the repo root.

  python3 tools/build.py                       # staging build: noindex, robots blocks crawlers
  python3 tools/build.py --launch --url https://brightz.com   # launch build: indexable, sitemap, canonical

Edit the CONFIG block and the page content below, then re-run. No dependencies.
Anything in [square brackets] is a placeholder for the owner to confirm.
"""
import argparse, html, json, os, re, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
ap = argparse.ArgumentParser()
ap.add_argument('--launch', action='store_true')
ap.add_argument('--url', default='')
args = ap.parse_args()
LAUNCH = args.launch
SITE_URL = args.url.rstrip('/')
if LAUNCH and not SITE_URL:
    sys.exit('--launch needs --url https://your-domain')

# ---------------------------------------------------------------- CONFIG
NAME = 'Brightz'
PHONE_DISPLAY = '(850) 582-5861'
PHONE_TEL = '+18505825861'
CITY = 'Myrtle Beach, SC'
EMAIL = None          # e.g. 'hello@brightz.com' once confirmed
FORM_ENDPOINT = ''    # e.g. a Formspree/Basin URL. Empty = the form opens a text message instead.

def ph(t): return f'<span class="ph">[{html.escape(t)}]</span>'
def esc(t): return html.escape(t)

IC = {
 'phone': '<svg aria-hidden="true" width="19" height="19" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M22 16.9v3a2 2 0 0 1-2.2 2 19.8 19.8 0 0 1-8.6-3.1 19.5 19.5 0 0 1-6-6A19.8 19.8 0 0 1 2.1 4.2 2 2 0 0 1 4.1 2h3a2 2 0 0 1 2 1.7c.1 1 .4 1.9.7 2.8a2 2 0 0 1-.5 2.1L8 9.9a16 16 0 0 0 6 6l1.3-1.3a2 2 0 0 1 2.1-.4c.9.3 1.8.6 2.8.7a2 2 0 0 1 1.7 2z"/></svg>',
 'sms': '<svg aria-hidden="true" width="19" height="19" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M21 15a2 2 0 0 1-2 2H8l-5 4V5a2 2 0 0 1 2-2h14a2 2 0 0 1 2 2z"/></svg>',
 'check': '<svg aria-hidden="true" width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round"><circle cx="12" cy="12" r="10"/><path d="m8 12.5 3 3 5-6"/></svg>',
 'pin': '<svg aria-hidden="true" width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M20 10c0 6-8 12-8 12S4 16 4 10a8 8 0 0 1 16 0z"/><circle cx="12" cy="10" r="3"/></svg>',
 'arrow': '<svg aria-hidden="true" width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round"><path d="M5 12h14M13 6l6 6-6 6"/></svg>',
 'menu': '<svg aria-hidden="true" width="22" height="22" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round"><path d="M4 7h16M4 12h16M4 17h16"/></svg>',
 'spark': '<svg aria-hidden="true" width="24" height="24" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M12 3l1.8 5.2L19 10l-5.2 1.8L12 17l-1.8-5.2L5 10l5.2-1.8zM19 16l.8 2.2L22 19l-2.2.8L19 22l-.8-2.2L16 19l2.2-.8z"/></svg>',
 'clock': '<svg aria-hidden="true" width="24" height="24" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><circle cx="12" cy="12" r="10"/><path d="M12 6v6l4 2"/></svg>',
 'home': '<svg aria-hidden="true" width="24" height="24" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M3 11l9-8 9 8M5 10v10h14V10"/></svg>',
 'msg': '<svg aria-hidden="true" width="24" height="24" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M21 15a2 2 0 0 1-2 2H8l-5 4V5a2 2 0 0 1 2-2h14a2 2 0 0 1 2 2z"/></svg>',
 'quote': '<svg aria-hidden="true" width="28" height="28" viewBox="0 0 24 24" fill="currentColor"><path d="M4 17c0-4 1.5-8 6-10l1 1.6C8.8 9.6 8 11 8 12.5h3V18H4zm9 0c0-4 1.5-8 6-10l1 1.6c-2.200 1.200-3 2.600-3 4.100h3V18h-7z"/></svg>',
}

# ---------------------------------------------------------------- SERVICES
SERVICES = [
 dict(slug='driveway-cleaning', short='Driveways & sidewalks', title='Driveway & Sidewalk Cleaning',
      img='service-driveway-sidewalk-clean-vs-dirty.webp',
      alt='Concrete driveway, grimy on the left half and pressure-washed clean on the right half',
      blurb='Lift dirt, mildew and stains from concrete so it looks fresh again.',
      intro='Concrete takes a beating from weather, tires and foot traffic. A good wash brings back the clean, light color it started with.',
      problems=['Dark mildew and algae streaks','Oil and tire marks','Rust and fertilizer stains','Dirt packed into the surface over time'],
      note='Driveways, sidewalks, walkways and garage aprons'),
 dict(slug='patio-pool-deck-cleaning', short='Patios & pool decks', title='Patio & Pool Deck Cleaning',
      img='service-patio-pool-deck-clean-vs-dirty.webp',
      alt='Paver patio, dull and stained on the left half and bright and clean on the right half',
      blurb='Clear grime and buildup from pavers and pool surrounds.',
      intro='Patios and pool decks stay damp, shaded and busy, which is exactly where slippery buildup likes to settle. Cleaning makes them look better and feel safer underfoot.',
      problems=['Green and black algae growth','Slippery film on damp surfaces','Dull, stained pavers','Grime around pool edges'],
      note='Pavers, concrete patios, pool decks and lanai floors'),
 dict(slug='house-washing', short='House washing', title='House Washing',
      img='service-house-siding-wash-clean-vs-dirty.webp',
      alt='Lap siding with green algae streaks on the left half and clean white boards on the right half',
      blurb='Wash away the green and gray that coastal humidity leaves on siding.',
      intro='Humid coastal air is great for growing algae and mildew on siding. Washing your home resets its curb appeal and shows you what a fresh coat of paint would not.',
      problems=['Green algae and gray mildew streaks','Dirt and cobwebs under eaves','Dust and pollen film','Spotty, tired-looking siding'],
      note='Vinyl, painted and other exterior siding, trim and soffits'),
 dict(slug='fence-deck-cleaning', short='Fences & decks', title='Fence & Deck Cleaning',
      img='service-wood-fence-deck-clean-vs-dirty.webp',
      alt='Wood fence, weathered gray on the left half and warm natural wood on the right half',
      blurb='Bring weathered wood back toward its natural color.',
      intro='Sun, rain and humidity turn wood gray and green fast. Cleaning removes the surface layer of grime and lets the natural color show again.',
      problems=['Gray, weathered boards','Green mildew and algae','Dirt on railings and steps','Surfaces ready for staining or sealing'],
      note='Wood and composite fences, decks, railings and steps'),
]
SVC_FOR = {s['slug']: s for s in SERVICES}

AREAS = ['Myrtle Beach','Surfside Beach','Garden City','Murrells Inlet','Socastee','Carolina Forest','Conway','North Myrtle Beach','Little River','Pawleys Island']

# FAQ: (question, answer-html, is_placeholder). Only non-placeholder answers go into FAQ schema.
FAQ = [
 ('What can be pressure washed?',
  'Most hard outdoor surfaces: concrete driveways and sidewalks, pavers, patios, pool decks, siding, fences and decks. Some surfaces, like old paint, soft wood or delicate trim, need lower pressure or a gentler method.', False),
 ('Can pressure washing damage my siding or wood?',
  'It can if the pressure or technique is wrong. That is why different surfaces get different approaches. ' + ph('confirm: how Brightz washes siding and wood') , True),
 ('How do I get a quote?',
  f'Call or text {PHONE_DISPLAY}, or use the quote form. Tell us what you want cleaned and roughly how big it is, and photos help.', False),
 ('Do you offer free quotes?', ph('confirm: free quotes / estimates') , True),
 ('How long does a job take?',
  'It depends on the size and condition of the surface. A small walkway and a whole house are very different jobs. ' + ph('confirm: typical job times'), True),
 ('How often should I have my home or driveway washed?',
  'Homes in humid coastal areas tend to grow algae and mildew faster than drier places, so many homeowners wash once a year. ' + ph('confirm: Brightz recommendation'), True),
 ('Do I need to be home?', ph('confirm: whether customers need to be home / provide water access'), True),
 ('Are you licensed and insured?', ph('confirm: license and insurance details'), True),
 ('What areas do you serve?', f'We are based in {CITY} and serve nearby areas. ' + ph('confirm service area') + ' See the <a href="service-area.html">service area page</a>.', True),
 ('How do I pay?', ph('confirm: accepted payment methods'), True),
]

# ---------------------------------------------------------------- SHARED PARTS
NAV = [('Services','services.html'),('Gallery','gallery.html'),('Service area','service-area.html'),('About','about.html'),('FAQ','faq.html'),('Contact','contact.html')]

def head(title, desc, page, schema=None, og_img='media/og-image.jpg'):
    robots = '' if LAUNCH else '<meta name="robots" content="noindex">\n'
    canon = f'<link rel="canonical" href="{SITE_URL}/{page if page!="index.html" else ""}">\n' if LAUNCH else ''
    ogurl = f'{SITE_URL}/' if LAUNCH else ''
    ogimg = f'{ogurl}{og_img}'
    sch = ''
    if schema:
        for s in schema:
            sch += '<script type="application/ld+json">' + json.dumps(s, separators=(',', ':')) + '</script>\n'
    return f'''<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{esc(title)}</title>
<meta name="description" content="{esc(desc)}">
{robots}{canon}<meta name="theme-color" content="#0B1F3A">
<meta property="og:type" content="website">
<meta property="og:site_name" content="{NAME}">
<meta property="og:title" content="{esc(title)}">
<meta property="og:description" content="{esc(desc)}">
<meta property="og:image" content="{ogimg}">
<meta name="twitter:card" content="summary_large_image">
<link rel="icon" href="favicon.ico" sizes="any">
<link rel="icon" type="image/png" sizes="32x32" href="favicon-32.png">
<link rel="apple-touch-icon" href="apple-touch-icon.png">
<link rel="preload" href="fonts/plus-jakarta-sans-latin-600-normal.woff2" as="font" type="font/woff2" crossorigin>
<link rel="preload" href="fonts/plus-jakarta-sans-latin-800-normal.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="css/site.css">
{sch}<script>document.documentElement.classList.add('js')</script>
</head>
<body>
<a class="skip" href="#main">Skip to content</a>
'''

def business_schema():
    d = {'@context':'https://schema.org','@type':'LocalBusiness','name':NAME,'telephone':PHONE_TEL,
         'areaServed':{'@type':'City','name':'Myrtle Beach, SC'},
         'image':(SITE_URL+'/media/og-image.jpg') if LAUNCH else 'media/og-image.jpg'}
    if SITE_URL: d['url'] = SITE_URL + '/'
    if EMAIL: d['email'] = EMAIL
    return d

def header(cur):
    cp = ' aria-current="page"'
    links = ''.join(f'<a href="{h}"{cp if h==cur else ""}>{t}</a>' for t,h in NAV)
    return f'''<header class="hdr">
<div class="wrap">
<a class="logo" href="index.html" aria-label="{NAME} home"><img src="media/brightz-logo.png" alt="{NAME}" width="145" height="58"></a>
<nav id="site-nav" class="nav" aria-label="Main">{links}</nav>
<div class="hdr-right">
<a class="btn btn-primary" href="tel:{PHONE_TEL}" aria-label="Call {PHONE_DISPLAY}">{IC['phone']}<span class="num">{PHONE_DISPLAY}</span></a>
<button class="menu-btn" type="button" aria-expanded="false" aria-controls="site-nav" aria-label="Menu">{IC['menu']}</button>
</div>
</div>
</header>
'''

def footer():
    svc = ''.join(f'<li><a href="{s["slug"]}.html">{s["short"]}</a></li>' for s in SERVICES)
    pages = ''.join(f'<li><a href="{h}">{t}</a></li>' for t,h in NAV)
    mail = f'<li><a href="mailto:{EMAIL}">{EMAIL}</a></li>' if EMAIL else f'<li>{ph("email")}</li>'
    return f'''<footer class="ftr">
<div class="wrap">
<div class="cols">
<div>
<a class="logo" href="index.html" aria-label="{NAME} home"><img src="media/brightz-logo.png" alt="{NAME}" width="160" height="64"></a>
<p>Pressure washing in {CITY}.</p>
</div>
<div><h3>Services</h3><ul>{svc}</ul></div>
<div><h3>Company</h3><ul>{pages}</ul></div>
<div><h3>Contact</h3><ul>
<li><a href="tel:{PHONE_TEL}">{PHONE_DISPLAY}</a></li>
<li><a href="sms:{PHONE_TEL}">Text us</a></li>
{mail}
<li>{ph("street address")}</li>
<li>{ph("hours")}</li>
</ul></div>
</div>
<div class="bottom"><span>&copy; {NAME}. Design sample.</span><span>{ph("license / insurance info")}</span></div>
</div>
</footer>
<div class="sticky" role="region" aria-label="Quick contact">
<a class="btn btn-primary" href="tel:{PHONE_TEL}">{IC['phone']}Call Now</a>
<a class="btn btn-white" href="contact.html#quote">Free quote</a>
</div>
<script src="js/site.js" defer></script>
</body>
</html>
'''

def cta(h='Ready to make it bright again?', p='Call or send a few details. We will get back to you with a free quote.'):
    return f'''<section class="cta" aria-labelledby="cta-h">
<div class="wrap reveal">
<h2 id="cta-h">{h}</h2>
<p>{p} {ph("confirm free quote")}</p>
<div class="btnrow">
<a class="btn btn-white" href="tel:{PHONE_TEL}">{IC['phone']}Call {PHONE_DISPLAY}</a>
<a class="btn btn-ghost on-dark" href="contact.html#quote">Get a free quote</a>
</div>
</div>
</section>
'''

def quote_form():
    opts = ''.join(f'<option>{s["title"]}</option>' for s in SERVICES) + '<option>More than one</option><option>Something else</option>'
    ep = f' data-endpoint="{esc(FORM_ENDPOINT)}"' if FORM_ENDPOINT else ''
    return f'''<form id="quote-form" class="formcard"{ep} data-sms="{PHONE_TEL}">
<div class="fgrid">
<div class="fld"><label for="q-name">Name</label><input id="q-name" name="name" type="text" autocomplete="name" required></div>
<div class="fld"><label for="q-phone">Phone</label><input id="q-phone" name="phone" type="tel" autocomplete="tel" required></div>
<div class="fld"><label for="q-addr">Address or city</label><input id="q-addr" name="address" type="text" autocomplete="address-level2"></div>
<div class="fld"><label for="q-svc">Service needed</label><select id="q-svc" name="service"><option value="">Choose one</option>{opts}</select></div>
<div class="fld full"><label for="q-msg">Anything we should know?</label><textarea id="q-msg" name="message" rows="4"></textarea></div>
<div class="hp" aria-hidden="true"><label>Leave blank <input type="text" name="website" tabindex="-1" autocomplete="off"></label></div>
</div>
<div class="btnrow" style="margin-top:22px;align-items:center">
<button class="btn btn-primary" type="submit">Get my free quote</button>
<span class="fine">Or call <a href="tel:{PHONE_TEL}">{PHONE_DISPLAY}</a></span>
</div>
<p id="quote-status" class="status" role="status" tabindex="-1" hidden></p>
</form>
'''
def trust_strip():
    items = ['Free quotes','Licensed & insured','Locally owned']
    li = ''.join(f'<li>{IC["check"]}<span>{i} {ph("confirm")}</span></li>' for i in items)
    return f'<div class="trust"><div class="wrap"><ul>{li}</ul></div></div>\n'

def service_cards(cls='g4'):
    out = f'<div class="grid {cls}">'
    for s in SERVICES:
        out += f'''<a class="card svc reveal" href="{s['slug']}.html">
<img src="media/{s['img']}" alt="{esc(s['alt'])}" loading="lazy" width="960" height="720">
<div class="body"><h3>{s['short']}</h3><p>{s['blurb']}</p><span class="more">Learn more {IC['arrow']}</span></div>
</a>'''
    return out + '</div>'

def slider(label='Driveway', cap='Sample image'):
    return f'''<div class="card reveal">
<div class="ba">
<img src="media/before-after-driveway-before.webp" alt="Sample image: concrete driveway with dark mildew stains before washing" loading="lazy" width="1200" height="800">
<img class="after" src="media/before-after-driveway-after.webp" alt="Sample image: the same driveway clean and bright after washing" loading="lazy" width="1200" height="800">
<div class="line" aria-hidden="true"></div>
<span class="lab" style="left:12px" aria-hidden="true">Before</span><span class="lab" style="right:12px" aria-hidden="true">After</span>
<input class="range" type="range" min="0" max="100" value="50" aria-label="{label} before and after comparison">
</div>
<p class="cap"><b>{label}</b> &middot; {cap}</p>
</div>'''

PAGES = {}   # filename -> html
URLS = []

def page(fname, title, desc, body, schema=None, cur=None):
    PAGES[fname] = head(title, desc, fname, schema or [business_schema()]) + header(cur or fname) + '<main id="main">\n' + body + '</main>\n' + footer()
    URLS.append(fname)

def phero(h1, p, crumbs=None):
    c = ''
    if crumbs:
        c = '<nav class="crumbs" aria-label="Breadcrumb">' + ' / '.join(f'<a href="{h}">{t}</a>' for t,h in crumbs[:-1]) + (' / ' if len(crumbs)>1 else '') + f'<span aria-current="page">{crumbs[-1][0]}</span></nav>'
    return f'<section class="phero"><div class="wrap">{c}<h1>{h1}</h1><p>{p}</p></div></section>\n'

# ---------------------------------------------------------------- HOME
steps = [('1','Request a quote','Call, text or send the form with what you need cleaned.'),
         ('2','We clean','We come out and pressure wash the surfaces you picked.'),
         ('3','Enjoy the results','Step outside to a brighter, cleaner home.')]
why = [('spark','Results you can see','Dirt, mildew and algae come off, and the original color shows again.'),
       ('clock','Easy scheduling','Tell us what you need and when. We will work out a time that fits.'),
       ('home','Respect for your property','Different surfaces get different care, from concrete to siding to wood.'),
       ('msg','Clear communication','A straight answer on what the job involves before it starts.')]

home = f'''<section class="hero" aria-labelledby="hero-h" style="background-image:url('media/hero-driveway-pressure-wash-poster.webp')">
<video autoplay muted loop playsinline preload="metadata" aria-hidden="true" poster="media/hero-driveway-pressure-wash-poster.webp"><source src="media/hero-driveway-pressure-wash-loop.mp4" type="video/mp4"></video>
<div class="wrap">
<span class="pill">Myrtle Beach, SC</span>
<h1 id="hero-h">Make it bright again.</h1>
<p class="sub">Pressure washing in Myrtle Beach.</p>
<div class="btnrow">
<a class="btn btn-sky" href="tel:{PHONE_TEL}">{IC['phone']}Call {PHONE_DISPLAY}</a>
<a class="btn btn-white" href="contact.html#quote">Get a free quote</a>
</div>
</div>
</section>
{trust_strip()}
<section class="sec" aria-labelledby="svc-h"><div class="wrap">
<div class="head reveal"><div><p class="eyebrow">Services</p><h2 id="svc-h">What we clean</h2></div>{ph("confirm services with owner")}</div>
{service_cards()}
<p style="margin-top:28px" class="reveal"><a class="btn btn-ghost" href="services.html">See all services</a></p>
</div></section>

<section class="sec alt" aria-labelledby="ba-h"><div class="wrap">
<div class="head reveal"><div><p class="eyebrow">Before &amp; after</p><h2 id="ba-h">Drag to see the difference</h2></div><span class="tag">Sample images</span></div>
<div style="max-width:860px;margin:0 auto">{slider()}</div>
<p style="text-align:center;margin-top:28px" class="reveal"><a class="btn btn-ghost" href="gallery.html">More results</a></p>
</div></section>

<section class="sec" aria-labelledby="why-h"><div class="wrap">
<div class="head reveal"><div><p class="eyebrow">Why Brightz</p><h2 id="why-h">A cleaner home, without the hassle</h2></div>{ph("edit to match the owner")}</div>
<div class="grid g4">{''.join(f'<div class="feat card pad reveal"><div class="ic">{IC[i]}</div><h3>{t}</h3><p>{d}</p></div>' for i,t,d in why)}</div>
</div></section>

<section class="sec alt" aria-labelledby="how-h"><div class="wrap">
<div class="head reveal"><div><p class="eyebrow">How it works</p><h2 id="how-h">Three simple steps</h2></div></div>
<div class="grid g3">{''.join(f'<div class="step card pad reveal"><div class="n" aria-hidden="true">{n}</div><h3>{t}</h3><p>{d}</p></div>' for n,t,d in steps)}</div>
</div></section>

<section class="sec" aria-labelledby="rev-h"><div class="wrap">
<div class="head reveal"><div><p class="eyebrow">Reviews</p><h2 id="rev-h">What neighbors say</h2></div>{ph("add 3 real customer reviews")}</div>
<div class="grid g3">{''.join(f'<figure class="card pad quote-card reveal" style="margin:0"><span style="color:var(--ice)">{IC["quote"]}</span><p class="q">{ph("customer review goes here")}</p><figcaption class="who">{ph("customer name, neighborhood")}</figcaption></figure>' for _ in range(3))}</div>
<p class="fine" style="margin-top:18px">Placeholders only. Use real reviews, with permission, once the owner has them.</p>
</div></section>

<section class="sec dark" id="area" aria-labelledby="area-h"><div class="wrap">
<div class="head reveal" style="margin-bottom:28px"><div><p class="eyebrow">Service area</p><h2 id="area-h">Serving Myrtle Beach and nearby areas {ph("confirm")}</h2></div>
<a class="btn btn-sky" href="service-area.html">See where we work</a></div>
<div class="chips reveal">{''.join(f'<span class="chip" style="color:var(--navy)">{IC["pin"]}{a}</span>' for a in AREAS[:6])}</div>
</div></section>

<section class="sec alt" aria-labelledby="faq-h"><div class="wrap narrow">
<div class="head reveal"><div><p class="eyebrow">Questions</p><h2 id="faq-h">Good to know</h2></div></div>
{''.join(f'<details class="faq reveal"><summary>{q}</summary><div class="a">{a}</div></details>' for q,a,_ in FAQ[:4])}
<p style="margin-top:18px"><a href="faq.html">Read all FAQs {IC['arrow']}</a></p>
</div></section>

<section class="sec" id="quote" aria-labelledby="quote-h"><div class="wrap">
<div class="split" style="align-items:start">
<div class="reveal"><p class="eyebrow">Free quote</p><h2 id="quote-h">Tell us what needs a wash</h2>
<p class="lead">Send a few details and we will get back to you. Prefer to talk? Call or text anytime.</p>
<div class="btnrow" style="margin-top:22px"><a class="btn btn-primary" href="tel:{PHONE_TEL}">{IC['phone']}{PHONE_DISPLAY}</a><a class="btn btn-ghost" href="sms:{PHONE_TEL}">{IC['sms']}Text us</a></div></div>
<div class="reveal">{quote_form()}</div>
</div></div></section>
'''
page('index.html', 'Brightz | Pressure Washing in Myrtle Beach, SC',
     f'Brightz offers pressure washing in Myrtle Beach, SC: driveways, patios, house washing, fences and decks. Call {PHONE_DISPLAY} for a free quote.',
     home)

# ---------------------------------------------------------------- SERVICES OVERVIEW
page('services.html', 'Pressure Washing Services in Myrtle Beach, SC | Brightz',
     'Driveway, patio, pool deck, house, fence and deck pressure washing in Myrtle Beach, SC. See what Brightz cleans and get a free quote.',
f'''{phero('Pressure washing services in Myrtle Beach', 'From driveways to siding to wood, here is what we clean.', [('Home','index.html'),('Services','services.html')])}
<section class="sec"><div class="wrap">
<div class="head reveal"><div><h2>What we clean</h2></div>{ph("confirm services with owner")}</div>
{service_cards()}
<div class="card pad reveal" style="margin-top:28px"><h3>Something not listed?</h3><p style="color:var(--muted);margin-top:8px">Ask us. {ph("confirm other services, e.g. gutters, commercial, roofs")} Call <a href="tel:{PHONE_TEL}">{PHONE_DISPLAY}</a> or send the quote form.</p></div>
</div></section>
<section class="sec alt"><div class="wrap">
<div class="head reveal"><div><p class="eyebrow">How it works</p><h2>Three simple steps</h2></div></div>
<div class="grid g3">{''.join(f'<div class="step card pad reveal"><div class="n" aria-hidden="true">{n}</div><h3>{t}</h3><p>{d}</p></div>' for n,t,d in steps)}</div>
</div></section>
{cta()}''', cur='services.html')

# ---------------------------------------------------------------- SERVICE PAGES
for s in SERVICES:
    others = [o for o in SERVICES if o is not s]
    schema = [business_schema(), {'@context':'https://schema.org','@type':'Service','name':s['title'],'serviceType':s['title'],
              'provider':{'@type':'LocalBusiness','name':NAME,'telephone':PHONE_TEL},'areaServed':{'@type':'City','name':'Myrtle Beach, SC'}}]
    page(f"{s['slug']}.html", f"{s['title']} in Myrtle Beach, SC | Brightz",
         f"{s['title']} in Myrtle Beach, SC. {s['blurb']} Call {PHONE_DISPLAY} for a free quote.",
f'''{phero(f"{s['title']} in Myrtle Beach", s['blurb'], [('Home','index.html'),('Services','services.html'),(s['title'],s['slug']+'.html')])}
<section class="sec"><div class="wrap"><div class="split">
<div class="reveal"><h2>Why it is worth doing</h2><p class="lead">{s['intro']}</p>
<h3 style="margin-top:28px">What we take care of</h3>
<ul class="checks">{''.join(f'<li>{IC["check"]}<span>{p}</span></li>' for p in s['problems'])}</ul>
<p style="margin-top:20px;color:var(--muted)"><b style="color:var(--navy)">Common surfaces:</b> {s['note']} {ph("confirm")}</p>
<div class="btnrow" style="margin-top:26px"><a class="btn btn-primary" href="tel:{PHONE_TEL}">{IC['phone']}Call {PHONE_DISPLAY}</a><a class="btn btn-ghost" href="contact.html#quote">Get a free quote</a></div></div>
<div class="reveal"><div class="card"><img class="cmp" src="media/{s['img']}" alt="{esc(s['alt'])}" width="960" height="720"><p class="cap">Left: before. Right: after. <span class="tag">Sample image</span></p></div></div>
</div></div></section>
<section class="sec alt"><div class="wrap">
<div class="head reveal"><div><p class="eyebrow">What to expect</p><h2>Simple from start to finish</h2></div></div>
<div class="grid g3">{''.join(f'<div class="step card pad reveal"><div class="n" aria-hidden="true">{n}</div><h3>{t}</h3><p>{d}</p></div>' for n,t,d in steps)}</div>
<p class="fine" style="margin-top:18px">{ph("add the owner's real process, equipment and any surface-specific methods")}</p>
</div></section>
<section class="sec"><div class="wrap">
<div class="head reveal"><div><p class="eyebrow">More services</p><h2>Also from Brightz</h2></div></div>
<div class="grid g3">{''.join(f'<a class="card svc reveal" href="{o["slug"]}.html"><img src="media/{o["img"]}" alt="{esc(o["alt"])}" loading="lazy" width="960" height="720"><div class="body"><h3>{o["short"]}</h3><p>{o["blurb"]}</p><span class="more">Learn more {IC["arrow"]}</span></div></a>' for o in others)}</div>
</div></section>
{cta(f"Need {s['short'].lower()} cleaned?")}''', schema=schema, cur='services.html')

# ---------------------------------------------------------------- GALLERY
page('gallery.html', 'Before & After Pressure Washing Photos | Brightz Myrtle Beach',
     'See the difference a pressure wash makes. Before and after results from Brightz in Myrtle Beach, SC.',
f'''{phero('Before & after', 'Drag the slider to see what a good wash can do.', [('Home','index.html'),('Gallery','gallery.html')])}
<section class="sec"><div class="wrap">
<div class="head reveal"><div><h2>Results</h2></div><span class="tag">Sample images</span></div>
<div style="max-width:860px;margin:0 auto 48px">{slider()}</div>
<div class="grid g2">{''.join(f'<div class="card reveal"><img class="cmp" src="media/{s["img"]}" alt="{esc(s["alt"])}" loading="lazy" width="960" height="720"><p class="cap"><b>{s["short"]}</b> &middot; left before, right after &middot; sample image</p></div>' for s in SERVICES)}</div>
<div class="card pad reveal" style="margin-top:32px;background:var(--amber-bg);border-color:#F6DE92"><p style="color:var(--amber)"><b>For launch:</b> replace these samples with real Brightz jobs. Photos shot on a phone, before and after from the same spot, work best. {ph("owner photos")}</p></div>
</div></section>
{cta()}''')

# ---------------------------------------------------------------- SERVICE AREA
page('service-area.html', 'Pressure Washing Service Area | Myrtle Beach & Nearby | Brightz',
     'Brightz serves Myrtle Beach, SC and nearby areas. Check if we cover your neighborhood and call for a free quote.',
f'''{phero('Serving Myrtle Beach and nearby areas', 'Not sure we cover your neighborhood? Just ask.', [('Home','index.html'),('Service area','service-area.html')])}
<section class="sec"><div class="wrap narrow">
<div class="head reveal"><div><p class="eyebrow">Where we work</p><h2>Areas we serve</h2></div>{ph("confirm this list with owner")}</div>
<div class="chips reveal">{''.join(f'<span class="chip">{IC["pin"]}{a}</span>' for a in AREAS)}</div>
<p class="lead reveal" style="margin-top:28px">Based in {CITY}. If your area is not listed, call or text {PHONE_DISPLAY} and we will let you know.</p>
<div class="btnrow reveal" style="margin-top:24px"><a class="btn btn-primary" href="tel:{PHONE_TEL}">{IC['phone']}Call {PHONE_DISPLAY}</a><a class="btn btn-ghost" href="contact.html#quote">Get a free quote</a></div>
</div></section>
<section class="sec alt"><div class="wrap">
<div class="head reveal"><div><p class="eyebrow">Services</p><h2>What we clean near you</h2></div></div>
{service_cards()}
</div></section>
{cta()}''')

# ---------------------------------------------------------------- FAQ
faq_schema = [business_schema(), {'@context':'https://schema.org','@type':'FAQPage','mainEntity':[
    {'@type':'Question','name':q,'acceptedAnswer':{'@type':'Answer','text':re.sub(r'<[^>]+>','',a)}} for q,a,p in FAQ if not p]}]
page('faq.html', 'Pressure Washing FAQ | Brightz Myrtle Beach',
     'Answers to common pressure washing questions: what can be washed, how to get a quote, how often to wash, and more.',
f'''{phero('Frequently asked questions', 'Quick answers before you call.', [('Home','index.html'),('FAQ','faq.html')])}
<section class="sec"><div class="wrap narrow">
{''.join(f'<details class="faq"><summary>{q}</summary><div class="a">{a}</div></details>' for q,a,_ in FAQ)}
<p class="fine" style="margin-top:16px">Answers marked in yellow need to be confirmed with the owner before launch.</p>
</div></section>
{cta('Still have a question?', 'Call or text and we will answer it.')}''', schema=faq_schema)

# ---------------------------------------------------------------- ABOUT
page('about.html', 'About Brightz | Pressure Washing in Myrtle Beach, SC',
     'Meet Brightz, a pressure washing business serving Myrtle Beach, SC. Learn who we are and how we work.',
f'''{phero('About Brightz', f'A pressure washing business serving {CITY}.', [('Home','index.html'),('About','about.html')])}
<section class="sec"><div class="wrap"><div class="split">
<div class="reveal"><p class="eyebrow">Our story</p><h2>Meet the person behind the wash</h2>
<p class="lead">{ph("owner name and a short story: who they are, why they started Brightz, what they love about the work")}</p>
<p class="lead">{ph("years in business, hometown, anything that builds trust")}</p>
<div class="btnrow" style="margin-top:26px"><a class="btn btn-primary" href="tel:{PHONE_TEL}">{IC['phone']}Call {PHONE_DISPLAY}</a><a class="btn btn-ghost" href="contact.html#quote">Get a free quote</a></div></div>
<div class="reveal card pad" style="text-align:center;padding:40px"><img src="media/brightz-logo-full.png" alt="{NAME} logo" width="1087" height="437" loading="lazy" style="max-width:420px;margin:0 auto"><p class="fine" style="margin-top:16px">{ph("replace with a photo of the owner or the crew")}</p></div>
</div></div></section>
<section class="sec alt"><div class="wrap">
<div class="head reveal"><div><p class="eyebrow">What we care about</p><h2>How we work</h2></div>{ph("edit to match the owner")}</div>
<div class="grid g3">{''.join(f'<div class="feat card pad reveal"><div class="ic">{IC[i]}</div><h3>{t}</h3><p>{d}</p></div>' for i,t,d in why[:3])}</div>
</div></section>
{cta()}''')

# ---------------------------------------------------------------- CONTACT
mail_line = f'<a href="mailto:{EMAIL}">{EMAIL}</a>' if EMAIL else ph('email')
page('contact.html', 'Contact & Free Quote | Brightz Pressure Washing Myrtle Beach',
     f'Get a free pressure washing quote in Myrtle Beach, SC. Call or text {PHONE_DISPLAY} or send the quote form.',
f'''{phero('Get your free quote', 'Call, text or send the form. We will get back to you.', [('Home','index.html'),('Contact','contact.html')])}
<section class="sec" id="quote"><div class="wrap"><div class="split" style="align-items:start">
<div class="reveal"><h2>Let's talk</h2>
<div class="btnrow" style="margin-top:22px"><a class="btn btn-primary" href="tel:{PHONE_TEL}">{IC['phone']}Call {PHONE_DISPLAY}</a><a class="btn btn-ghost" href="sms:{PHONE_TEL}">{IC['sms']}Text us</a></div>
<ul class="checks" style="margin-top:28px">
<li>{IC['phone']}<span><b style="color:var(--navy)">Phone / text:</b> <a href="tel:{PHONE_TEL}">{PHONE_DISPLAY}</a></span></li>
<li>{IC['msg']}<span><b style="color:var(--navy)">Email:</b> {mail_line}</span></li>
<li>{IC['clock']}<span><b style="color:var(--navy)">Hours:</b> {ph("hours")}</span></li>
<li>{IC['pin']}<span><b style="color:var(--navy)">Area:</b> {CITY} and nearby {ph("confirm")}</span></li>
</ul>
<p class="fine" style="margin-top:20px">Tip: photos of the area you want cleaned help us quote faster. Text them to {PHONE_DISPLAY}.</p></div>
<div class="reveal">{quote_form()}</div>
</div></div></section>''')

# ---------------------------------------------------------------- 404
PAGES['404.html'] = head('Page not found | Brightz', 'Page not found.', '404.html', [business_schema()]).replace('<meta name="robots" content="noindex">\n','') .replace('<link rel="stylesheet" href="css/site.css">','<base href="/">\n<link rel="stylesheet" href="css/site.css">') + header('') + f'''<main id="main"><section class="sec"><div class="wrap narrow" style="text-align:center">
<p class="eyebrow">404</p><h1 style="font-size:clamp(36px,6vw,60px);font-weight:800">That page got washed away.</h1>
<p class="lead" style="margin:16px auto 28px">Try the home page, or call us and we will help.</p>
<div class="btnrow" style="justify-content:center"><a class="btn btn-primary" href="/">Back to home</a><a class="btn btn-ghost" href="tel:{PHONE_TEL}">Call {PHONE_DISPLAY}</a></div>
</div></section></main>''' + footer()
# 404 must not be indexed even at launch
PAGES['404.html'] = PAGES['404.html'].replace('<meta name="theme-color"', '<meta name="robots" content="noindex">\n<meta name="theme-color"', 1)

# ---------------------------------------------------------------- WRITE
for f in os.listdir(ROOT):
    pass
for fname, content in PAGES.items():
    content = content.replace('<span class="sr-only-sm"></span>', '')
    with open(os.path.join(ROOT, fname), 'w', encoding='utf-8') as fh:
        fh.write(content)

with open(os.path.join(ROOT, 'robots.txt'), 'w') as fh:
    fh.write(f'User-agent: *\nAllow: /\n\nSitemap: {SITE_URL}/sitemap.xml\n' if LAUNCH else 'User-agent: *\nDisallow: /\n')
sm = os.path.join(ROOT, 'sitemap.xml')
if LAUNCH:
    with open(sm, 'w') as fh:
        fh.write('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' +
                 ''.join(f'<url><loc>{SITE_URL}/{"" if u=="index.html" else u}</loc></url>\n' for u in URLS) + '</urlset>\n')
elif os.path.exists(sm):
    os.remove(sm)

with open(os.path.join(ROOT, '_headers'), 'w') as fh:
    fh.write('''/*
  X-Content-Type-Options: nosniff
  Referrer-Policy: strict-origin-when-cross-origin
  X-Frame-Options: SAMEORIGIN
  Permissions-Policy: camera=(), microphone=(), geolocation=()
/media/*
  Cache-Control: public, max-age=31536000, immutable
/fonts/*
  Cache-Control: public, max-age=31536000, immutable
/css/*
  Cache-Control: public, max-age=3600
/js/*
  Cache-Control: public, max-age=3600
''')
print(('LAUNCH' if LAUNCH else 'STAGING'), 'build:', len(PAGES), 'pages')
