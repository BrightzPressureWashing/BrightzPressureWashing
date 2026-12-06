"""Home page at / where visitors choose Brightz (pressure washing) or Detail Buddy (auto detailing), plus the shared 404."""
from common import *
import pressure, detailing

S = SITES['home']
PW, DB = SITES['pw'], SITES['db']

HOME_NAV = [('Pressure Washing', 'pressure-washing/'), ('Auto Detailing', 'detailing/')]


def duo_header():
    def b(site, label, sub):
        w, h = site['icon_wh']
        return (f'<a class="brand" href="{site["folder"]}/" aria-label="{site["full"]}">'
                f'<img src="media/{site["icon"].split("/")[-1]}" alt="" width="{w}" height="{h}" style="height:{site["icon_h"]}px;width:auto">'
                f'<span class="bt"><b>{label}</b><small>{sub}</small></span></a>')
    return f'''<div class="bizbar"><div class="wrap"><span class="loc">{IC['pin']}Serving {CITY}</span><a class="tel" href="tel:{PHONE_TEL}">{PHONE_DISPLAY}</a></div></div>
<header class="hdr">
<div class="wrap">
<div class="duo">{b(PW, 'Brightz', 'Pressure Washing')}<span class="sep" aria-hidden="true"></span>{b(DB, 'Detail Buddy', 'Auto Care')}</div>
<div class="hdr-right">
<a class="btn btn-primary" href="tel:{PHONE_TEL}" aria-label="Call {PHONE_DISPLAY}">{IC['phone']}<span class="num">{PHONE_DISPLAY}</span></a>
</div>
</div>
</header>
'''


def duo_footer(sticky_href='#quote'):
    pw = ''.join(f'<li><a href="pressure-washing/{h}">{t}</a></li>' for t, h in pressure.SVC_LINKS)
    db = ''.join(f'<li><a href="detailing/{h}">{t}</a></li>' for t, h in detailing.SVC_LINKS)
    mail = f'<li><a href="mailto:{EMAIL}">{EMAIL}</a></li>' if EMAIL else ''
    sample = ' Design sample.' if DESIGN_SAMPLE else ''
    return f'''<footer class="ftr">
<div class="wrap">
<div class="cols">
<div>
<div class="duo on-dark"><a class="brand on-dark" href="pressure-washing/" aria-label="Brightz Pressure Washing"><img src="media/brightz-icon.webp" alt="" width="368" height="240" style="height:44px;width:auto"><span class="bt"><b>Brightz</b><small>Pressure Washing</small></span></a></div>
<div class="duo on-dark" style="margin-top:14px"><a class="brand on-dark" href="detailing/" aria-label="Detail Buddy Auto Care"><img src="media/detail-buddy-icon.webp" alt="" width="234" height="240" style="height:50px;width:auto"><span class="bt"><b>Detail Buddy</b><small>Auto Care</small></span></a></div>
</div>
<div><h3><a href="pressure-washing/">Pressure washing</a></h3><ul>{pw}</ul></div>
<div><h3><a href="detailing/">Auto detailing</a></h3><ul>{db}</ul></div>
<div><h3>Contact</h3><ul>
<li><a href="tel:{PHONE_TEL}">{PHONE_DISPLAY}</a></li>
<li><a href="sms:{PHONE_TEL}">Text us</a></li>
{mail}
<li>{CITY}</li>
</ul></div>
</div>
<div class="bottom"><span>&copy; Brightz &amp; Detail Buddy.{sample}</span></div>
</div>
</footer>
<div class="sticky" role="region" aria-label="Quick contact">
<a class="btn btn-primary" href="tel:{PHONE_TEL}">{IC['phone']}Call Now</a>
<a class="btn btn-white" href="{sticky_href}">Get a quote</a>
</div>
<script src="js/site.js?v=3" defer></script>
</body>
</html>
'''


def panel(kind):
    if kind == 'pw':
        site, cls = PW, 'pw'
        tag = 'Make it bright again.'
        blurb = 'Pressure washing for your home: driveways, patios, siding, fences and decks.'
        links = [(s['short'], f'pressure-washing/{s["slug"]}.html') for s in pressure.SERVICES]
        cta_label, folder, quote = 'Visit Brightz', 'pressure-washing/', 'pressure-washing/contact.html#quote'
        name = 'Brightz Pressure Washing'
        btn = 'btn-sun'
    else:
        site, cls = DB, 'db'
        tag = 'Professional auto care.'
        blurb = 'Auto detailing for your car, truck or SUV: interior, exterior and full detailing.'
        links = [(s['short'], f'detailing/{s["slug"]}.html') for s in detailing.SERVICES]
        cta_label, folder, quote = 'Visit Detail Buddy', 'detailing/', 'detailing/contact.html#quote'
        name = 'Detail Buddy Auto Care'
        btn = 'btn-sun'
    lw, lh = site['logo_wh']
    label = 'For your home' if cls == 'pw' else 'For your car'
    short = 'Pressure Washing' if cls == 'pw' else 'Auto Detailing'
    chips_ = ''.join(f'<li><a href="{h}">{t}</a></li>' for t, h in links)
    return f'''<article class="panel {cls} reveal" aria-labelledby="p-{cls}">
<div class="deco" aria-hidden="true"><span class="c1"></span><span class="c2"></span></div>
<div class="plogo" aria-hidden="true"><img src="{site['logo']}" alt="" width="{lw}" height="{lh}"{' fetchpriority="high"' if cls == 'pw' else ''}></div>
<div class="pbody">
<p class="plabel">{label}</p>
<h2 id="p-{cls}"><a class="pmain" href="{folder}"><span class="full">{name}</span><span class="short">{short}</span></a></h2>
<p class="ptag">{tag}</p>
<p class="blurb">{blurb}</p>
<ul class="pchips">{chips_}</ul>
</div>
<div class="pactions">
<a class="btn {btn} big" href="{folder}">{cta_label} {IC['arrow']}</a>
<a class="btn btn-ghost on-dark big" href="{quote}">Get a quote</a>
</div>
</article>'''


def build():
    P = {}
    steps = [('1', 'Pick what you need', 'Choose pressure washing for your home or detailing for your vehicle.'),
             ('2', 'Call, text or send the form', 'Tell us what you would like done and we will get back to you with a quote.'),
             ('3', 'Enjoy the results', 'Come home to a brighter house and a car that looks new again.')]
    pw_opts = ''.join(f'<option>{s["title"]}</option>' for s in pressure.SERVICES)
    db_opts = ''.join(f'<option>{s["title"]}</option>' for s in detailing.SERVICES)
    opts = (f'<optgroup label="Pressure washing (Brightz)">{pw_opts}</optgroup>'
            f'<optgroup label="Auto detailing (Detail Buddy)">{db_opts}</optgroup><option>Both</option><option>Not sure yet</option>')
    form = quote_form('Brightz / Detail Buddy', opts, vehicle='both', service_label='What do you need?')
    body = f'''<section class="hhero" aria-labelledby="home-h">
<div class="wrap">
<p class="eyebrow">{CITY}</p>
<h1 id="home-h">Clean home. Clean car.</h1>
<p class="lead">Pressure washing for your home, detailing for your car. Tap the one you need.</p>
</div>
<div class="panels">
{panel('pw')}
<div class="pdivider" role="separator" aria-hidden="true"><span>or</span></div>
{panel('db')}
</div>
</section>

<section class="sec" aria-labelledby="how-h"><div class="wrap">
<div class="head reveal"><div><p class="eyebrow">How it works</p><h2 id="how-h">Three simple steps</h2></div></div>
{steps_grid(steps)}
</div></section>

<section class="sec dark" id="area" aria-labelledby="area-h"><div class="wrap">
<div class="head reveal" style="margin-bottom:28px"><div><p class="eyebrow">Service area</p><h2 id="area-h">Serving Myrtle Beach and nearby areas</h2></div></div>
<div class="chips reveal">{chips(AREAS, ' style="color:var(--navy)"')}</div>
</div></section>

<section class="sec alt" id="quote" aria-labelledby="quote-h"><div class="wrap">
<div class="split" style="align-items:start">
<div class="reveal"><p class="eyebrow">Get a quote</p><h2 id="quote-h">Tell us what you need</h2>
<p class="lead">Send a few details and we will get back to you. Prefer to talk? Call or text anytime.</p>
<div class="btnrow" style="margin-top:22px"><a class="btn btn-primary" href="tel:{PHONE_TEL}">{IC['phone']}{PHONE_DISPLAY}</a><a class="btn btn-ghost" href="sms:{PHONE_TEL}">{IC['sms']}Text us</a></div></div>
<div class="reveal">{form}</div>
</div></div></section>
'''
    schema = [business_schema(PW), business_schema(DB, 'AutomotiveBusiness')]
    P['index.html'] = (head(S, 'Brightz & Detail Buddy | Pressure Washing & Auto Detailing in Myrtle Beach, SC',
                            f'Pressure washing with Brightz and auto detailing with Detail Buddy in Myrtle Beach, SC. Call or text {PHONE_DISPLAY} for a quote.',
                            'index.html', schema)
                       + duo_header() + '<main id="main">\n' + body + '</main>\n' + duo_footer())

    # 404 for the whole domain (base href makes it work from any depth)
    nf = head(S, 'Page not found | Brightz & Detail Buddy', 'Page not found.', '404.html', None, noindex=True)
    nf = nf.replace('<link rel="stylesheet"', '<base href="/">\n<link rel="stylesheet"', 1)
    nf += duo_header() + f'''<main id="main"><section class="sec"><div class="wrap narrow" style="text-align:center">
<p class="eyebrow">404</p><h1 style="font-size:clamp(36px,6vw,60px);font-weight:800">That page got washed away.</h1>
<p class="lead" style="margin:16px auto 28px">Head back home, or jump straight to the service you need.</p>
<div class="btnrow" style="justify-content:center"><a class="btn btn-primary" href="/">Back to home</a><a class="btn btn-ghost" href="/pressure-washing/">Pressure washing</a><a class="btn btn-ghost" href="/detailing/">Auto detailing</a></div>
</div></section></main>''' + duo_footer('tel:' + PHONE_TEL)
    P['404.html'] = nf
    return P
