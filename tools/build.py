#!/usr/bin/env python3
"""Builds the whole static site into the repo root.

  python3 tools/build.py                                      # staging build: noindex, robots blocks crawlers
  python3 tools/build.py --launch --url https://yourdomain.com   # launch build: indexable, sitemap, canonical

Layout it produces:
  /                    home page (choose a business)          tools/home.py
  /pressure-washing/   Brightz Pressure Washing               tools/pressure.py
  /detailing/          Detail Buddy Auto Care                 tools/detailing.py

Shared header/footer/form markup and the phone number live in tools/common.py.
No dependencies.
"""
import argparse, os, sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

ap = argparse.ArgumentParser()
ap.add_argument('--launch', action='store_true')
ap.add_argument('--url', default='')
args = ap.parse_args()
if args.launch and not args.url:
    sys.exit('--launch needs --url https://your-domain')

import common
common.BUILD['launch'] = args.launch
common.BUILD['url'] = args.url.rstrip('/')
LAUNCH, SITE_URL = args.launch, args.url.rstrip('/')

import home, pressure, detailing

OUT = {}   # site-relative path -> html
URLS = []  # indexable URLs for the sitemap
for folder, mod in (('', home), ('pressure-washing', pressure), ('detailing', detailing)):
    for fname, content in mod.build().items():
        path = f'{folder}/{fname}' if folder else fname
        OUT[path] = content
        if fname != '404.html':
            URLS.append(path)

# clear previously generated pages so renamed or removed pages do not linger
for d in ('', 'pressure-washing', 'detailing'):
    full = os.path.join(ROOT, d)
    if os.path.isdir(full):
        for f in os.listdir(full):
            if f.endswith('.html') and os.path.isfile(os.path.join(full, f)):
                os.remove(os.path.join(full, f))

for path, content in OUT.items():
    full = os.path.join(ROOT, path)
    os.makedirs(os.path.dirname(full), exist_ok=True)
    with open(full, 'w', encoding='utf-8') as fh:
        fh.write(content)


def url_of(p):
    if p == 'index.html':
        return ''
    return p[:-len('index.html')] if p.endswith('/index.html') else p


with open(os.path.join(ROOT, 'robots.txt'), 'w') as fh:
    fh.write(f'User-agent: *\nAllow: /\n\nSitemap: {SITE_URL}/sitemap.xml\n' if LAUNCH else 'User-agent: *\nDisallow: /\n')
sm = os.path.join(ROOT, 'sitemap.xml')
if LAUNCH:
    with open(sm, 'w') as fh:
        fh.write('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' +
                 ''.join(f'<url><loc>{SITE_URL}/{url_of(u)}</loc></url>\n' for u in URLS) + '</urlset>\n')
elif os.path.exists(sm):
    os.remove(sm)

# The pressure washing pages used to live at the root. Keep any shared links working.
moved = [p.split('/', 1)[1] for p in OUT if p.startswith('pressure-washing/') and not p.endswith('index.html')]
with open(os.path.join(ROOT, '_redirects'), 'w') as fh:
    fh.write('# Old root-level pressure washing pages now live under /pressure-washing/\n')
    fh.write(''.join(f'/{m} /pressure-washing/{m} 301\n' for m in moved))

with open(os.path.join(ROOT, '_headers'), 'w') as fh:
    fh.write('''/*
  X-Content-Type-Options: nosniff
  Referrer-Policy: strict-origin-when-cross-origin
  X-Frame-Options: SAMEORIGIN
  Permissions-Policy: camera=(), microphone=(), geolocation=()
/media/*
  Cache-Control: public, max-age=86400
/fonts/*
  Cache-Control: public, max-age=31536000, immutable
/css/*
  Cache-Control: public, max-age=3600
/js/*
  Cache-Control: public, max-age=3600
''')
print(('LAUNCH' if LAUNCH else 'STAGING'), 'build:', len(OUT), 'pages')
