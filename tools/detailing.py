"""Detail Buddy Auto Care section  ->  /detailing/

All service names, inclusions, packages and FAQ answers below are standard industry copy written
as a starting point. Confirm each one with the owner before launch (see README checklist).
"""
import re
from common import *

S = SITES['db']
UP = S['up']

SIZES = ['Sedan', 'Mid-size SUV', 'Large SUV', 'Extra-large']
PRICES = {'car-wash': [35, 45, 55, 70], 'interior-detailing': [80, 95, 105, 115], 'full-detailing': [100, 125, 145, 165]}
SIZE_NOTE = 'Starting prices by vehicle size. The price goes up with how dirty the vehicle is, and we confirm it before we start.'


def price_rows(slug):
    return [(a, f'${b}') for a, b in zip(SIZES, PRICES[slug])]


SERVICES = [
 dict(slug='car-wash', short='Basic car wash', title='Basic Car Wash', icon='drop', tone=1,
      blurb='A careful hand wash that gets the dirt off paint, wheels and glass.',
      intro='Sun, salt air, pollen and road film build up fast on the coast. A basic wash lifts the grime and leaves the car clean and ready to drive.',
      includes=['Hand wash and gentle hand dry', 'Wheels and tires cleaned', 'Exterior glass cleaned', 'Tires dressed for a clean, finished look'],
      good=['Regular upkeep between full details', 'Before a trip, a sale or an event', 'A quick, affordable clean without the full treatment'],
      time='45 minutes to an hour for a small car, up to about 2 hours for a larger or dirtier one',
      faq=[('How long does a basic wash take?', 'About 45 minutes to an hour for a small car, depending on how dirty it is. Larger or very dirty vehicles can take up to about two hours.'),
           ('Does a basic wash include wax?', 'No. Wax, sealant and paint protection are separate. See our <a href="paint-protection.html">paint enhancement and protection</a> service, or ask us for a quote.')]),
 dict(slug='interior-detailing', short='Interior detailing', title='Interior Detailing', icon='wheel', tone=2,
      blurb='A deep clean for seats, carpets, dash and every corner you touch every day, with a basic exterior wash.',
      intro='You sit in your car every day, and it shows. An interior detail goes past a quick vacuum, cleaning the surfaces and the small spots where dust, crumbs and spills hide, so the cabin feels fresh again.',
      includes=['Thorough vacuum of seats, carpets and trunk', 'Dash, console and door panels cleaned', 'Vents, cup holders and seams brushed out',
                'Floor mats cleaned', 'Leather cleaned and conditioned, fabric cleaned', 'Interior glass cleaned streak-free', 'Spot treatment for stains where possible', 'Basic exterior wash included'],
      good=['Families, pets and daily commuters', 'Spills, stains and lingering smells', 'A fresh start after buying a used car'],
      time='Booking holds about 2 hours',
      faq=[('Can you remove stains and odors?', 'Many can be greatly improved. Results depend on what caused the stain or smell and how long it has been there, and we will be upfront about what to expect.'),
           ('Do you clean leather?', 'Yes, leather is cleaned and conditioned, and fabric seats are cleaned with products suited to the material.')]),
 dict(slug='full-detailing', short='Full detail', title='Full Detailing', icon='spark', tone=3,
      blurb='The complete inside-and-out clean, from wheels to headliner. Wax and paint protection are separate.',
      intro='A full detail combines a deep interior clean and a thorough exterior wash in one visit. It is the best reset for a vehicle that has not had a deep clean in a while, and a great starting point before moving to regular maintenance.',
      includes=['Hand wash, wheels, tires and exterior glass', 'Everything in our interior detail', 'Extra attention to trim, seams and hard-to-reach spots',
                'Final inspection of the whole vehicle', 'Add-ons available, such as pet hair removal or headlight restoration'],
      time='Booking holds about 4 hours',
      good=['First-time detail or a long-overdue one', 'Selling, trading in or returning a vehicle', 'Getting a car ready for a road trip or a season'],
      faq=[('Does a full detail include wax or paint protection?', 'No. Those are separate and priced on their own. Ask us about <a href="paint-protection.html">paint enhancement and protection</a>.'),
           ('What is the difference between a full detail and a wash?', 'A wash removes surface dirt. A detail cleans, restores and protects every surface, inside and out, and takes far more time and care.'),
           ('How long does a full detail take?', 'It depends on the size and condition of the vehicle and any add-ons. The online booking holds about four hours, and larger or very dirty vehicles can take longer.')]),
 dict(slug='paint-protection', short='Paint enhancement & protection', title='Paint Enhancement & Protection', icon='shield', tone=4,
      blurb='Polish away light swirls and lock in shine with sealant or ceramic protection.',
      intro='Paint takes a beating from sun, salt and washing. Polishing can reduce light swirl marks and dullness, and a protective layer on top helps keep the finish glossy and easier to clean.',
      includes=['Wash and decontamination to prep the paint', 'Machine polish to reduce light swirls and dullness', 'Sealant or ceramic protection, depending on your choice',
                'Trim and glass wiped clean of polish', 'Care tips to help the finish last'],
      good=['Dull, hazy or swirled paint', 'New vehicles you want to keep looking new', 'Anyone who wants easier washing and longer-lasting shine'],
      time='Quote after we see the vehicle',
      faq=[('Will polishing remove all scratches?', 'Polishing can reduce light swirls and fine marks. Deep scratches that catch a fingernail usually need more than a polish, and we will tell you what is realistic before we start.'),
           ('What is the difference between wax, sealant and ceramic coating?', 'Wax is a traditional, natural shine. Sealants are synthetic and typically last longer. Ceramic coatings form a harder, longer-lasting layer but need more prep. How long any of them lasts depends on the product, the prep and how the car is cared for.')]),
]

TIERS = [
 dict(name='Basic Wash', slug='car-wash', tag='A clean car, done by hand.',
      items=['Hand wash and dry', 'Wheels and tires cleaned', 'Exterior glass cleaned', 'About 45 minutes to 2 hours']),
 dict(name='Interior + Basic Exterior', slug='interior-detailing', tag='A deep interior clean plus a basic wash outside.',
      items=['Everything in Basic Wash', 'Thorough vacuum, seats to trunk', 'Dash, console and panels cleaned', 'Interior glass and floor mats']),
 dict(name='Full Detail', slug='full-detailing', tag='A deep clean inside and out. No wax or paint protection.', feat='Most complete',
      items=['Everything in the Interior package', 'Trim, seams and hard-to-reach spots', 'Final inspection', 'Wax and paint protection are separate']),
]

ADDON_NOTE = 'Add-ons run about $10 to $50 depending on the vehicle. Mention what you want when you book.'
ADDONS = [('Pet hair removal', 'paw'), ('Odor treatment', 'leaf'), ('Headlight restoration', 'sun'),
          ('Engine bay cleaning', 'car'), ('Trim restoration', 'star'), ('Extra stain treatment', 'drop')]
_ADD_IC = {k: svg(k, 26, 1.8) for k in ('paw', 'leaf', 'sun', 'car', 'star', 'drop')}

FAQ = [
 ('How do I book?', f'Book online, or call or text {PHONE_DISPLAY}. Tell us the vehicle and what you want done, and photos help.'),
 ('How do I pay?', 'You pay after the job. Nothing is charged when you book online, and we confirm the final price before we start.'),
 ('How much does it cost?', 'A basic wash starts at $35 for a sedan, an interior detail at $80 and a full detail at $100. Prices go up with vehicle size and how dirty it is. See the <a href="packages.html">packages page</a> for every size. Add-ons run about $10 to $50.'),
 ('What is the difference between a car wash and a detail?', 'A wash removes surface dirt. A detail is a thorough clean, restore and protect job, covering the paint, wheels, glass and every interior surface.'),
 ('How long does a detail take?', 'A basic wash takes about 45 minutes to 2 hours depending on the vehicle and how dirty it is. Interior and full details take longer, and we hold a few hours when you book online.'),
 ('How often should I detail my car?', 'Many owners do a full detail once or twice a year with lighter maintenance in between. Coastal sun, salt air and pollen are hard on a finish, so a little more often can pay off here.'),
 ('Will detailing remove scratches?', 'Polishing can reduce light swirls and fine marks. Deep scratches that catch a fingernail usually need paint repair, and we will tell you what is realistic.'),
 ('Can you get out stains, pet hair and odors?', 'Many can be greatly improved. Results depend on what caused them and how long they have been there, and we are upfront about what to expect.'),
 ('What kinds of vehicles do you detail?', 'Cars, trucks and SUVs. Tell us the year, make and model when you call, and ask about anything unusual.'),
 ('What should I do before my appointment?', 'Remove personal items, loose trash and child seats if you can. It helps us focus the time on cleaning rather than clearing.'),
]

NAV = [('Services', 'services.html'), ('Packages', 'packages.html'), ('Care tips', 'care-tips.html'),
       ('About', 'about.html'), ('FAQ', 'faq.html'), ('Contact', 'contact.html')]
SVC_LINKS = [(s['short'], s['slug'] + '.html') for s in SERVICES] + [('Packages & add-ons', 'packages.html')]
BLURB = f'Professional auto detailing in {CITY}.'

steps = [('1', 'Tell us about your vehicle', 'Call, text or send the form with the year, make, model and what you would like done.'),
         ('2', 'Pick a time', 'We give you a quote and find a time that works for you.'),
         ('3', 'We detail it', 'Careful, hands-on work, inside and out, with products suited to each surface.'),
         ('4', 'Look it over and enjoy', 'Check the finish, then get back on the road in a car that feels new again.')]
why = [('wheel', 'Hands-on care', 'Careful work by hand where it counts, not a rushed drive-through.'),
       ('drop', 'The right product for each surface', 'Paint, glass, leather and fabric all need different care.'),
       ('msg', 'Clear communication', 'A straight answer on what is included and what to expect before we start.'),
       ('clock', 'Easy booking', 'Call, text or send the form. We will find a time that fits.')]


def form():
    opts = ''.join(f'<option>{s["title"]}</option>' for s in SERVICES) + '<option>Not sure, help me choose</option>'
    return quote_form('Detail Buddy', opts, vehicle=True, service_label='Service needed')


def trust_strip():
    items = ['Call or text to book', f'Based in {CITY}', 'Cars, trucks and SUVs']
    return '<div class="trust"><div class="wrap"><ul>' + ''.join(f'<li>{IC["check"]}<span>{i}</span></li>' for i in items) + '</ul></div></div>\n'


# AI-generated photos (Hugging Face Z-Image-Turbo), saved on this site as media/db-<name>.webp
# (hero, exterior, interior, full, protection, wheels, about, packages, care). The same files are also kept in the
# public Hugging Face dataset below, which the build only uses if a local file is missing.
import pathlib
IMG_BASE = 'https://huggingface.co/datasets/Lalfano/detail-buddy-site-images/resolve/main/'
HF_FILE = {'hero': 'hero-a', 'exterior': 'exterior-b', 'full': 'full-b', 'protection': 'protection-b'}   # chosen variants in the dataset
SVC_IMG = {'car-wash': 'exterior', 'interior-detailing': 'interior', 'full-detailing': 'full', 'paint-protection': 'protection'}
ALT = {'hero': 'Glossy blue sedan in a clean detailing garage', 'exterior': 'Car hood covered in foam during a hand wash',
       'interior': 'Spotless black leather car interior', 'full': 'Freshly detailed SUV gleaming in a garage',
       'protection': 'Water beading on freshly coated paint', 'wheels': 'Clean alloy wheel with water drops',
       'about': 'Gloved hands polishing a car door', 'packages': 'Orange sports coupe at sunset', 'care': 'Microfiber towels and car care sprays'}


def img_src(name):
    local = pathlib.Path(__file__).resolve().parent.parent / 'media' / f'db-{name}.webp'
    return f'{UP}media/db-{name}.webp' if local.exists() else f'{IMG_BASE}{HF_FILE.get(name, name)}.webp'


def bg(name, prio=False):
    """Decorative background photo. Removes itself if it fails to load, leaving the gradient behind it."""
    load = 'fetchpriority="high"' if prio else 'loading="lazy" decoding="async"'
    return f'<img class="bg" src="{img_src(name)}" alt="" {load} onerror="this.remove()">'


def shot(name, tone=1, icon='spark', cls=''):
    """Framed photo with a gradient fallback underneath."""
    return (f'<div class="shot tone{tone} {cls}"><span class="fb" aria-hidden="true">{svg(icon, 64, 1.4)}</span>'
            f'<img src="{img_src(name)}" alt="{esc(ALT[name])}" width="1280" height="960" loading="lazy" decoding="async" onerror="this.remove()"></div>')


def tile(s):
    return (f'<a class="tile tone{s["tone"]} reveal" href="{s["slug"]}.html"><span class="fb" aria-hidden="true">{svg(s["icon"], 72, 1.4)}</span>'
            f'{bg(SVC_IMG[s["slug"]])}<h3>{s["short"]}</h3><p>{s["blurb"]}</p><span class="more">Learn more {IC["arrow"]}</span></a>')


def service_cards(cls='g4', items=None):
    cols = 't3' if cls == 'g3' else 't2'
    return f'<div class="tiles {cols}">' + ''.join(tile(s) for s in (items or SERVICES)) + '</div>'


def service_price(s):
    if s['slug'] in PRICES:
        return price_table(price_rows(s['slug']) + [('Time', s['time'])], SIZE_NOTE + (' ' + ADDON_NOTE if s['slug'] != 'car-wash' else ''), 'Pricing')
    return price_table([('Price', 'Quote after we see the vehicle'), ('Time', s['time'])], 'Every vehicle and finish is different, so we quote paint work individually. Call or text with photos.', 'Pricing')


def tier_cards():
    out = '<div class="grid g3 tiers">'
    for t in TIERS:
        feat = ' feat' if t.get('feat') else ''
        badge = f'<span class="badge">{t["feat"]}</span>' if t.get('feat') else ''
        out += f'''<div class="tier card reveal{feat}">{badge}
<h3>{t['name']}</h3><p class="tl">{t['tag']}</p>
<ul class="checks">{''.join(f'<li>{IC["check"]}<span>{i}</span></li>' for i in t['items'])}</ul>
<div class="tier-foot"><p class="from">Starting at</p><ul class="sizes">{''.join(f'<li><span>{a}</span><b>{b}</b></li>' for a, b in price_rows(t['slug']))}</ul><a class="btn {'btn-primary' if t.get('feat') else 'btn-ghost'}" href="contact.html#quote">Get a quote</a></div>
</div>'''
    return out + '</div>'


def build():
    P = {}

    def page(fname, title, desc, body, schema=None, cur=None):
        P[fname] = assemble(S, title, desc, fname, NAV, SVC_LINKS, BLURB, body, schema or [business_schema(S, 'AutomotiveBusiness')], cur)

    # ---- home
    home = f'''<section class="dh2" aria-labelledby="hero-h">
{bg('hero', True)}
<img class="bg bg-dirty" src="{img_src('hero-dirty')}" alt="" decoding="async" onerror="this.remove()">
<span class="wash-line" aria-hidden="true"></span>
<div class="wrap">
<div class="dh-copy">
<img class="dh-logo" src="{UP}{S['logo']}" alt="Detail Buddy Professional Auto Care logo" width="{S['logo_wh'][0]}" height="{S['logo_wh'][1]}" fetchpriority="high">
<h1 id="hero-h">Your car, back to its best.</h1>
<p class="sub">Car washes, interior and full detailing in {CITY}.</p>
{SLOGAN_HTML}
<div class="btnrow">
<a class="btn btn-sun" href="tel:{PHONE_TEL}">{IC['phone']}Call {PHONE_DISPLAY}</a>
<a class="btn btn-white" href="contact.html#quote">Get a quote</a>
</div>
</div>
</div>
</section>
{trust_strip()}
<section class="sec" aria-labelledby="svc-h"><div class="wrap">
<div class="head reveal"><div><p class="eyebrow">Services</p><h2 id="svc-h">Detailing for every part of your car</h2></div>
<a class="btn btn-ghost" href="services.html">Compare services</a></div>
{service_cards()}
</div></section>

<section class="sec alt" aria-labelledby="pk-h"><div class="wrap">
<div class="banner reveal">{bg('packages')}<div class="bn-copy"><p class="eyebrow">Packages</p><h2 id="pk-h">Pick the level of care you need</h2>
<p class="lead">From a basic wash to a full detail, with clear starting prices.</p>
<a class="btn btn-sun" href="packages.html">See packages and add-ons</a></div></div>
{tier_cards()}
<p class="fine reveal" style="margin-top:18px">{SIZE_NOTE}</p>
</div></section>

<section class="sec" aria-labelledby="why-h"><div class="wrap"><div class="split">
<div class="reveal">{shot('about', 3, 'wheel')}</div>
<div class="reveal"><p class="eyebrow">Why Detail Buddy</p><h2 id="why-h">Care you can see and feel</h2>
<ul class="why-list">{''.join(f'<li><span class="ic">{svg(i, 26, 1.8)}</span><div><b>{t}</b><p>{d}</p></div></li>' for i, t, d in why)}</ul></div>
</div></div></section>

<section class="sec dark" aria-labelledby="coast-h"><div class="wrap"><div class="split">
<div class="reveal"><p class="eyebrow">Coastal car care</p><h2 id="coast-h">The beach is tough on paint</h2>
<p class="lead">Salt air, strong sun, pollen and bird droppings all wear on a finish. A little regular care goes a long way.</p>
<div class="btnrow" style="margin-top:24px"><a class="btn btn-sun" href="care-tips.html">Read our care tips</a></div></div>
<div class="reveal">{shot('wheels', 2, 'drop', 'on-dark')}
<ul class="checks" style="margin-top:22px">
<li>{IC['sun']}<span>Sun and heat can fade and dry out paint and plastics.</span></li>
<li>{IC['drop']}<span>Salty air speeds up dulling and corrosion on exposed metal.</span></li>
<li>{IC['leaf']}<span>Pollen, sap and droppings can etch the finish if left on.</span></li>
</ul></div>
</div></div></section>

<section class="sec alt" aria-labelledby="how-h"><div class="wrap">
<div class="head reveal"><div><p class="eyebrow">How it works</p><h2 id="how-h">Four easy steps</h2></div></div>
{steps_grid(steps).replace('g3', 'g4')}
</div></section>

<section class="sec" aria-labelledby="faq-h"><div class="wrap narrow">
<div class="head reveal"><div><p class="eyebrow">Questions</p><h2 id="faq-h">Good to know</h2></div></div>
{''.join(f'<details class="faq reveal"><summary>{q}</summary><div class="a">{a}</div></details>' for q, a in FAQ[:4])}
<p style="margin-top:18px"><a href="faq.html">Read all FAQs {IC['arrow']}</a></p>
</div></section>

<section class="sec alt" id="quote" aria-labelledby="quote-h"><div class="wrap">
<div class="split" style="align-items:start">
<div class="reveal"><p class="eyebrow">Get a quote</p><h2 id="quote-h">Tell us about your vehicle</h2>
<p class="lead">Send a few details and we will get back to you. Prefer to talk? Call or text anytime.</p>
<div class="btnrow" style="margin-top:22px"><a class="btn btn-primary" href="tel:{PHONE_TEL}">{IC['phone']}{PHONE_DISPLAY}</a><a class="btn btn-ghost" href="sms:{PHONE_TEL}">{IC['sms']}Text us</a></div></div>
<div class="reveal">{form()}</div>
</div></div></section>
'''
    page('index.html', 'Detail Buddy | Professional Auto Detailing in Myrtle Beach, SC',
         f'Detail Buddy offers mobile car washes, interior and full auto detailing in Myrtle Beach, SC, with starting prices. Call or text {PHONE_DISPLAY} to book.', home)

    # ---- services overview with comparison table
    rows = [('Hand wash and dry', 1, 1, 1, 1), ('Wheels and tires', 1, 1, 1, 0), ('Exterior glass', 1, 1, 1, 0),
            ('Bug, tar and sap removal', 0, 0, 1, 1), ('Vacuum seats, carpets and trunk', 0, 1, 1, 0), ('Dash, console and door panels', 0, 1, 1, 0),
            ('Interior glass', 0, 1, 1, 0), ('Leather and fabric care', 0, 1, 1, 0), ('Machine polish for light swirls', 0, 0, 0, 1),
            ('Wax, sealant or ceramic protection', 0, 0, 0, 1)]
    yes = f'<span class="yes">{IC["check"]}<span class="sr">Included</span></span>'
    no = '<span class="no" aria-hidden="true">&ndash;</span><span class="sr">Not included</span>'
    head_cols = ''.join(f'<th scope="col">{n}</th>' for n in ['Basic wash', 'Interior + wash', 'Full detail', 'Paint protection'])
    body_rows = ''.join('<tr><th scope="row">' + r[0] + '</th>' + ''.join(f'<td>{yes if v else no}</td>' for v in r[1:]) + '</tr>' for r in rows)
    page('services.html', 'Auto Detailing Services in Myrtle Beach, SC | Detail Buddy',
         'Basic car wash, interior, full detailing and paint protection in Myrtle Beach, SC. Compare what is included and get a quote from Detail Buddy.',
f'''{phero('Auto detailing services in Myrtle Beach', 'Four ways to bring your vehicle back to life, with starting prices. Compare them below.', [('Home', 'index.html'), ('Services', 'services.html')], bg('full'))}
<section class="sec"><div class="wrap">
<div class="head reveal"><div><h2>Our services</h2></div></div>
{service_cards()}
</div></section>
<section class="sec alt"><div class="wrap">
<div class="head reveal"><div><p class="eyebrow">Compare</p><h2>What is included</h2></div></div>
<div class="tablewrap card reveal"><table class="matrix"><caption class="sr">Services compared</caption><thead><tr><th scope="col"><span class="sr">Feature</span></th>{head_cols}</tr></thead><tbody>{body_rows}</tbody></table></div>
<p class="fine reveal" style="margin-top:14px">Exact inclusions are confirmed when we quote, and depend on the vehicle and its condition. Starting prices are on each service page and on the <a href="packages.html">packages page</a>.</p>
</div></section>
<section class="sec"><div class="wrap narrow">
<div class="head reveal"><div><p class="eyebrow">Wash vs detail</p><h2>Not just a car wash</h2></div></div>
<p class="lead reveal">A wash removes surface dirt. A detail cleans, restores and protects each surface, inside and out, using the right products and technique for paint, glass, leather, fabric and trim. It takes more time and care, and the difference shows.</p>
<div class="btnrow reveal" style="margin-top:24px"><a class="btn btn-primary" href="packages.html">See packages</a><a class="btn btn-ghost" href="care-tips.html">Car care tips</a></div>
</div></section>
{cta('Not sure which service you need?', 'Call or text and tell us about your vehicle. We will point you to the right one.', label='Get a quote')}''', cur='services.html')

    # ---- service pages
    for s in SERVICES:
        others = [o for o in SERVICES if o is not s]
        schema = [business_schema(S, 'AutomotiveBusiness'), {'@context': 'https://schema.org', '@type': 'Service', 'name': s['title'], 'serviceType': s['title'],
                  'provider': {'@type': 'AutomotiveBusiness', 'name': S['name'], 'telephone': PHONE_TEL}, 'areaServed': {'@type': 'City', 'name': CITY}},
                  {'@context': 'https://schema.org', '@type': 'FAQPage', 'mainEntity': [
                      {'@type': 'Question', 'name': q, 'acceptedAnswer': {'@type': 'Answer', 'text': re.sub(r'<[^>]+>', '', a)}} for q, a in s['faq']]}]
        page(f"{s['slug']}.html", f"{s['title']} in Myrtle Beach, SC | Detail Buddy",
             f"{s['title']} in Myrtle Beach, SC. {s['blurb']} Call {PHONE_DISPLAY} for a quote.",
f'''{phero(f"{s['title']} in Myrtle Beach", s['blurb'], [('Home', 'index.html'), ('Services', 'services.html'), (s['short'], s['slug'] + '.html')], bg(SVC_IMG[s['slug']]))}
<section class="sec"><div class="wrap"><div class="split" style="align-items:start">
<div class="reveal"><h2>What it is</h2><p class="lead">{s['intro']}</p>
<h3 style="margin-top:28px">What is included</h3>
<ul class="checks">{''.join(f'<li>{IC["check"]}<span>{p}</span></li>' for p in s['includes'])}</ul>
<p class="fine" style="margin-top:16px">Inclusions are confirmed when we quote and depend on the vehicle and its condition.</p>
{service_price(s)}
<div class="btnrow" style="margin-top:26px"><a class="btn btn-primary" href="tel:{PHONE_TEL}">{IC['phone']}Call {PHONE_DISPLAY}</a><a class="btn btn-ghost" href="contact.html#quote">Get a quote</a></div></div>
<div class="reveal"><div class="card">{shot(SVC_IMG[s['slug']], s['tone'], s['icon'], 'flat')}<div class="pad" style="padding:26px 28px 30px"><h3>Great for</h3>
<ul class="checks">{''.join(f'<li>{IC["check"]}<span>{g}</span></li>' for g in s['good'])}</ul></div></div></div>
</div></div></section>
<section class="sec alt"><div class="wrap">
<div class="head reveal"><div><p class="eyebrow">What to expect</p><h2>Simple from start to finish</h2></div></div>
{steps_grid(steps).replace('g3', 'g4')}
</div></section>
<section class="sec"><div class="wrap narrow">
<div class="head reveal"><div><p class="eyebrow">Questions</p><h2>About {s['short'].lower()}</h2></div></div>
{''.join(f'<details class="faq reveal"><summary>{q}</summary><div class="a">{a}</div></details>' for q, a in s['faq'])}
</div></section>
<section class="sec alt"><div class="wrap">
<div class="head reveal"><div><p class="eyebrow">More services</p><h2>Also from Detail Buddy</h2></div></div>
{service_cards('g3', others)}
</div></section>
{cta(f"Ready for {s['short'].lower()}?", 'Call or send a few details. We will get back to you with a quote.', label='Get a quote')}''', schema=schema, cur='services.html')

    # ---- packages
    addons = ''.join(f'<li class="addon card reveal"><span class="ic">{_ADD_IC[ic]}</span><b>{n}</b></li>' for n, ic in ADDONS)
    page('packages.html', 'Auto Detailing Packages & Add-Ons | Detail Buddy Myrtle Beach',
         'Detail Buddy detailing prices in Myrtle Beach, SC: basic car wash from $35, interior detail from $80, full detail from $100, plus add-ons.',
f'''{phero('Packages and add-ons', 'Choose the level of care that fits your vehicle and your schedule.', [('Home', 'index.html'), ('Packages', 'packages.html')], bg('packages'))}
<section class="sec"><div class="wrap">
<div class="head reveal"><div><p class="eyebrow">Packages</p><h2>Three ways to get it done</h2></div></div>
{tier_cards()}
<p class="fine reveal" style="margin-top:18px">{SIZE_NOTE}</p>
</div></section>
<section class="sec alt"><div class="wrap">
<div class="head reveal"><div><p class="eyebrow">Add-ons</p><h2>Extras for any package</h2></div></div>
<ul class="grid g3 addons" style="list-style:none;margin:0;padding:0">{addons}</ul>
<p class="fine reveal" style="margin-top:18px">{ADDON_NOTE}</p>
</div></section>
<section class="sec"><div class="wrap narrow">
<div class="head reveal"><div><p class="eyebrow">Not sure?</p><h2>Which package is right for me?</h2></div></div>
<div class="grid g3">
<div class="card pad reveal"><h3>Just need it clean?</h3><p style="color:var(--muted);margin-top:8px">Book a <b>Basic Wash</b> to keep things looking good.</p></div>
<div class="card pad reveal"><h3>Inside is the problem?</h3><p style="color:var(--muted);margin-top:8px">Go with <b>Interior + Basic Exterior</b> for a deep clean of the cabin.</p></div>
<div class="card pad reveal"><h3>Overdue for a reset?</h3><p style="color:var(--muted);margin-top:8px">Choose a <b>Full Detail</b> for a deep clean inside and out.</p></div>
</div></div></section>
{cta('Want help choosing?', 'Call or text and tell us about your vehicle. We will recommend the right fit.', label='Get a quote')}''')

    # ---- care tips
    tips = [('drop', 'Wash it the gentle way', 'Rinse first to lift grit, use clean microfiber or a soft mitt, and dry with a clean towel. Dirt dragged across paint is what causes swirl marks.'),
            ('sun', 'Skip direct sun', 'Washing in hot sun dries soap and water spots onto the paint. Early morning or shade is easier on the finish.'),
            ('shield', 'Keep a layer of protection on', 'Wax, sealant or a ceramic coating gives the sun, salt and dirt something to attack other than your paint, and makes washing easier.'),
            ('leaf', 'Remove droppings and sap quickly', 'Bird droppings and tree sap can etch the finish if they bake on. Soften and lift them soon, rather than scrubbing them dry.'),
            ('wheel', 'Little and often inside', 'A regular vacuum and a quick wipe of the dash and door panels keeps dust and grit from grinding into surfaces.'),
            ('car', 'Rinse after the beach', 'Salt and sand are rough on paint and metal. A fresh-water rinse, including the underside, helps after beach trips.')]
    page('care-tips.html', 'Car Care Tips for Myrtle Beach Drivers | Detail Buddy',
         'Simple car care tips for coastal drivers: how to wash safely, protect paint from sun and salt, and when to book a professional detail.',
f'''{phero('Car care tips for coastal drivers', 'Simple habits that keep your car looking better between details.', [('Home', 'index.html'), ('Care tips', 'care-tips.html')], bg('care'))}
<section class="sec"><div class="wrap">
<div class="head reveal"><div><p class="eyebrow">Between details</p><h2>Keep the shine going</h2></div></div>
{feat_grid(tips, 'g3')}
</div></section>
<section class="sec alt"><div class="wrap narrow">
<div class="head reveal"><div><p class="eyebrow">How often?</p><h2>When to book a professional detail</h2></div></div>
<p class="lead reveal">Many owners schedule a full detail once or twice a year and keep up with lighter maintenance in between. Coastal sun, salt air and pollen are hard on a finish, so a little more often can pay off. Book sooner if you notice dull or hazy paint, lingering smells, stains, or a finish that no longer beads water.</p>
<div class="btnrow reveal" style="margin-top:24px"><a class="btn btn-primary" href="packages.html">See packages</a><a class="btn btn-ghost" href="contact.html#quote">Get a quote</a></div>
</div></section>
{cta('Let us handle the hard part', 'Call or text and tell us about your vehicle.', label='Get a quote')}''')

    # ---- FAQ
    faq_schema = [business_schema(S, 'AutomotiveBusiness'), {'@context': 'https://schema.org', '@type': 'FAQPage', 'mainEntity': [
        {'@type': 'Question', 'name': q, 'acceptedAnswer': {'@type': 'Answer', 'text': re.sub(r'<[^>]+>', '', a)}} for q, a in FAQ]}]
    page('faq.html', 'Auto Detailing FAQ | Detail Buddy Myrtle Beach',
         'Answers to common auto detailing questions: wash vs detail, how long it takes, scratches, stains, and how to book.',
f'''{phero('Frequently asked questions', 'Quick answers before you book.', [('Home', 'index.html'), ('FAQ', 'faq.html')])}
<section class="sec"><div class="wrap narrow">
{''.join(f'<details class="faq"><summary>{q}</summary><div class="a">{a}</div></details>' for q, a in FAQ)}
</div></section>
{cta('Still have a question?', 'Call or text and we will answer it.', label='Get a quote')}''', schema=faq_schema)

    # ---- online booking: pick a service
    bk = booking_chooser(S)
    if bk:
        page('book.html', 'Book Auto Detailing Online | Detail Buddy Myrtle Beach',
             'Pick an auto detailing service and choose a time that works for you. Basic car wash, interior and full details in Myrtle Beach, SC.',
             phero('Book online', 'Tell us what you need, then pick a day and time.', [('Home', 'index.html'), ('Book online', 'book.html')]) + bk)

    # ---- about
    page('about.html', 'About Detail Buddy | Auto Detailing in Myrtle Beach, SC',
         'Meet Detail Buddy, a professional auto detailing business serving Myrtle Beach, SC. Learn how we work.',
f'''{phero('About Detail Buddy', f'Professional auto care in {CITY}.', [('Home', 'index.html'), ('About', 'about.html')], bg('about'))}
<section class="sec"><div class="wrap"><div class="split">
<div class="reveal"><p class="eyebrow">About us</p><h2>Your car's friendly detailer</h2>
<p class="lead">Detail Buddy is a professional auto detailing business serving {CITY}. We clean, restore and protect vehicles inside and out, so you get to enjoy a car that looks and feels great.</p>
<div class="slogan on-light">{SLOGAN_HTML}</div>
<p class="lead">Call or text {PHONE_DISPLAY} and tell us about your vehicle. We will get back to you with a quote.</p>
<div class="btnrow" style="margin-top:26px"><a class="btn btn-primary" href="tel:{PHONE_TEL}">{IC['phone']}Call {PHONE_DISPLAY}</a><a class="btn btn-ghost" href="contact.html#quote">Get a quote</a></div></div>
<div class="reveal card pad logo-card"><img src="{UP}{S['logo']}" alt="Detail Buddy logo" width="{S['logo_wh'][0]}" height="{S['logo_wh'][1]}" loading="lazy"></div>
</div></div></section>
<section class="sec alt"><div class="wrap">
<div class="head reveal"><div><p class="eyebrow">What we care about</p><h2>How we work</h2></div></div>
{feat_grid(why[:3], 'g3')}
</div></section>
<section class="sec"><div class="wrap narrow reveal">{other_biz_card(S).replace('class="xlink"', 'class="xlink light"')}</div></section>
{cta('Ready for a fresh start?', 'Call or send a few details. We will get back to you with a quote.', label='Get a quote')}''')

    # ---- contact
    mail_line = f'<a href="mailto:{EMAIL}">{EMAIL}</a>' if EMAIL else ''
    page('contact.html', 'Contact & Get a Quote | Detail Buddy Auto Detailing Myrtle Beach',
         f'Get an auto detailing quote in Myrtle Beach, SC. Call or text {PHONE_DISPLAY} or send the quote form.',
f'''{phero('Get your quote', 'Call, text or send the form. We will get back to you.', [('Home', 'index.html'), ('Contact', 'contact.html')], bg('hero'))}
<section class="sec" id="quote"><div class="wrap"><div class="split" style="align-items:start">
<div class="reveal"><h2>Let's talk</h2>
<div class="btnrow" style="margin-top:22px"><a class="btn btn-primary" href="tel:{PHONE_TEL}">{IC['phone']}Call {PHONE_DISPLAY}</a><a class="btn btn-ghost" href="sms:{PHONE_TEL}">{IC['sms']}Text us</a></div>
<ul class="checks" style="margin-top:28px">
<li>{IC['phone']}<span><b style="color:var(--navy)">Phone / text:</b> <a href="tel:{PHONE_TEL}">{PHONE_DISPLAY}</a></span></li>
{('<li>' + IC['msg'] + '<span><b style="color:var(--navy)">Email:</b> ' + mail_line + '</span></li>') if EMAIL else ''}
<li>{IC['pin']}<span><b style="color:var(--navy)">Area:</b> Horry County and nearby (Socastee based)</span></li>
<li>{IC['clock'] if 'clock' in IC else IC['pin']}<span><b style="color:var(--navy)">Hours:</b> {HOURS_HTML}</span></li>
</ul>
<h3 style="margin-top:32px">Helpful to include</h3>
<ul class="checks"><li>{IC['check']}<span>Year, make and model</span></li><li>{IC['check']}<span>What you would like done, or what is bothering you</span></li><li>{IC['check']}<span>A few photos, texted to {PHONE_DISPLAY}</span></li></ul></div>
<div class="reveal">{form()}</div>
</div></div></section>''')

    return P
