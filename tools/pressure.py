"""Brightz Pressure Washing section  ->  /pressure-washing/"""
import re
from common import *

S = SITES['pw']
UP = S['up']
NAME = S['name']

SERVICES = [
 dict(slug='driveway-cleaning', short='Driveways & sidewalks', title='Driveway & Sidewalk Cleaning',
      img='service-driveway-sidewalk-clean-vs-dirty.webp',
      alt='Concrete driveway, grimy on the left half and pressure-washed clean on the right half',
      blurb='Lift dirt, mildew and stains from concrete so it looks fresh again.',
      intro='Concrete takes a beating from weather, tires and foot traffic. A good wash brings back the clean, light color it started with.',
      problems=['Dark mildew and algae streaks', 'Oil and tire marks', 'Rust and fertilizer stains', 'Dirt packed into the surface over time'],
      note='Driveways, sidewalks, walkways and garage aprons'),
 dict(slug='patio-pool-deck-cleaning', short='Patios & pool decks', title='Patio & Pool Deck Cleaning',
      img='service-patio-pool-deck-clean-vs-dirty.webp',
      alt='Paver patio, dull and stained on the left half and bright and clean on the right half',
      blurb='Clear grime and buildup from pavers and pool surrounds.',
      intro='Patios and pool decks stay damp, shaded and busy, which is exactly where slippery buildup likes to settle. Cleaning makes them look better and feel safer underfoot.',
      problems=['Green and black algae growth', 'Slippery film on damp surfaces', 'Dull, stained pavers', 'Grime around pool edges'],
      note='Pavers, concrete patios, pool decks and lanai floors'),
 dict(slug='house-washing', short='House washing', title='House Washing',
      img='service-house-siding-wash-clean-vs-dirty.webp',
      alt='Lap siding with green algae streaks on the left half and clean white boards on the right half',
      blurb='Wash away the green and gray that coastal humidity leaves on siding.',
      intro='Humid coastal air is great for growing algae and mildew on siding. Washing your home resets its curb appeal and shows you what a fresh coat of paint would not.',
      problems=['Green algae and gray mildew streaks', 'Dirt and cobwebs under eaves', 'Dust and pollen film', 'Spotty, tired-looking siding'],
      note='Vinyl, painted and other exterior siding, trim and soffits'),
 dict(slug='fence-deck-cleaning', short='Fences & decks', title='Fence & Deck Cleaning',
      img='service-wood-fence-deck-clean-vs-dirty.webp',
      alt='Wood fence, weathered gray on the left half and warm natural wood on the right half',
      blurb='Bring weathered wood back toward its natural color.',
      intro='Sun, rain and humidity turn wood gray and green fast. Cleaning removes the surface layer of grime and lets the natural color show again.',
      problems=['Gray, weathered boards', 'Green mildew and algae', 'Dirt on railings and steps', 'Surfaces ready for staining or sealing'],
      note='Wood and composite fences, decks, railings and steps'),
]

HOUSE_PRICES = [('Single or double wide, with porch', '$75'), ('Modular home', '$125'), ('Mid-size house', '$145'), ('Two-story house', '$225')]
HOUSE_BUNDLES = 'Bundles ("the works") add gutter cleaning, roof wash, awning cleaning and raking leaves, and run $145 to $500 depending on the size of the home.'


def house_price(s):
    if s['slug'] == 'driveway-cleaning':
        return ('<div class="card pad pricebox reveal"><h3>How pricing works</h3>'
                '<p class="fine">Driveway and walkway prices depend on the size of the area and how soiled it is. '
                'Heavily soiled concrete, oil or stubborn buildup may need a hot water wash or a degreaser treatment, which raises the price. '
                'Call or text a photo for a quote, and we confirm the final price before we start.</p></div>')
    if s['slug'] != 'house-washing':
        return ''
    return price_table(HOUSE_PRICES, 'Starting prices by home type, and open to discussion depending on the home. The price goes up with the level of dirt and grime. ' + HOUSE_BUNDLES + ' Final pricing is confirmed before we start. Other services are quoted individually, so call or text.', 'House wash pricing')


FAQ = [
 ('What can be pressure washed?',
  'Most hard outdoor surfaces: concrete driveways and sidewalks, pavers, patios, pool decks, siding, fences and decks. Some surfaces, like old paint, soft wood or delicate trim, need lower pressure or a gentler method.'),
 ('Can pressure washing damage my siding or wood?',
  'It can if the pressure or technique is wrong. That is why different surfaces get different approaches, from concrete to siding to wood.'),
 ('How do I pay?', 'You pay after the job. Nothing is charged when you book online, and the price is confirmed before we start.'),
 ('How do I get a quote?',
  f'Call or text {PHONE_DISPLAY}, or use the quote form. Tell us what you want cleaned and roughly how big it is, and photos help.'),
 ('Do you offer free quotes?',
  f'Yes. Call or text {PHONE_DISPLAY} or send the quote form and we will get back to you with a free quote.'),
 ('How long does a job take?',
  'It depends on the size and condition of the surface. A small walkway and a whole house are very different jobs, so we give you an idea when we quote. House washes start at $75 for a single or double wide and go up with the size of the home.'),
 ('How often should I have my home or driveway washed?',
  'Homes in humid coastal areas tend to grow algae and mildew faster than drier places, so many homeowners wash once a year.'),
 ('What areas do you serve?', f'We are based in {CITY} and serve nearby areas. See the <a href="service-area.html">service area page</a>.'),
]

NAV = [('Services', 'services.html'), ('Gallery', 'gallery.html'), ('Service area', 'service-area.html'),
       ('About', 'about.html'), ('FAQ', 'faq.html'), ('Contact', 'contact.html')]
SVC_LINKS = [(s['short'], s['slug'] + '.html') for s in SERVICES]
BLURB = f'Pressure washing in {CITY}.'

steps = [('1', 'Request a quote', 'Call, text or send the form with what you need cleaned.'),
         ('2', 'We clean', 'We come out and pressure wash the surfaces you picked.'),
         ('3', 'Enjoy the results', 'Step outside to a brighter, cleaner home.')]
why = [('spark', 'Results you can see', 'Dirt, mildew and algae come off, and the original color shows again.'),
       ('clock', 'Easy scheduling', 'Tell us what you need and when. We will work out a time that fits.'),
       ('home', 'Respect for your property', 'Different surfaces get different care, from concrete to siding to wood.'),
       ('msg', 'Clear communication', 'A straight answer on what the job involves before it starts.')]


def form():
    opts = ''.join(f'<option>{s["title"]}</option>' for s in SERVICES) + '<option>More than one</option><option>Something else</option>'
    return quote_form('Brightz', opts, service_label='Service needed')


def trust_strip():
    items = ['Free quotes', 'Serving Myrtle Beach', 'Call or text to book']
    return '<div class="trust"><div class="wrap"><ul>' + ''.join(f'<li>{IC["check"]}<span>{i}</span></li>' for i in items) + '</ul></div></div>\n'


def service_cards(cls='g4'):
    out = f'<div class="grid {cls}">'
    for s in SERVICES:
        out += f'''<a class="card svc reveal" href="{s['slug']}.html">
<img src="{UP}media/{s['img']}" alt="{esc(s['alt'])}" loading="lazy" width="960" height="720">
<div class="body"><h3>{s['short']}</h3><p>{s['blurb']}</p><span class="more">Learn more {IC['arrow']}</span></div>
</a>'''
    return out + '</div>'


def slider(label='Driveway', cap='Sample image'):
    return f'''<div class="card reveal">
<div class="ba">
<img src="{UP}media/before-after-driveway-before.webp" alt="Sample image: concrete driveway with dark mildew stains before washing" loading="lazy" width="1200" height="800">
<img class="after" src="{UP}media/before-after-driveway-after.webp" alt="Sample image: the same driveway clean and bright after washing" loading="lazy" width="1200" height="800">
<div class="line" aria-hidden="true"></div>
<span class="lab" style="left:12px" aria-hidden="true">Before</span><span class="lab" style="right:12px" aria-hidden="true">After</span>
<input class="range" type="range" min="0" max="100" value="50" aria-label="{label} before and after comparison">
</div>
<p class="cap"><b>{label}</b> &middot; {cap}</p>
</div>'''


def build():
    P = {}

    def page(fname, title, desc, body, schema=None, cur=None):
        P[fname] = assemble(S, title, desc, fname, NAV, SVC_LINKS, BLURB, body, schema, cur)

    # ---- home
    home = f'''<section class="hero" aria-labelledby="hero-h" style="background-image:url('{UP}media/hero-driveway-pressure-wash-poster.webp')">
<video autoplay muted loop playsinline preload="auto" aria-hidden="true" poster="{UP}media/hero-driveway-pressure-wash-poster.webp"><source src="{UP}media/hero-driveway-pressure-wash-loop.mp4" type="video/mp4"></video>
<div class="hero-fb" aria-hidden="true"><img class="fb-clean" src="{UP}media/hero-pw-clean.webp" alt="" decoding="async"><img class="fb-dirty" src="{UP}media/hero-pw-dirty.webp" alt="" decoding="async"><span class="wash-line"></span></div>
<div class="wrap">
<span class="pill">{CITY}</span>
<h1 id="hero-h">Make it bright again.</h1>
<p class="sub">Pressure washing in Myrtle Beach.</p>
{SLOGAN_HTML}
<div class="btnrow">
<a class="btn btn-sun" href="tel:{PHONE_TEL}">{IC['phone']}Call {PHONE_DISPLAY}</a>
<a class="btn btn-white" href="contact.html#quote">Get a free quote</a>
</div>
</div>
</section>
{trust_strip()}
<section class="sec" aria-labelledby="svc-h"><div class="wrap">
<div class="head reveal"><div><p class="eyebrow">Services</p><h2 id="svc-h">What we clean</h2></div></div>
{service_cards()}
<p style="margin-top:28px" class="reveal"><a class="btn btn-ghost" href="services.html">See all services</a></p>
</div></section>

<section class="sec alt" aria-labelledby="ba-h"><div class="wrap">
<div class="head reveal"><div><p class="eyebrow">Before &amp; after</p><h2 id="ba-h">Drag to see the difference</h2></div><span class="tag">Sample images</span></div>
<div style="max-width:860px;margin:0 auto">{slider()}</div>
<p style="text-align:center;margin-top:28px" class="reveal"><a class="btn btn-ghost" href="gallery.html">More results</a></p>
</div></section>

<section class="sec" aria-labelledby="why-h"><div class="wrap">
<div class="head reveal"><div><p class="eyebrow">Why Brightz</p><h2 id="why-h">A cleaner home, without the hassle</h2></div></div>
{feat_grid(why)}
</div></section>

<section class="sec alt" aria-labelledby="how-h"><div class="wrap">
<div class="head reveal"><div><p class="eyebrow">How it works</p><h2 id="how-h">Three simple steps</h2></div></div>
{steps_grid(steps)}
</div></section>

<section class="sec dark" id="area" aria-labelledby="area-h"><div class="wrap">
<div class="head reveal" style="margin-bottom:28px"><div><p class="eyebrow">Service area</p><h2 id="area-h">Serving Myrtle Beach and nearby areas</h2></div>
<a class="btn btn-sun" href="service-area.html">See where we work</a></div>
<div class="chips reveal">{chips(AREAS[:6], ' style="color:var(--navy)"')}</div>
</div></section>

<section class="sec alt" aria-labelledby="faq-h"><div class="wrap narrow">
<div class="head reveal"><div><p class="eyebrow">Questions</p><h2 id="faq-h">Good to know</h2></div></div>
{''.join(f'<details class="faq reveal"><summary>{q}</summary><div class="a">{a}</div></details>' for q, a in FAQ[:4])}
<p style="margin-top:18px"><a href="faq.html">Read all FAQs {IC['arrow']}</a></p>
</div></section>

<section class="sec" id="quote" aria-labelledby="quote-h"><div class="wrap">
<div class="split" style="align-items:start">
<div class="reveal"><p class="eyebrow">Free quote</p><h2 id="quote-h">Tell us what needs a wash</h2>
<p class="lead">Send a few details and we will get back to you. Prefer to talk? Call or text anytime.</p>
<div class="btnrow" style="margin-top:22px"><a class="btn btn-primary" href="tel:{PHONE_TEL}">{IC['phone']}{PHONE_DISPLAY}</a><a class="btn btn-ghost" href="sms:{PHONE_TEL}">{IC['sms']}Text us</a></div></div>
<div class="reveal">{form()}</div>
</div></div></section>
'''
    page('index.html', 'Brightz | Pressure Washing in Myrtle Beach, SC',
         f'Brightz offers pressure washing in Myrtle Beach, SC: driveways, patios, house washing, fences and decks. Call {PHONE_DISPLAY} for a free quote.',
         home)

    # ---- services overview
    page('services.html', 'Pressure Washing Services in Myrtle Beach, SC | Brightz',
         'Driveway, patio, pool deck, house, fence and deck pressure washing in Myrtle Beach, SC. See what Brightz cleans and get a free quote.',
f'''{phero('Pressure washing services in Myrtle Beach', 'From driveways to siding to wood, here is what we clean.', [('Home', 'index.html'), ('Services', 'services.html')])}
<section class="sec"><div class="wrap">
<div class="head reveal"><div><h2>What we clean</h2></div></div>
{service_cards()}
<div class="card pad reveal" style="margin-top:28px"><h3>Something not listed?</h3><p style="color:var(--muted);margin-top:8px">Ask us. Call <a href="tel:{PHONE_TEL}">{PHONE_DISPLAY}</a> or send the quote form.</p></div>
</div></section>
<section class="sec alt"><div class="wrap">
<div class="head reveal"><div><p class="eyebrow">How it works</p><h2>Three simple steps</h2></div></div>
{steps_grid(steps)}
</div></section>
{cta('Ready to make it bright again?', 'Call or send a few details. We will get back to you with a free quote.', label='Get a free quote')}''', cur='services.html')

    # ---- service pages
    for s in SERVICES:
        others = [o for o in SERVICES if o is not s]
        schema = [business_schema(S), {'@context': 'https://schema.org', '@type': 'Service', 'name': s['title'], 'serviceType': s['title'],
                  'provider': {'@type': 'LocalBusiness', 'name': NAME, 'telephone': PHONE_TEL}, 'areaServed': {'@type': 'City', 'name': CITY}}]
        page(f"{s['slug']}.html", f"{s['title']} in Myrtle Beach, SC | Brightz",
             f"{s['title']} in Myrtle Beach, SC. {s['blurb']} Call {PHONE_DISPLAY} for a free quote.",
f'''{phero(f"{s['title']} in Myrtle Beach", s['blurb'], [('Home', 'index.html'), ('Services', 'services.html'), (s['title'], s['slug'] + '.html')])}
<section class="sec"><div class="wrap"><div class="split">
<div class="reveal"><h2>Why it is worth doing</h2><p class="lead">{s['intro']}</p>
<h3 style="margin-top:28px">What we take care of</h3>
<ul class="checks">{''.join(f'<li>{IC["check"]}<span>{p}</span></li>' for p in s['problems'])}</ul>
<p style="margin-top:20px;color:var(--muted)"><b style="color:var(--navy)">Common surfaces:</b> {s['note']}</p>
{house_price(s)}
<div class="btnrow" style="margin-top:26px"><a class="btn btn-primary" href="tel:{PHONE_TEL}">{IC['phone']}Call {PHONE_DISPLAY}</a><a class="btn btn-ghost" href="contact.html#quote">Get a free quote</a></div></div>
<div class="reveal"><div class="card"><img class="cmp" src="{UP}media/{s['img']}" alt="{esc(s['alt'])}" width="960" height="720"><p class="cap">Left: before. Right: after. <span class="tag">Sample image</span></p></div></div>
</div></div></section>
<section class="sec alt"><div class="wrap">
<div class="head reveal"><div><p class="eyebrow">What to expect</p><h2>Simple from start to finish</h2></div></div>
{steps_grid(steps)}
</div></section>
<section class="sec"><div class="wrap">
<div class="head reveal"><div><p class="eyebrow">More services</p><h2>Also from Brightz</h2></div></div>
<div class="grid g3">{''.join(f'<a class="card svc reveal" href="{o["slug"]}.html"><img src="{UP}media/{o["img"]}" alt="{esc(o["alt"])}" loading="lazy" width="960" height="720"><div class="body"><h3>{o["short"]}</h3><p>{o["blurb"]}</p><span class="more">Learn more {IC["arrow"]}</span></div></a>' for o in others)}</div>
</div></section>
{cta(f"Need {s['short'].lower()} cleaned?", 'Call or send a few details. We will get back to you with a free quote.', label='Get a free quote')}''',
             schema=schema, cur='services.html')

    # ---- gallery
    page('gallery.html', 'Before & After Pressure Washing Photos | Brightz Myrtle Beach',
         'See the difference a pressure wash makes. Before and after results from Brightz in Myrtle Beach, SC.',
f'''{phero('Before & after', 'Drag the slider to see what a good wash can do.', [('Home', 'index.html'), ('Gallery', 'gallery.html')])}
<section class="sec"><div class="wrap">
<div class="head reveal"><div><h2>Results</h2></div><span class="tag">Sample images</span></div>
<div style="max-width:860px;margin:0 auto 48px">{slider()}</div>
<div class="grid g2">{''.join(f'<div class="card reveal"><img class="cmp" src="{UP}media/{s["img"]}" alt="{esc(s["alt"])}" loading="lazy" width="960" height="720"><p class="cap"><b>{s["short"]}</b> &middot; left before, right after &middot; sample image</p></div>' for s in SERVICES)}</div>
</div></section>
{cta('Ready to make it bright again?', 'Call or send a few details. We will get back to you with a free quote.', label='Get a free quote')}''')

    # ---- service area
    page('service-area.html', 'Pressure Washing Service Area | Myrtle Beach & Nearby | Brightz',
         'Brightz serves Myrtle Beach, SC and nearby areas. Check if we cover your neighborhood and call for a free quote.',
f'''{phero('Serving Myrtle Beach and nearby areas', 'Not sure we cover your neighborhood? Just ask.', [('Home', 'index.html'), ('Service area', 'service-area.html')])}
<section class="sec"><div class="wrap narrow">
<div class="head reveal"><div><p class="eyebrow">Where we work</p><h2>Areas we serve</h2></div></div>
<div class="chips reveal">{chips(AREAS)}</div>
<p class="lead reveal" style="margin-top:28px">{AREA_NOTE} If your area is not listed, call or text {PHONE_DISPLAY} and we will let you know.</p>
<div class="btnrow reveal" style="margin-top:24px"><a class="btn btn-primary" href="tel:{PHONE_TEL}">{IC['phone']}Call {PHONE_DISPLAY}</a><a class="btn btn-ghost" href="contact.html#quote">Get a free quote</a></div>
</div></section>
<section class="sec alt"><div class="wrap">
<div class="head reveal"><div><p class="eyebrow">Services</p><h2>What we clean near you</h2></div></div>
{service_cards()}
</div></section>
{cta('Ready to make it bright again?', 'Call or send a few details. We will get back to you with a free quote.', label='Get a free quote')}''')

    # ---- FAQ
    faq_schema = [business_schema(S), {'@context': 'https://schema.org', '@type': 'FAQPage', 'mainEntity': [
        {'@type': 'Question', 'name': q, 'acceptedAnswer': {'@type': 'Answer', 'text': re.sub(r'<[^>]+>', '', a)}} for q, a in FAQ]}]
    page('faq.html', 'Pressure Washing FAQ | Brightz Myrtle Beach',
         'Answers to common pressure washing questions: what can be washed, how to get a quote, how often to wash, and more.',
f'''{phero('Frequently asked questions', 'Quick answers before you call.', [('Home', 'index.html'), ('FAQ', 'faq.html')])}
<section class="sec"><div class="wrap narrow">
{''.join(f'<details class="faq"><summary>{q}</summary><div class="a">{a}</div></details>' for q, a in FAQ)}
</div></section>
{cta('Still have a question?', 'Call or text and we will answer it.', label='Get a free quote')}''', schema=faq_schema)

    # ---- online booking: pick a service
    bk = booking_chooser(S)
    if bk:
        page('book.html', 'Book Pressure Washing Online | Brightz Myrtle Beach',
             'Pick a pressure washing service and choose a time that works for you. Driveways, house washing, decks and more in Myrtle Beach, SC.',
             phero('Book online', 'Tell us what you need, then pick a day and time.', [('Home', 'index.html'), ('Book online', 'book.html')]) + bk)

    # ---- about
    page('about.html', 'About Brightz | Pressure Washing in Myrtle Beach, SC',
         'Meet Brightz, a pressure washing business serving Myrtle Beach, SC. Learn who we are and how we work.',
f'''{phero('About Brightz', f'A pressure washing business serving {CITY}.', [('Home', 'index.html'), ('About', 'about.html')])}
<section class="sec"><div class="wrap"><div class="split">
<div class="reveal"><p class="eyebrow">About us</p><h2>Pressure washing, done right</h2>
<p class="lead">Brightz is a pressure washing business serving {CITY} and nearby areas. We clean driveways, patios, pool decks, siding, fences and decks, so your home looks bright again.</p>
<div class="slogan on-light">{SLOGAN_HTML}</div>
<p class="lead">Call or text {PHONE_DISPLAY} and tell us what needs a wash. We will get back to you with a free quote.</p>
<p class="lead">Need landscaping or painting too? Ask about bundling it with your wash.</p>
<div class="btnrow" style="margin-top:26px"><a class="btn btn-primary" href="tel:{PHONE_TEL}">{IC['phone']}Call {PHONE_DISPLAY}</a><a class="btn btn-ghost" href="contact.html#quote">Get a free quote</a></div></div>
<div class="reveal card pad logo-card"><img src="{UP}{S['logo']}" alt="{NAME} logo" width="{S['logo_wh'][0]}" height="{S['logo_wh'][1]}" loading="lazy"></div>
</div></div></section>
<section class="sec alt"><div class="wrap">
<div class="head reveal"><div><p class="eyebrow">What we care about</p><h2>How we work</h2></div></div>
{feat_grid(why[:3], 'g3')}
</div></section>
<section class="sec"><div class="wrap narrow reveal">{other_biz_card(S).replace('class="xlink"', 'class="xlink light"')}</div></section>
{cta('Ready to make it bright again?', 'Call or send a few details. We will get back to you with a free quote.', label='Get a free quote')}''')

    # ---- contact
    mail_line = f'<a href="mailto:{EMAIL}">{EMAIL}</a>' if EMAIL else ''
    page('contact.html', 'Contact & Free Quote | Brightz Pressure Washing Myrtle Beach',
         f'Get a free pressure washing quote in Myrtle Beach, SC. Call or text {PHONE_DISPLAY} or send the quote form.',
f'''{phero('Get your free quote', 'Call, text or send the form. We will get back to you.', [('Home', 'index.html'), ('Contact', 'contact.html')])}
<section class="sec" id="quote"><div class="wrap"><div class="split" style="align-items:start">
<div class="reveal"><h2>Let's talk</h2>
<div class="btnrow" style="margin-top:22px"><a class="btn btn-primary" href="tel:{PHONE_TEL}">{IC['phone']}Call {PHONE_DISPLAY}</a><a class="btn btn-ghost" href="sms:{PHONE_TEL}">{IC['sms']}Text us</a></div>
<ul class="checks" style="margin-top:28px">
<li>{IC['phone']}<span><b style="color:var(--navy)">Phone / text:</b> <a href="tel:{PHONE_TEL}">{PHONE_DISPLAY}</a></span></li>
{('<li>' + IC['msg'] + '<span><b style="color:var(--navy)">Email:</b> ' + mail_line + '</span></li>') if EMAIL else ''}
<li>{IC['pin']}<span><b style="color:var(--navy)">Area:</b> Horry County and nearby (Socastee based)</span></li>
<li>{IC['clock'] if 'clock' in IC else IC['pin']}<span><b style="color:var(--navy)">Hours:</b> {HOURS_HTML}</span></li>
</ul>
<p class="fine" style="margin-top:20px">Tip: photos of the area you want cleaned help us quote faster. Text them to {PHONE_DISPLAY}.</p></div>
<div class="reveal">{form()}</div>
</div></div></section>''')

    return P
