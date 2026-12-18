#!/usr/bin/env python3
"""Brittania Electric demo generator."""
import json, os, html
OUT = os.path.dirname(os.path.abspath(__file__))
BASE = "https://rgwebd.github.io/brittania-electric/"
CID = "1602433358851821785"
GMAP = f"https://www.google.com/maps?cid={CID}"
PHONE = "(239) 387-1524"
TEL = "tel:+12393871524"
EMAIL = "info@brittaniaelectric.com"

PHOTOS = {
 "meter-pedestal-van": "Meter pedestal and service equipment on a job site, with a Brittania Electric van parked behind",
 "technician-trench": "Brittania Electric technician in a company shirt working on wiring in a trench beside an open meter panel",
 "panel-open": "Open electrical panel with breakers and neatly routed green, black and white conductors",
 "meter-closeup": "Close-up of a meter and panel with colored conductors connected at an outdoor installation",
 "meter-panel-wired": "Meter and panel enclosure with breakers and coiled red, black and white wiring",
}
def img(name, alt=None, lazy=True, sizes="(max-width:860px) 92vw, 520px", cls=""):
    a = html.escape(alt or PHOTOS[name])
    return (f'<img class="{cls}" src="assets/img/{name}-800.webp" srcset="assets/img/{name}-800.webp 800w, assets/img/{name}-1600.webp 1125w" '
            f'sizes="{sizes}" alt="{a}"{" loading=\"lazy\" decoding=\"async\"" if lazy else " fetchpriority=\"high\""} width="1125" height="2000">')

BOLT = '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M13 2 4 14h6l-1 8 9-12h-6z"/></svg>'
G_ICON = '<svg width="22" height="22" viewBox="0 0 48 48" aria-hidden="true"><path fill="#EA4335" d="M24 9.5c3.5 0 6.6 1.2 9.1 3.6l6.8-6.8C35.8 2.4 30.3 0 24 0 14.6 0 6.5 5.4 2.6 13.2l7.9 6.2C12.4 13.6 17.7 9.5 24 9.5z"/><path fill="#4285F4" d="M46.5 24.5c0-1.6-.1-3.1-.4-4.5H24v9h12.7c-.6 3-2.3 5.5-4.8 7.2l7.7 6c4.5-4.2 6.9-10.3 6.9-17.7z"/><path fill="#FBBC05" d="M10.5 28.6A14.5 14.5 0 0 1 9.7 24c0-1.6.3-3.1.8-4.6l-7.9-6.2A24 24 0 0 0 0 24c0 3.9.9 7.5 2.6 10.8l7.9-6.2z"/><path fill="#34A853" d="M24 48c6.3 0 11.6-2.1 15.5-5.7l-7.7-6c-2.1 1.4-4.8 2.3-7.8 2.3-6.3 0-11.6-4.1-13.5-9.9l-7.9 6.2C6.5 42.6 14.6 48 24 48z"/></svg>'
ICONS = {
 "commercial": '<svg viewBox="0 0 64 64" aria-hidden="true"><path d="M10 56V14h26v42M36 26h18v30M6 56h52M17 22h5M26 22h5M17 31h5M26 31h5M17 40h5M26 40h5M42 34h6M42 43h6M21 56v-8h6v8"/></svg>',
 "ev": '<svg viewBox="0 0 64 64" aria-hidden="true"><rect x="12" y="8" width="26" height="48" rx="4"/><path d="M20 16h10v10H20zM38 22h8a4 4 0 0 1 4 4v18a4 4 0 0 0 8 0V26l-5-6M26 34l-5 8h6l-3 8 8-10h-6z"/></svg>',
 "emergency": '<svg viewBox="0 0 64 64" aria-hidden="true"><circle cx="32" cy="32" r="22"/><path d="M32 18v14l9 6M32 4v4M8 12l4 3M56 12l-4 3M35 30 27 40h8l-3 8"/></svg>',
 "generator": '<svg viewBox="0 0 64 64" aria-hidden="true"><rect x="8" y="20" width="48" height="30" rx="5"/><path d="M16 20v-6h32v6M8 50v6M56 50v6M16 30h12M16 38h8M40 26l-6 10h6l-4 9 9-12h-6z"/></svg>',
 "home": '<svg viewBox="0 0 64 64" aria-hidden="true"><path d="M8 30 32 10l24 20M14 26v30h36V26M27 56V40h10v16M36 28l-6 9h6l-3 8"/></svg>',
 "pool": '<svg viewBox="0 0 64 64" aria-hidden="true"><path d="M6 44c5 0 5 4 10 4s5-4 10-4 5 4 10 4 5-4 10-4 5 4 10 4M6 54c5 0 5 4 10 4s5-4 10-4 5 4 10 4 5-4 10-4 5 4 10 4M20 40V14a6 6 0 0 1 12 0M40 40V14a6 6 0 0 1 12 0M20 22h12M20 32h12"/></svg>',
 "panel": '<svg viewBox="0 0 64 64" aria-hidden="true"><rect x="14" y="6" width="36" height="52" rx="3"/><path d="M22 16h8v8h-8zM34 16h8v8h-8zM22 28h8v8h-8zM34 28h8v8h-8zM22 40h8v8h-8zM34 40h8v8h-8z"/></svg>',
 "light": '<svg viewBox="0 0 64 64" aria-hidden="true"><path d="M32 6v6M14 14l4 4M50 14l-4 4M8 32h6M50 32h6M22 40a12 12 0 1 1 20 0c-2 2-3 4-3 7H25c0-3-1-5-3-7zM26 52h12M28 57h8"/></svg>',
 "inspect": '<svg viewBox="0 0 64 64" aria-hidden="true"><rect x="14" y="8" width="36" height="50" rx="3"/><path d="M24 6h16v8H24zM22 26l4 4 8-8M22 40l4 4 8-8M38 28h6M38 42h6"/></svg>',
}

NAV = [("index.html","Home"),("services.html","Services"),("gallery.html","Gallery"),("about.html","About"),("reviews.html","Reviews"),("faq.html","FAQ"),("contact.html","Contact")]

def btn(label, href, kind="volt", extra=""):
    return f'<a class="btn btn-{kind}" href="{href}" {extra}><span class="sw" aria-hidden="true"></span>{label}</a>'

def kicker(text):
    return f'<span class="kicker">{BOLT}{text}</span>'

def panel_prop(icon="commercial"):
    return f'<div class="panel-frame"><div class="panel-label"><span>PANEL DIRECTORY</span><span>Brittania Electric</span></div><div class="slides prop-plate"><div class="prop-logo"><img src="assets/img/logo.png" alt="Brittania Electric logo" width="500" height="175"></div><div class="prop-icon">{ICONS[icon]}</div><div class="prop-leds" aria-hidden="true"><i></i><i></i><i></i><i></i><i></i><i></i></div></div></div>'

def slides(names, label="PANEL DIRECTORY"):
    s = "".join(f'<div class="slide{" on" if i==0 else ""}">{img(n, lazy=(i!=0))}</div>' for i,n in enumerate(names))
    d = "".join(f'<i class="{"on" if i==0 else ""}"></i>' for i in range(len(names)))
    return f'''<div class="panel-frame"><div class="panel-label"><span>{label}</span><span>Brittania Electric</span></div>
<div class="slides" aria-roledescription="carousel" aria-label="Recent work photos">{s}
<button class="sl-btn prev" aria-label="Previous photo">&#8249;</button><button class="sl-btn next" aria-label="Next photo">&#8250;</button>
<div class="sl-dots" aria-hidden="true">{d}</div></div></div>'''

EDGE = '''<div class="hero-edge" aria-hidden="true"><svg viewBox="0 0 1440 90" preserveAspectRatio="none"><path d="M0 50 L560 50 L600 18 L640 74 L680 50 L1440 50 L1440 90 L0 90 Z" fill="#ffc928" opacity=".9"/><path d="M0 58 L570 58 L606 30 L642 80 L676 58 L1440 58 L1440 90 L0 90 Z" fill="#f3f6fc"/><polyline class="bolt-line" points="0,50 560,50 600,18 640,74 680,50 1440,50" fill="none" stroke="#071634" stroke-width="3"/></svg></div>'''

def head(page, title, desc, ld, depth_css="assets/"):
    canon = BASE + ("" if page=="index.html" else page)
    og = BASE + "assets/img/meter-pedestal-van-800.webp"
    lds = "\n".join(f'<script type="application/ld+json">{json.dumps(x, ensure_ascii=False)}</script>' for x in ld)
    return f'''<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<meta name="robots" content="noindex,nofollow">
<title>{html.escape(title)}</title>
<meta name="description" content="{html.escape(desc)}">
<link rel="canonical" href="{canon}">
<meta property="og:type" content="website">
<meta property="og:title" content="{html.escape(title)}">
<meta property="og:description" content="{html.escape(desc)}">
<meta property="og:url" content="{canon}">
<meta property="og:image" content="{og}">
<meta property="og:site_name" content="Brittania Electric">
<meta name="twitter:card" content="summary_large_image">
<link rel="icon" href="assets/img/logo.png">
<link rel="preload" href="assets/fonts/anton.woff2" as="font" type="font/woff2" crossorigin>
<link rel="preload" href="assets/fonts/barlow.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="assets/base.css">
{lds}
</head>
<body>
<a class="skip" href="#main">Skip to content</a>
<div id="intro" aria-hidden="true"><div class="intro-flash"></div><div class="intro-panel"><div class="breaker"><span></span></div><div class="intro-logo"><img src="assets/img/logo.png" alt="" width="500" height="175"></div></div></div>
<div id="progress" aria-hidden="true"></div>
'''

def header(page):
    links = "".join(f'<a href="{h}"{" aria-current=\"page\"" if h==page else ""}>{t}</a>' for h,t in NAV)
    mlinks = "".join(f'<a href="{h}">{t}</a>' for h,t in NAV)
    return f'''<header class="hdr"><div class="wrap">
<a class="brand" href="index.html" aria-label="Brittania Electric home"><img src="assets/img/logo.png" alt="Brittania Electric logo" width="500" height="175"></a>
<nav class="nav" aria-label="Main">{links}{btn("Call " + PHONE, TEL, "volt")}</nav>
<button class="burger" aria-label="Open menu" aria-expanded="false" aria-controls="mmenu"><i></i><i></i><i></i></button>
</div></header>
<div class="mmenu" id="mmenu" aria-label="Mobile menu">{mlinks}{btn("Call " + PHONE, TEL, "volt")}</div>
'''

def cta(word="POWER"):
    return f'''<section class="cta"><div class="big" aria-hidden="true">{word}</div><div class="wrap">
<div class="live"><span class="dot" aria-hidden="true"></span><span data-live>24/7 emergency availability</span></div>
<h2 class="rv">Ready to get your <span class="acc">power</span> sorted?</h2>
<p class="rv" style="--d:.1s;max-width:640px;margin:0 auto 10px">Call or text Brittania Electric for a free estimate within 24 hours. Electrical emergencies don't wait for business hours, and neither do we.</p>
<div class="hero-cta rv" style="--d:.2s">{btn("Call " + PHONE, TEL, "volt")}{btn("Request an estimate", "contact.html", "ghost")}</div>
</div></section>'''

def footer():
    pages = "".join(f'<li><a href="{h}">{t}</a></li>' for h,t in NAV)
    return f'''<footer><div class="ftr-conduit" aria-hidden="true"></div><div class="wrap"><div class="fgrid">
<div><a class="flogo" href="index.html"><img src="assets/img/logo.png" alt="Brittania Electric logo" width="500" height="175" loading="lazy"></a>
<p>Commercial and residential electrical services, EV charging and generator backup for Fort Myers and Southwest Florida. Serving the area since 1992.</p>
<p><a href="{GMAP}" target="_blank" rel="noopener">View our Google Business Profile</a></p></div>
<div><h3>Pages</h3><ul>{pages}</ul></div>
<div><h3>Contact</h3><ul>
<li><a href="{TEL}">{PHONE}</a></li>
<li><a href="mailto:{EMAIL}">{EMAIL}</a></li>
<li>1840 Boy Scout Dr # B<br>Fort Myers, FL 33907</li>
<li>24/7 emergency availability</li>
<li>Office: Mon&ndash;Thu 8am&ndash;4:30pm, Fri 8am&ndash;4pm</li>
<li>FL License #EC13016430</li>
</ul></div>
</div>
<div class="fbot"><span>&copy; 2026 Brittania Electric. Design preview by RGWebD.</span><a href="{GMAP}" target="_blank" rel="noopener">Find us on Google</a></div>
</div></footer>
<div id="pv"><button aria-label="Dismiss preview label">&times;</button><span>Design preview by RGWebD</span></div>
<div id="callbar">{btn("Call " + PHONE, TEL, "volt")}{btn("Estimate", "contact.html", "blue")}</div>
<script src="assets/effects.js" defer></script>
</body>
</html>'''

def crumbs(name):
    return f'<nav class="crumbs" aria-label="Breadcrumb"><a href="index.html">Home</a> / <span aria-current="page">{name}</span></nav>'

def crumb_ld(name, page):
    return {"@context":"https://schema.org","@type":"BreadcrumbList","itemListElement":[
        {"@type":"ListItem","position":1,"name":"Home","item":BASE},
        {"@type":"ListItem","position":2,"name":name,"item":BASE+page}]}

REVIEWS = [
 ("Frankie Alvarez","Amazing company, talked to John who was the PM of our project and he solved all of our questions immediately. Great quality electricians!"),
 ("Dan Millard","Steve did a great job checking my Generator an connections to the house. Very friendly and knowledgeable."),
 ("Darrick Hatch","Thanks John Rieselmann! I hired them to do some heavy lifting electrical, and they did a FANTASTIC job. Highly recommend."),
 ("Rod Morris","A very professional business."),
]
def review_tags(start=0):
    out = ""
    for i,(n,q) in enumerate(REVIEWS):
        out += f'''<article class="tag rv" style="--d:{i*0.1}s"><span class="g">{G_ICON}</span><div class="stars" aria-label="5 stars">&#9733;&#9733;&#9733;&#9733;&#9733;</div><q>{html.escape(q)}</q><span class="who">{html.escape(n)} &middot; Google review</span></article>'''
    return f'<div class="rev-grid">{out}</div>'

def rating_badge():
    return f'<a class="g-badge" href="{GMAP}" target="_blank" rel="noopener">{G_ICON}<span>5.0 &middot; 4 Google reviews</span></a>'

BUSINESS_LD = {
 "@context":"https://schema.org","@type":"Electrician","@id":BASE+"#business",
 "name":"Brittania Electric","url":BASE,"telephone":"+1-239-387-1524","email":EMAIL,
 "image":BASE+"assets/img/meter-pedestal-van-800.webp","logo":BASE+"assets/img/logo.png",
 "foundingDate":"1992",
 "address":{"@type":"PostalAddress","streetAddress":"1840 Boy Scout Dr # B","addressLocality":"Fort Myers","addressRegion":"FL","postalCode":"33907","addressCountry":"US"},
 "areaServed":["Fort Myers","Cape Coral","Bonita Springs","Estero","Naples","Punta Gorda","Sanibel","Lee County","Charlotte County","Collier County","Southwest Florida"],
 "aggregateRating":{"@type":"AggregateRating","ratingValue":"5.0","reviewCount":"4"},
 "review":[{"@type":"Review","author":{"@type":"Person","name":n},"reviewRating":{"@type":"Rating","ratingValue":"5"},"reviewBody":q} for n,q in REVIEWS],
 "sameAs":[GMAP,"https://www.linkedin.com/company/brittania-electric-swfl","https://www.instagram.com/brittaniaelectric"],
 "openingHoursSpecification":[{"@type":"OpeningHoursSpecification","dayOfWeek":["Monday","Tuesday","Wednesday","Thursday","Friday","Saturday","Sunday"],"opens":"00:00","closes":"23:59"}]
}

MARQUEE_WORDS = [("Commercial","c"),("Residential","s"),("EV Charging","c"),("Generators","s"),("24/7 Emergency","c"),("Panel Upgrades","s"),("Pool &amp; Spa","c"),("Since 1992","s")]
def marquee():
    seq = ""
    for w,k in MARQUEE_WORDS:
        seq += f'<span class="{k}">{w}</span>{BOLT}'
    return f'<div class="marquee" aria-hidden="true"><div class="mq-track">{seq}{seq}</div></div>'

def hero_home():
    return f'''<section class="hero"><canvas aria-hidden="true"></canvas><div class="wrap hero-grid">
<div>
{kicker("Electricians &middot; Fort Myers, FL")}
<h1><span class="line"><span>Powering</span></span><span class="line"><span>Southwest</span></span><span class="line"><span>Florida, <span class="acc">safely</span></span></span></h1>
<p class="lead">Commercial and residential electrical work, EV charging and generator backup from a locally, veteran- and woman-owned team serving Southwest Florida since 1992.</p>
<div class="hero-cta">{btn("Call " + PHONE, TEL, "ghost")}{btn("Build your estimate", "contact.html#builder", "volt")}</div>
<a class="stamp" href="{GMAP}" target="_blank" rel="noopener"><span class="rate">5.0</span><span><span class="stars" aria-hidden="true">&#9733;&#9733;&#9733;&#9733;&#9733;</span><small>4 Google reviews</small><q>Great quality electricians!</q></span></a>
</div>
<div>{slides(["meter-pedestal-van","meter-panel-wired"])}</div>
</div>{EDGE}</section>'''

def inner_hero(kick, h1, lead, photo_set, crumb):
    return f'''<section class="hero inner"><canvas aria-hidden="true"></canvas><div class="wrap hero-grid">
<div>{crumbs(crumb)}{kicker(kick)}<h1>{h1}</h1><p class="lead">{lead}</p>
<div class="hero-cta">{btn("Call " + PHONE, TEL, "ghost")}{btn("Free estimate", "contact.html", "volt")}</div></div>
<div>{photo_set if isinstance(photo_set,str) else slides(photo_set)}</div>
</div>{EDGE}</section>'''

def steps():
    items = [("Call or text","Reach out any time. Emergency calls are welcome 24/7."),
             ("Free estimate","We schedule a free, no-pressure estimate within 24 hours."),
             ("The work","Honest recommendations and quality work, on time and on budget."),
             ("Warranty","Every job is backed by our 1-year workmanship warranty.")]
    s = "".join(f'<div class="step rv" style="--d:{i*0.12}s"><div class="node">{i+1}</div><h3>{t}</h3><p>{d}</p></div>' for i,(t,d) in enumerate(items))
    return f'<div class="steps"><div class="trace" aria-hidden="true"><i></i></div>{s}</div>'

def stats():
    data = [("1992","0","","","Serving SWFL since"),("30","0","","+","Years of experience"),("5.0","1","","","Google rating"),("24/7","0","","","Emergency availability")]
    out = ""
    for i,(v,dec,pre,suf,lbl) in enumerate(data):
        if v=="24/7":
            lcd = '<div class="lcd">24/7</div>'
        else:
            num = v.replace("+","")
            lcd = f'<div class="lcd" data-count="{num}" data-dec="{dec}" data-suffix="{suf}">{v}</div>'
        out += f'<div class="meter rv" style="--d:{i*0.1}s">{lcd}<div class="lbl">{lbl}</div></div>'
    return f'<div class="stats">{out}</div>'

SERVICES_HOME = [
 ("Commercial Electrical","Offices, industrial spaces, maintenance, tenant buildouts and new construction, handled by an OSHA-certified team.","commercial",None),
 ("Residential Electrical","Repairs, troubleshooting, panel upgrades, rewiring, lighting and smart home wiring, with honest advice.","home",None),
 ("Generators &amp; Power Backup","Whole-house generator installation, maintenance, troubleshooting and surge protection for storm season.","generator",None),
 ("EV Charging Solutions","Home EV charger installation and the panel upgrades that keep charging safe and reliable.","ev",None),
 ("Emergency &amp; Storm Repairs","24-hour emergency service and post-hurricane electrical repairs when the power goes out.","emergency",None),
 ("Spa, Pool &amp; Outdoor","Pool pumps, outdoor lighting, outdoor kitchens and weatherproof outlets, built for Florida weather.","pool",None),
]
def service_slots():
    out = ""
    for i,(t,d,ic,ph) in enumerate(SERVICES_HOME):
        media = f'<div class="ph">{img(ph, sizes="(max-width:520px) 92vw, 380px")}</div>' if ph else f'<div class="ph icon">{ICONS[ic]}</div>'
        out += f'''<article class="slot rv" style="--d:{(i%3)*0.1}s"><span class="num">CKT {i*2+1:02d}</span>{media}<div class="bd"><h3>{t}</h3><p>{d}</p><a class="more" href="services.html">See services</a></div></article>'''
    return f'<div class="svc-grid">{out}</div>'

def builder_block():
    opts = ["Commercial electrical","Residential repair","Panel or service upgrade","Generator installation","Generator maintenance","EV charger","Emergency service","Pool, spa &amp; outdoor","Lighting upgrade","Safety inspection"]
    c = "".join(f'<button type="button" class="circ" aria-pressed="false" data-name="{html.unescape(o)}"><span class="tog" aria-hidden="true"></span><span>{o}</span><small>{i*2+1:02d}</small></button>' for i,o in enumerate(opts))
    return f'''<section class="dark2" id="builder"><div class="wrap">
<div class="sec-head rv">{kicker("Panel builder")}<h2>Flip on what <span class="acc">you need</span></h2><p>Switch on the circuits that match your project. We'll turn your picks into a ready-to-send estimate request.</p></div>
<div class="builder rv" id="builder"><div class="circuits" role="group" aria-label="Choose services">{c}</div>
<div class="ticket"><h3>Your estimate request</h3><ul id="picked" aria-live="polite"></ul>
<label for="pbName">Your name</label><input id="pbName" autocomplete="name">
<label for="pbNote">Anything we should know?</label><textarea id="pbNote" rows="3"></textarea>
<a class="btn btn-volt" id="sendReq" href="mailto:{EMAIL}"><span class="sw" aria-hidden="true"></span>Email this request</a>
<p class="hint">Opens your email app with the request filled in. Prefer to talk? <a href="{TEL}">Call {PHONE}</a>.</p></div></div>
</div></section>'''

def write(name, content):
    with open(os.path.join(OUT, name), "w") as f:
        f.write(content)

# ---------------- HOME ----------------
def page_home():
    ld = [BUSINESS_LD]
    h = head("index.html","Brittania Electric | Electricians in Fort Myers & Southwest Florida","Commercial and residential electrical services, EV charging and generator backup in Fort Myers and Southwest Florida. Serving the area since 1992.", ld)
    h += header("index.html")
    h += '<main id="main">' + hero_home() + marquee()
    h += f'''<section class="paper"><div class="wrap"><div class="story">
<div class="collage rv l"><div class="pol a">{img("technician-trench", sizes="(max-width:860px) 60vw, 340px")}</div><div class="pol b">{img("meter-closeup", sizes="(max-width:860px) 50vw, 300px")}</div><div class="pol c">{img("panel-open", sizes="(max-width:860px) 50vw, 280px")}</div></div>
<div class="rv r">{kicker("Your neighbors in Fort Myers")}<h2>Not just another <span class="acc">electrical</span> company</h2>
<p>Since 1992, Brittania Electric has lit homes and businesses across Southwest Florida. We're not here to push unnecessary upgrades. We focus on what you truly need, with honest advice and work that keeps your world running safely.</p>
<ul class="checks"><li>1-year workmanship warranty</li><li>Free estimates within 24 hours</li><li>OSHA-certified team</li><li>Veteran- and woman-owned</li></ul>
{btn("More about us", "about.html", "blue")}</div></div>
{stats()}</div></section>'''
    h += f'''<section class="tint"><div class="wrap"><div class="sec-head center rv">{kicker("Panel directory")}<h2>Every circuit, <span class="acc">covered</span></h2><p>From a flickering light to a full commercial rewire, our team has the skills to get the job done right.</p></div>{service_slots()}</div></section>'''
    h += f'''<section class="dark"><div class="wrap"><div class="sec-head rv">{kicker("How it works")}<h2>From first call to <span class="acc">switched on</span></h2></div>{steps()}</div></section>'''
    h += f'''<section class="blue"><div class="wrap"><div class="sec-head rv">{kicker("Reviews")}<h2>What our <span class="acc">customers</span> say</h2></div><div class="rev-top rv">{rating_badge()}</div>{review_tags()}
<div style="margin-top:36px" class="rv">{btn("Read all reviews", "reviews.html", "volt")}</div></div></section>'''
    h += cta("POWER") + "</main>" + footer()
    write("index.html", h)

# ---------------- SERVICES ----------------
FEATURES = [
 ("dark","Commercial", "Commercial <span class=\"acc\">electrical</span> services", "From small offices to large industrial complexes, we keep your business up and running and minimize downtime.",
  ["Commercial maintenance plans","Panel and service upgrades","New construction and tenant buildouts","Parking lot lighting"], "panel-open", "CKT 01"),
 ("paper","Residential", "Residential <span class=\"acc\">electrical</span> services", "We treat your home as if it were our own, from simple repairs to complete rewiring.",
  ["Repairs and troubleshooting","Panel upgrades and system upgrades","Rewiring for renovations, additions and appliances","Smart home wiring and automation"], "technician-trench", "CKT 03"),
 ("blue","Backup power", "Generators &amp; <span class=\"acc\">power backup</span>", "Stay powered when the grid goes down. We help you choose, install and maintain the right backup power solution.",
  ["Whole-house generator installation","Generator maintenance and troubleshooting","Backup generator emergency maintenance","Surge and power protection systems"], "meter-pedestal-van", "CKT 05"),
 ("tint","Electric vehicles", "EV <span class=\"acc\">charging</span> solutions", "Whether you're installing a home charging station or adding charging for customers, we stay current with the latest EV technology.",
  ["EV charger installation","Panel upgrades for EV charging"], "meter-closeup", "CKT 07"),
 ("dark2","Any hour", "Emergency &amp; <span class=\"acc\">storm</span> repairs", "Electrical emergencies don't wait for business hours, and neither do we. We offer 24-hour service for urgent electrical needs.",
  ["24-hour emergency service","Post-hurricane damage electrical repairs","Code corrections and permit resolution"], "meter-panel-wired", "CKT 09"),
 ("paper","Outdoor living", "Spa, pool &amp; <span class=\"acc\">outdoor</span> electrical", "Outdoor electrical work in Southwest Florida's climate takes know-how, from pool pumps to outdoor kitchens.",
  ["Pool pump and lighting wiring","Outdoor kitchens and entertainment systems","Outdoor lighting design","Weatherproof outlets and outdoor safety inspections"], None, "CKT 11"),
]
def page_services():
    ld = [BUSINESS_LD, crumb_ld("Services","services.html"), {"@context":"https://schema.org","@type":"OfferCatalog","name":"Electrical services","itemListElement":[{"@type":"Offer","itemOffered":{"@type":"Service","name":html.unescape(f[1])}} for f in FEATURES]}]
    h = head("services.html","Electrical Services in Fort Myers | Brittania Electric","Commercial, residential, generator, EV charger, emergency and pool electrical services in Fort Myers and Southwest Florida.", ld)
    h += header("services.html")
    h += '<main id="main">' + inner_hero("Services", 'Electrical <span class="acc">services</span>', "Commercial and residential electrical, EV charging, generators and outdoor electrical work, backed by a 1-year workmanship warranty.", panel_prop("panel"), "Services")
    for i,(bg,kick,title,lead,items,ph,plate) in enumerate(FEATURES):
        flip = " flip" if i % 2 else ""
        if ph:
            pic = f'<div class="pic rv {"r" if i%2 else "l"}"><div class="frame">{img(ph)}</div><span class="plate">{plate}</span></div>'
        else:
            pic = f'<div class="pic icon rv {"r" if i%2 else "l"}"><div class="frame">{ICONS["pool"]}</div><span class="plate">{plate}</span></div>'
        lis = "".join(f"<li>{x}</li>" for x in items)
        b = btn("Call " + PHONE, TEL, "volt") + (btn("Plan your project", "contact.html#builder", "blue") if bg in ("paper","tint") else btn("Plan your project", "contact.html#builder", "ghost"))
        h += f'''<section class="{bg} feat{flip}"><div class="wrap"><div class="row">{pic}<div class="rv {"l" if i%2 else "r"}">{kicker(kick)}<h2>{title}</h2><p>{lead}</p><ul>{lis}</ul><div class="btns">{b}</div></div></div></div></section>'''
    h += cta("SERVICE") + "</main>" + footer()
    write("services.html", h)

# ---------------- GALLERY ----------------
def page_gallery():
    ld = [BUSINESS_LD, crumb_ld("Gallery","gallery.html")]
    h = head("gallery.html","Project Gallery | Brittania Electric","Photos of electrical service work by Brittania Electric in Southwest Florida: meter and panel installations and service upgrades.", ld)
    h += header("gallery.html")
    h += '<main id="main">' + inner_hero("Gallery", 'Our <span class="acc">work</span>', "A look at recent service and meter work by the Brittania Electric team.", panel_prop("inspect"), "Gallery")
    names = ["meter-pedestal-van","technician-trench","panel-open","meter-closeup","meter-panel-wired"]
    tiles = "".join(f'<button type="button" class="rv" style="--d:{i*0.08}s" aria-label="Open photo: {html.escape(PHOTOS[n])}">{img(n, sizes="(max-width:520px) 92vw, (max-width:860px) 46vw, 380px").replace("<img ", "<img data-full=\"assets/img/"+n+"-1600.webp\" ")}</button>' for i,n in enumerate(names))
    h += f'''<section class="paper"><div class="wrap"><div class="sec-head center rv">{kicker("On the job")}<h2>Service panels, <span class="acc">done right</span></h2><p>Tap any photo to see it larger.</p></div><div class="gal">{tiles}</div></div></section>'''
    h += f'''<section class="blue feat"><div class="wrap"><div class="row"><div class="rv l">{kicker("Community")}<h2>Helping power the <span class="acc">comeback</span></h2><p>Brittania Electric is proud to be part of the Fort Myers Beach Pier reconstruction project, helping rebuild an iconic part of our community after Hurricane Ian.</p>{btn("See our services", "services.html", "volt")}</div>
<div class="pic icon rv r"><div class="frame">{ICONS["commercial"]}</div><span class="plate">Fort Myers Beach</span></div></div></div></section>'''
    h += cta("GALLERY") + "</main>" + footer()
    write("gallery.html", h)

# ---------------- ABOUT ----------------
def page_about():
    ld = [BUSINESS_LD, crumb_ld("About","about.html")]
    h = head("about.html","About Brittania Electric | Fort Myers Electricians Since 1992","Brittania Electric is a locally, veteran- and woman-owned electrical contractor based in Fort Myers, serving Southwest Florida since 1992.", ld)
    h += header("about.html")
    h += '<main id="main">' + inner_hero("About us", 'Neighbors you can <span class="acc">count on</span>', "Based in Fort Myers, Brittania Electric has served Southwest Florida since 1992.", panel_prop("home"), "About")
    h += f'''<section class="paper feat"><div class="wrap"><div class="row"><div class="pic rv l"><div class="frame">{img("meter-pedestal-van")}</div><span class="plate">Est. 1992</span></div>
<div class="rv r">{kicker("Our story")}<h2>Honest work, <span class="acc">since 1992</span></h2><p>Brittania Electric isn't just another electrical company. We're your neighbors, your friends, and your go-to electrical experts in Southwest Florida.</p>
<p>We're not here to push unnecessary upgrades or services. We focus on what you truly need, offering free estimates within 24 hours and backing our work with a 1-year workmanship warranty.</p>
<ul class="checks"><li>Locally owned</li><li>Veteran-owned</li><li>Woman-owned</li><li>OSHA-certified</li></ul>{btn("See our services", "services.html", "volt")}</div></div></div></section>'''
    h += f'''<section class="dark"><div class="wrap"><div class="sec-head center rv">{kicker("By the numbers")}<h2>Built on <span class="acc">experience</span></h2></div>{stats()}</div></section>'''
    h += f'''<section class="tint feat flip"><div class="wrap"><div class="row"><div class="pic rv r"><div class="frame">{img("panel-open")}</div><span class="plate">Good to know</span></div>
<div class="rv l">{kicker("Details")}<h2>Good to <span class="acc">know</span></h2>
<ul><li>Florida License #EC13016430</li><li>English and Spanish spoken</li><li>Visa, MasterCard, Discover and American Express accepted</li><li>Serving Lee, Charlotte and Collier counties</li></ul>
{btn("Contact us", "contact.html", "blue")}</div></div></div></section>'''
    h += cta("TRUST") + "</main>" + footer()
    write("about.html", h)

# ---------------- REVIEWS ----------------
def page_reviews():
    ld = [BUSINESS_LD, crumb_ld("Reviews","reviews.html")]
    h = head("reviews.html","Reviews | Brittania Electric, Fort Myers","Read Google reviews for Brittania Electric, rated 5.0 from 4 reviews.", ld)
    h += header("reviews.html")
    h += '<main id="main">' + inner_hero("Reviews", 'Rated <span class="acc">5.0</span> on Google', "Here's what customers say about working with our team.", panel_prop("light"), "Reviews")
    h += f'''<section class="blue"><div class="wrap"><div class="sec-head rv">{kicker("Google reviews")}<h2>Inspection <span class="acc">passed</span></h2></div><div class="rev-top rv">{rating_badge()}{btn("Leave a review", GMAP, "volt", 'target="_blank" rel="noopener"')}</div>{review_tags()}</div></section>'''
    h += f'''<section class="paper feat"><div class="wrap"><div class="row"><div class="pic rv l"><div class="frame">{img("meter-panel-wired")}</div><span class="plate">Thank you</span></div>
<div class="rv r">{kicker("Your feedback")}<h2>Worked with <span class="acc">us?</span></h2><p>We take pride in our electrical work. If we've helped you, we'd be grateful if you shared your thoughts on Google.</p>{btn("Review us on Google", GMAP, "blue", 'target="_blank" rel="noopener"')}</div></div></div></section>'''
    h += cta("REVIEWS") + "</main>" + footer()
    write("reviews.html", h)

# ---------------- FAQ ----------------
FAQS = [
 ("How long have you been serving Southwest Florida?","Our company has been serving the Fort Myers and Southwest Florida area for over 30 years, building a reputation for high-quality, honest electrical work."),
 ("What makes you different from other electricians?","Our team focuses on fair and honest pricing without gimmicks or hidden fees and is known for completing jobs on time and on budget with quality craftsmanship."),
 ("Do you provide 24-hour emergency electrical service?","Yes. We offer 24-hour service for urgent electrical needs."),
 ("What types of residential electrical services do you offer?","We provide wiring, remodel work, repairs, rewiring, installations, troubleshooting, and service upgrades for homeowners."),
 ("Do you handle commercial electrical projects as well?","Yes. Our commercial team handles installation, repairs, maintenance, parking lot lighting, and large-scale electrical work for commercial buildings and service companies."),
 ("Do you work on new construction projects?","Yes. Our electricians are trusted by contractors for new construction and renovation projects, known for handling complex jobs efficiently."),
 ("What areas do you serve?","We serve Fort Myers and the surrounding Southwest Florida area, including Lee, Charlotte, and Collier counties."),
 ("What are your hours?","We offer 24/7 emergency availability. Office hours are Monday to Thursday 8am to 4:30pm and Friday 8am to 4pm, closed Saturday and Sunday."),
]
def page_faq():
    ld = [BUSINESS_LD, crumb_ld("FAQ","faq.html"), {"@context":"https://schema.org","@type":"FAQPage","mainEntity":[{"@type":"Question","name":q,"acceptedAnswer":{"@type":"Answer","text":a}} for q,a in FAQS]}]
    h = head("faq.html","FAQ | Brittania Electric, Fort Myers Electricians","Answers to common questions about Brittania Electric's residential, commercial, emergency and generator services in Southwest Florida.", ld)
    h += header("faq.html")
    h += '<main id="main">' + inner_hero("FAQ", 'Questions? <span class="acc">Answered</span>', "Have an electrical-related question? Here are answers to the ones we hear most.", panel_prop("inspect"), "FAQ")
    items = "".join(f'<details class="rv" style="--d:{i*0.05}s"{" open" if i==0 else ""}><summary>{html.escape(q)}</summary><p>{html.escape(a)}</p></details>' for i,(q,a) in enumerate(FAQS))
    h += f'''<section class="tint"><div class="wrap"><div class="sec-head center rv">{kicker("Breaker by breaker")}<h2>Common <span class="acc">questions</span></h2></div><div class="faq">{items}</div></div></section>'''
    h += f'''<section class="dark feat flip"><div class="wrap"><div class="row"><div class="pic rv r"><div class="frame">{img("meter-closeup")}</div><span class="plate">Ask us</span></div>
<div class="rv l">{kicker("Still wondering?")}<h2>Talk to a <span class="acc">real</span> electrician</h2><p>Call or text {PHONE} and tell us what's going on. We'll schedule a free estimate within 24 hours.</p>{btn("Call " + PHONE, TEL, "volt")}</div></div></div></section>'''
    h += cta("ASK US") + "</main>" + footer()
    write("faq.html", h)

# ---------------- CONTACT ----------------
def page_contact():
    ld = [BUSINESS_LD, crumb_ld("Contact","contact.html")]
    h = head("contact.html","Contact Brittania Electric | Fort Myers, FL","Call or text Brittania Electric at (239) 387-1524 for electrical service in Fort Myers and Southwest Florida. 24/7 emergency availability.", ld)
    h += header("contact.html")
    h += '<main id="main">' + inner_hero("Contact", 'Let\'s get you <span class="acc">powered</span>', "Call or text us, or send an estimate request. Free estimates within 24 hours.", panel_prop("emergency"), "Contact")
    opts = "".join(f"<option>{html.unescape(o)}</option>" for o in ["Commercial electrical","Residential repair","Panel or service upgrade","Generator","EV charger","Emergency service","Pool, spa &amp; outdoor","Other"])
    h += f'''<section class="paper"><div class="wrap"><div class="cgrid">
<div class="card rv l"><h3>Contact details</h3><ul class="info-list">
<li><b>Call/Text</b><span><a href="{TEL}">{PHONE}</a></span></li>
<li><b>Alt. phone</b><span><a href="tel:+12392771881">(239) 277-1881</a></span></li>
<li><b>Email</b><span><a href="mailto:{EMAIL}">{EMAIL}</a><br><a href="mailto:service@brittaniaelectric.com">service@brittaniaelectric.com</a></span></li>
<li><b>Address</b><span>1840 Boy Scout Dr # B, Fort Myers, FL 33907</span></li>
<li><b>Hours</b><span>24/7 emergency availability<br>Office: Mon&ndash;Thu 8am&ndash;4:30pm, Fri 8am&ndash;4pm<br>Closed Saturday &amp; Sunday</span></li>
<li><b>Google</b><span><a href="{GMAP}" target="_blank" rel="noopener">View our Google Business Profile</a></span></li>
</ul><div class="hero-cta">{btn("Call " + PHONE, TEL, "volt")}</div></div>
<div class="card rv r"><h3>Request an estimate</h3>
<form id="cform" novalidate>
<div class="fld"><label for="cfName">Name</label><input id="cfName" autocomplete="name"></div>
<div class="fld"><label for="cfPhone">Phone</label><input id="cfPhone" type="tel" autocomplete="tel"></div>
<div class="fld"><label for="cfService">Service</label><select id="cfService"><option value="">Choose a service</option>{opts}</select></div>
<div class="fld"><label for="cfMsg">How can we help?</label><textarea id="cfMsg" rows="4"></textarea></div>
<button class="btn btn-blue" type="submit"><span class="sw" aria-hidden="true"></span>Email this request</button>
<p class="hint">This opens your email app with your request filled in, addressed to {EMAIL}.</p>
</form></div></div></div></section>'''
    h += builder_block()
    h += f'''<section class="tint"><div class="wrap"><div class="sec-head rv">{kicker("Find us")}<h2>Fort Myers &amp; <span class="acc">Southwest Florida</span></h2></div>
<div class="map rv"><iframe title="Map of Brittania Electric in Fort Myers" src="https://maps.google.com/maps?cid={CID}&output=embed" loading="lazy" referrerpolicy="no-referrer-when-downgrade"></iframe></div>
<div class="chips rv"><span>Fort Myers</span><span>Cape Coral</span><span>Bonita Springs</span><span>Estero</span><span>Naples</span><span>Sanibel</span><span>Captiva</span><span>Punta Gorda</span><span>Lehigh Acres</span><span>LaBelle</span><span>Lee County</span><span>Charlotte County</span><span>Collier County</span></div>
<p style="margin-top:14px"><a href="{GMAP}" target="_blank" rel="noopener">Open in Google Maps</a></p></div></section>'''
    h += cta("HELLO") + "</main>" + footer()
    write("contact.html", h)

def page_404():
    h = head("404.html","Page not found | Brittania Electric","This page could not be found.", [])
    h += header("404.html")
    h += f'''<main id="main"><section class="hero inner"><canvas aria-hidden="true"></canvas><div class="wrap hero-grid"><div>{kicker("Circuit tripped")}<h1>404 <span class="acc">power out</span></h1><p class="lead">The page you're looking for isn't here. Let's get you back to the main panel.</p><div class="hero-cta">{btn("Back home", "index.html", "volt")}{btn("Call " + PHONE, TEL, "ghost")}</div></div><div>{panel_prop("emergency")}</div></div>{EDGE}</section></main>'''
    h += footer()
    write("404.html", h)

if __name__ == "__main__":
    page_home(); page_services(); page_gallery(); page_about(); page_reviews(); page_faq(); page_contact(); page_404()
    pages = [p for p,_ in NAV]
    sm = '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' + "".join(f"  <url><loc>{BASE}{'' if p=='index.html' else p}</loc></url>\n" for p in pages) + "</urlset>\n"
    write("sitemap.xml", sm)
    write("robots.txt", "User-agent: *\nAllow: /\nSitemap: " + BASE + "sitemap.xml\n")
    write("llms.txt", f"""# Brittania Electric

> Commercial and residential electrical contractor based in Fort Myers, Florida, serving Southwest Florida since 1992. Services include commercial and residential electrical work, generator and power backup, EV charger installation, 24/7 emergency service, and spa, pool and outdoor electrical.

- Phone: {PHONE}
- Alternate phone: (239) 277-1881
- Email: {EMAIL}
- Address: 1840 Boy Scout Dr # B, Fort Myers, FL 33907
- Hours: 24/7 emergency availability; office Monday-Thursday 8am-4:30pm, Friday 8am-4pm
- Florida License #EC13016430
- Google Business Profile: {GMAP}

## Pages
""" + "".join(f"- [{t}]({BASE}{'' if p=='index.html' else p})\n" for p,t in NAV))
    write(".nojekyll", "")
    print("built")
