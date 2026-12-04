"""Build the WP Landscaping & Hardscaping static site.

Every page shares one header, footer and head from this file, so a phone
number or menu change is made once. Run:  python3 build/build.py
Business facts and copy live in build/site.json. Output: ../site/*.html
"""
import html
import json
import pathlib
import re
from urllib.parse import quote

ROOT = pathlib.Path(__file__).resolve().parent.parent
SITE = ROOT / "site"
DATA = json.loads((ROOT / "build" / "site.json").read_text(encoding="utf-8"))
B = DATA["business"]
PHONE, PHONE_HREF, EMAIL = B["phoneDisplay"], B["phoneHref"], B["email"]
DOMAIN = B["domain"].rstrip("/")

NAV = [("index.html", "Home"), ("about.html", "About"), ("services.html", "Services"),
       ("areas.html", "Service Areas"), ("work.html", "Our Work"), ("quote.html", "Contact")]

# Stock photo for each service (Unsplash stand-ins until real job photos exist)
SVC_IMG = {
    "landscape-design": "steps", "landscape-installation": "beds", "sod": "sod", "planting-trimming": "planting",
    "pine-straw": "straw", "tree-removal": "crew-rake", "cleanup": "crew-mow", "pavers-patios": "patio",
    "retaining-walls": "wall", "masonry": "masonry", "outdoor-kitchens": "kitchen2", "walkways": "walkway",
    "drainage": "lawn-pavers", "irrigation": "home-lawn", "lighting": "lighting", "maintenance": "crew-trim",
    "commercial": "home-white", "game-day": "firepit",
}
SVC_POINTS = {
    "landscape-design": ["Plan drawn to your budget", "Plant list chosen for East Alabama", "Or we build from your designer's plans"],
    "landscape-installation": ["Soil amended before planting", "Edged, finished and strawed", "Plant warranty details in writing"],
    "sod": ["Bermuda, Zoysia, Centipede, St. Augustine", "Graded and prepped before it's laid", "Watering plan for the first three weeks"],
    "planting-trimming": ["Seasonal color", "Shrub and hedge shaping", "Timed so plants still flower"],
    "pine-straw": ["Long-leaf pine straw", "Hardwood mulch or river rock", "Twice-a-year refresh plans"],
    "tree-removal": ["Dead or leaning trees", "Limb-ups and storm cleanup", "Stump grinding"],
    "cleanup": ["Overgrown yards", "Move-ins and listings", "Haul-off included"],
    "pavers-patios": ["Pavers, bluestone, flagstone, brick", "Compacted stone base", "Sloped to drain away from the house"],
    "retaining-walls": ["Block or natural stone", "Drain stone and pipe behind every wall", "Sloped and lake lots"],
    "masonry": ["Seat walls and columns", "Steps and mailboxes", "Our own masons"],
    "outdoor-kitchens": ["Built-in grills and counters", "Fire pits and fireplaces", "Tied into the patio"],
    "walkways": ["Stepping-stone paths", "Stone steps", "Cobble aprons and gravel drives"],
    "drainage": ["Regrading", "French drains and dry creek beds", "Downspout lines"],
    "irrigation": ["New systems zoned by sun", "Smart controllers", "Repairs and spring start-ups"],
    "lighting": ["Low-voltage LED", "Path, up and wall lights", "On a timer"],
    "maintenance": ["Weekly or every other week", "Same crew each visit", "Seasonal straw included as an option"],
    "commercial": ["Offices and storefronts", "HOA entrances and common areas", "One point of contact"],
    "game-day": ["Mow, edge, trim", "Fresh straw, blown-off patio", "Booked around the game schedule"],
}

SVC_BLURB = {
    "pavers-patios": "Pavers, bluestone and flagstone on a compacted base that won't sink or shift.",
    "retaining-walls": "Block and natural stone walls, drained right, for sloped and lake lots.",
    "landscape-installation": "New beds, shrubs and trees planted in amended soil and finished clean.",
    "sod": "Bermuda, Zoysia, Centipede or St. Augustine, graded and laid right.",
    "outdoor-kitchens": "Built-in grills, counters, fire pits and fireplaces tied into your patio.",
    "lighting": "Low-voltage LED path and up-lighting on a timer.",
    "drainage": "Regrading, French drains and dry creek beds for yards that hold water.",
    "maintenance": "Weekly or every-other-week care from the same crew every visit.",
}

I = {  # inline icons (stroke icons, 24px grid)
    "phone": '<path d="M5 4h4l2 5-2.5 1.5a11 11 0 005 5L15 13l5 2v4a2 2 0 01-2 2A16 16 0 013 6a2 2 0 012-2"/>',
    "mail": '<rect x="3" y="5" width="18" height="14" rx="2"/><path d="M3 7l9 6 9-6"/>',
    "pin": '<path d="M12 21s-7-6.2-7-11a7 7 0 0114 0c0 4.8-7 11-7 11z"/><circle cx="12" cy="10" r="2.5"/>',
    "clock": '<circle cx="12" cy="12" r="9"/><path d="M12 7v5l3 2"/>',
    "check": '<circle cx="12" cy="12" r="9"/><path d="M8 12.5l2.5 2.5L16 9.5"/>',
    "tick": '<path d="M5 12.5l4.5 4.5L19 7.5"/>',
    "arrow": '<path d="M5 12h14M13 6l6 6-6 6"/>',
    "leaf": '<path d="M5 19C5 10 10 5 20 4c-1 10-6 15-15 15z"/><path d="M5 19l8-8"/>',
    "home": '<path d="M3 11l9-7 9 7"/><path d="M5 10v10h14V10"/><path d="M10 20v-6h4v6"/>',
    "ruler": '<path d="M3 17L17 3l4 4L7 21z"/><path d="M7 13l2 2M10 10l2 2M13 7l2 2"/>',
    "shovel": '<path d="M14 4l6 6M17 7l-8 8"/><path d="M9 15l-4 4a2 2 0 01-2-2l4-4 2 2z"/>',
    "clip": '<rect x="5" y="4" width="14" height="17" rx="2"/><path d="M9 4V3h6v1M9 10h6M9 14h6M9 18h3"/>',
    "users": '<circle cx="9" cy="8" r="3.5"/><path d="M2.5 20a6.5 6.5 0 0113 0"/><path d="M16 4.5a3.5 3.5 0 010 7M18 14a6 6 0 013.5 6"/>',
    "star": '<path d="M12 3l2.7 5.6 6.1.9-4.4 4.3 1 6.1L12 17l-5.4 2.9 1-6.1L3.2 9.5l6.1-.9z" fill="currentColor"/>',
    "shield": '<path d="M12 3l8 3v6c0 5-3.5 8-8 9-4.5-1-8-4-8-9V6z"/><path d="M8.5 12l2.5 2.5 4.5-5"/>',
    "calc": '<rect x="5" y="3" width="14" height="18" rx="2"/><path d="M8 7h8M8 11h2M14 11h2M8 15h2M14 15h2M8 18h2M14 18h2"/>',
    "drop": '<path d="M12 3s6 6.5 6 11a6 6 0 01-12 0c0-4.5 6-11 6-11z"/>',
    "fb": '<path d="M14 8h3V4h-3a4 4 0 00-4 4v2H8v4h2v7h4v-7h3l1-4h-4V8z" fill="currentColor" stroke="none"/>',
    "ig": '<rect x="4" y="4" width="16" height="16" rx="5"/><circle cx="12" cy="12" r="3.5"/><circle cx="17" cy="7" r="1" fill="currentColor"/>',
}


def icon(name):
    return f'<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">{I[name]}</svg>'


def esc(s):
    return html.escape(s, quote=True)


def q(service):
    return "quote.html?service=" + quote(service) + "#quote-h"


def img(name, alt, cls="", lazy=True, extra=""):
    return f'<img src="img/{name}.jpg" alt="{esc(alt)}"{" class=" + chr(34) + cls + chr(34) if cls else ""}{" loading=" + chr(34) + "lazy" + chr(34) if lazy else ""} decoding="async"{extra}>'


LOGO = """<svg class="brand-mark" viewBox="0 0 48 48" aria-hidden="true">
  <rect width="48" height="48" rx="12" fill="#1f4d2e"/>
  <path d="M10 32c6-1 10-6 14-14 4 8 8 13 14 14" fill="none" stroke="#c9a24a" stroke-width="2.4" stroke-linecap="round"/>
  <text x="24" y="27" text-anchor="middle" font-family="Montserrat,Arial,sans-serif" font-weight="800" font-size="13" fill="#fff">WP</text>
  <path d="M9 37h30" stroke="#c9a24a" stroke-width="2.4" stroke-linecap="round"/>
</svg>"""


def head(title, desc, path, extra=""):
    canonical = f"{DOMAIN}/{'' if path == 'index.html' else path}"
    return f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{esc(title)}</title>
<meta name="description" content="{esc(desc)}">
<link rel="canonical" href="{canonical}">
<meta property="og:type" content="website">
<meta property="og:site_name" content="{esc(B['name'])}">
<meta property="og:title" content="{esc(title)}">
<meta property="og:description" content="{esc(desc)}">
<meta property="og:url" content="{canonical}">
<meta property="og:image" content="{DOMAIN}/img/og.jpg">
<meta name="twitter:card" content="summary_large_image">
<meta name="theme-color" content="#1f4d2e">
<link rel="icon" href="img/favicon.svg" type="image/svg+xml">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700&family=Montserrat:wght@600;700;800&display=swap">
<link rel="stylesheet" href="css/site.css">
{extra}</head>
<body>
<a class="skip" href="#main">Skip to content</a>
"""


def header(active):
    links = "\n".join(
        f'      <a href="{h}"{" aria-current=" + chr(34) + "page" + chr(34) if h == active else ""}>{l}</a>' for h, l in NAV
    )
    return f"""<div class="topbar">
  <div class="wrap">
    <span class="tb-area">Serving Auburn, Opelika, Lake Martin &amp; Lee County</span>
    <span class="tb-links"><a href="tel:{PHONE_HREF}" data-phone data-phone-text="{{phone}}">{PHONE}</a><a href="mailto:{EMAIL}" data-email>{EMAIL}</a></span>
  </div>
</div>
<header class="site-header">
  <div class="wrap">
    <a class="brand" href="index.html" aria-label="{esc(B['name'])} home">
      {LOGO}
      <span class="brand-name">WP Landscaping<small>&amp; Hardscaping</small></span>
    </a>
    <button class="nav-toggle" type="button" aria-expanded="false" aria-controls="site-nav">Menu</button>
    <nav class="nav" id="site-nav" aria-label="Main">
{links}
      <a class="nav-phone" href="tel:{PHONE_HREF}">{icon('phone')}<span data-phone data-phone-text="{{phone}}">{PHONE}</span></a>
      <a class="btn btn--gold" href="quote.html">Get a Free Estimate</a>
    </nav>
  </div>
</header>
<main id="main">
"""


def cta(title="Ready to transform your yard?", text="Tell us what you're picturing. We'll walk the property with you and give you a written estimate, free.", photo="pool"):
    return f"""<section class="cta" aria-labelledby="cta-h">
  {img(photo, "")}
  <div class="wrap">
    <h2 id="cta-h">{esc(title)}</h2>
    <p>{esc(text)}</p>
    <div class="btn-row">
      <a class="btn btn--gold" href="quote.html">Get Your Free Estimate</a>
      <a class="btn btn--ghost" href="tel:{PHONE_HREF}">{icon('phone')}<span data-phone data-phone-text="Call {{phone}}">Call {PHONE}</span></a>
    </div>
  </div>
</section>
"""


def footer(scripts=""):
    svc = "\n".join(f'          <li><a href="services.html#{s["id"]}">{esc(s["name"])}</a></li>' for g in DATA["serviceGroups"] for s in g["services"][:2])
    areas = "\n".join(f'          <li><a href="areas.html#{a["id"]}">{esc(a["name"])}</a></li>' for a in DATA["areas"])
    return f"""</main>
<footer class="site-footer">
  <div class="wrap">
    <div class="foot-grid">
      <div>
        <a class="brand" href="index.html">{LOGO}<span class="brand-name">WP Landscaping<small>&amp; Hardscaping</small></span></a>
        <p style="margin-top:1.25rem">Landscaping, hardscaping and grounds care for Auburn, Opelika and Lake Martin. One local crew from design to upkeep.</p>
        <ul class="foot-contact">
          <li>{icon('phone')}<a href="tel:{PHONE_HREF}" data-phone data-phone-text="{{phone}}">{PHONE}</a></li>
          <li>{icon('mail')}<a href="mailto:{EMAIL}" data-email>{EMAIL}</a></li>
          <li>{icon('clock')}<span>{esc(B['hours'])}</span></li>
        </ul>
        <div class="social"><a href="{esc(B['facebook'])}" aria-label="Facebook" rel="noopener">{icon('fb')}</a><a href="{esc(B['instagram'])}" aria-label="Instagram" rel="noopener">{icon('ig')}</a></div>
      </div>
      <div>
        <h3>Services</h3>
        <ul>
{svc}
          <li><a href="services.html">All services</a></li>
        </ul>
      </div>
      <div>
        <h3>Service Areas</h3>
        <ul>
{areas}
        </ul>
      </div>
      <div>
        <h3>Quick Links</h3>
        <ul>
          <li><a href="index.html">Home</a></li>
          <li><a href="about.html">About Us</a></li>
          <li><a href="work.html">Our Work</a></li>
          <li><a href="quote.html">Cost Planner</a></li>
          <li><a href="quote.html#quote-h">Get a Free Estimate</a></li>
          <li><a href="privacy.html">Privacy Policy</a></li>
        </ul>
      </div>
    </div>
    <div class="foot-base">
      <span>© <span data-year>2026</span> {esc(B['name'])}. All rights reserved.</span>
      <span>Auburn, Alabama</span>
    </div>
  </div>
</footer>
<div class="mobile-cta"><a href="tel:{PHONE_HREF}" data-phone>{icon('phone')}Call Now</a><a href="quote.html">Free Estimate</a></div>
<script src="js/config.js"></script>
<script src="js/site.js"></script>
{scripts}</body>
</html>
"""


def all_services():
    return [s for g in DATA["serviceGroups"] for s in g["services"]]


def svc_card(s):
    return f"""<a class="card" href="services.html#{s['id']}">
        <div class="card-img">{img(SVC_IMG[s['id']], s['name'])}</div>
        <div class="card-body"><h3>{esc(s['name'])}</h3><p>{esc(SVC_BLURB[s['id']])}</p><span class="card-more">Learn more {icon('arrow')}</span></div>
      </a>"""


def seasons_block():
    out = []
    for s in DATA["seasons"]:
        items = "".join(f"<li>{esc(i)}</li>" for i in s["items"])
        out.append(f'<div class="season" data-season="{s["id"]}"><span class="now-flag">Right now</span><h3>{esc(s["name"])}</h3><p class="months">{esc(s["months"])}</p><ul>{items}</ul></div>')
    return '<div class="seasons">' + "".join(out) + "</div>"


def faq_block(items):
    return '<div class="faq">' + "".join(f"<details><summary>{esc(f['q'])}</summary><div><p>{f['a']}</p></div></details>" for f in items) + "</div>"


def ld(obj):
    return '<script type="application/ld+json">' + json.dumps(obj, ensure_ascii=False) + "</script>\n"


def business_ld():
    return {"@context": "https://schema.org", "@type": "HomeAndConstructionBusiness", "name": B["name"], "url": DOMAIN + "/",
            "telephone": PHONE_HREF, "email": EMAIL, "image": DOMAIN + "/img/og.jpg",
            "address": {"@type": "PostalAddress", "addressLocality": "Auburn", "addressRegion": "AL", "addressCountry": "US"},
            "areaServed": [a["name"] for a in DATA["areas"]], "openingHours": B["hoursSchema"], "sameAs": [B["facebook"], B["instagram"]]}


def faq_ld(items):
    return {"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [
        {"@type": "Question", "name": f["q"], "acceptedAnswer": {"@type": "Answer", "text": re.sub(r"<[^>]+>", "", f["a"])}} for f in items]}


def page_hero(title, text, photo, crumb):
    return f"""<section class="page-hero">
  {img(photo, "", lazy=False)}
  <div class="wrap">
    <p class="crumbs"><a href="index.html">Home</a> / {esc(crumb)}</p>
    <h1>{esc(title)}</h1>
    <p>{esc(text)}</p>
  </div>
</section>
"""


def review_cards():
    cards = []
    for town in ["Auburn", "Opelika", "Lake Martin"]:
        cards.append(f"""<article class="review">
        <div class="stars" aria-label="5 out of 5 stars">{icon('star') * 5}</div>
        <blockquote>Customer review from Google goes here once the Business Profile is connected.</blockquote>
        <footer><span class="avatar">G</span><div><cite>Customer name</cite><small>{town}</small></div>
        <svg class="g-logo" viewBox="0 0 48 48" aria-label="Google"><path fill="#4285F4" d="M45 24.5c0-1.6-.1-3.1-.4-4.5H24v8.5h11.8a10 10 0 01-4.4 6.6v5.5h7.1C42.7 36.8 45 31.2 45 24.5z"/><path fill="#34A853" d="M24 46c5.9 0 10.9-2 14.5-5.4l-7.1-5.5c-2 1.3-4.5 2.1-7.4 2.1-5.7 0-10.5-3.8-12.2-9H4.4v5.7A22 22 0 0024 46z"/><path fill="#FBBC05" d="M11.8 28.2a13 13 0 010-8.4v-5.7H4.4a22 22 0 000 19.8z"/><path fill="#EA4335" d="M24 10.8c3.2 0 6.1 1.1 8.4 3.3l6.3-6.3A22 22 0 004.4 14.1l7.4 5.7c1.7-5.2 6.5-9 12.2-9z"/></svg></footer>
      </article>""")
    return "".join(cards)


# ---------------------------------------------------------------- pages
def page_index():
    featured = ["pavers-patios", "retaining-walls", "landscape-installation", "sod", "outdoor-kitchens", "lighting", "drainage", "maintenance"]
    byid = {s["id"]: s for s in all_services()}
    cards = "".join(svc_card(byid[i]) for i in featured)
    pills = "".join(f'<li><a href="areas.html#{a["id"]}">{icon("pin")}{esc(a["name"])}</a></li>' for a in DATA["areas"])
    body = f"""<section class="hero" aria-labelledby="hero-h">
  {img("hero", "Backyard with a cedar pergola, deck and fresh lawn", "hero-bg", lazy=False, extra=' fetchpriority="high"')}
  <div class="wrap">
    <span class="chip">{icon('star')}Free estimates · Locally owned in Auburn, AL</span>
    <h1 id="hero-h">Premium Landscaping &amp; Hardscaping in Auburn &amp; Lake Martin</h1>
    <p class="hero-lede">Patios, retaining walls, lawns, lighting and full outdoor living spaces, designed, built and maintained by one local crew.</p>
    <div class="btn-row">
      <a class="btn btn--gold" href="quote.html">Get Your Free Estimate</a>
      <a class="btn btn--ghost" href="tel:{PHONE_HREF}">{icon('phone')}<span data-phone data-phone-text="{{phone}}">{PHONE}</span></a>
    </div>
    <ul class="trust">
      <li>{icon('check')}Locally owned</li>
      <li>{icon('ruler')}Design + build</li>
      <li>{icon('clip')}Written estimates</li>
      <li>{icon('leaf')}Maintenance plans</li>
    </ul>
  </div>
</section>

<section class="section" aria-labelledby="svc-h">
  <div class="wrap">
    <div class="section-head">
      <span class="kicker">Our Services</span>
      <h2 id="svc-h">Everything Your Yard Needs</h2>
      <p>From a fresh lawn to a full backyard build, we handle the soft side and the hard side of your outdoor space.</p>
    </div>
    <div class="cards">{cards}</div>
    <div class="cards-foot"><a class="btn btn--green" href="services.html">View All Services</a></div>
  </div>
</section>

<section class="section section--soft" aria-labelledby="about-h">
  <div class="wrap split">
    <div class="split-media">
      {img("crew-trim", "Crew member edging a lawn beside a brick walkway")}
      <div class="badge-float"><strong>Design, build, maintain</strong><span>One crew from the first sketch to the weekly mow.</span></div>
    </div>
    <div>
      <span class="kicker">Who We Are</span>
      <h2 id="about-h">Auburn's Hands-On Landscape &amp; Hardscape Company</h2>
      <p>{esc(B['name'])} is a locally owned Auburn company. We design and build patios, walls and landscapes, and we keep them looking right with ongoing maintenance.</p>
      <p>Already have plans from a landscape architect? We build to them exactly. Don't have plans? We'll draw them up for you.</p>
      <div class="features">
        <div class="feature"><span class="ic">{icon('ruler')}</span><div><h4>Built to plan</h4><p>Your design, or your designer's, built exactly.</p></div></div>
        <div class="feature"><span class="ic">{icon('users')}</span><div><h4>Our own crew</h4><p>Masonry, planting and irrigation in-house.</p></div></div>
        <div class="feature"><span class="ic">{icon('clip')}</span><div><h4>Clear estimates</h4><p>Line-by-line, in writing, before we start.</p></div></div>
        <div class="feature"><span class="ic">{icon('clock')}</span><div><h4>Quick replies</h4><p>Calls returned the same business day.</p></div></div>
      </div>
      <a class="btn btn--green" href="about.html">More About Us</a>
    </div>
  </div>
</section>

<section class="section section--green" aria-label="At a glance">
  <div class="wrap stats">
    <div class="stat"><strong>18</strong><span>Services offered</span></div>
    <div class="stat"><strong>8</strong><span>Towns served</span></div>
    <div class="stat"><strong>1</strong><span>Crew, start to finish</span></div>
    <div class="stat"><strong>$0</strong><span>For your estimate</span></div>
  </div>
</section>

<section class="section" aria-labelledby="proc-h">
  <div class="wrap">
    <div class="section-head">
      <span class="kicker">Our Process</span>
      <h2 id="proc-h">How Your Project Comes Together</h2>
      <p>Clear steps and clear communication, whether it's a sod job or a full backyard build.</p>
    </div>
    <ol class="steps">
      <li class="step"><span class="ic">{icon('clip')}</span><h3>Site Walk &amp; Plan</h3><p>We walk the property with you, check grade, drainage and sun, and draw up the plan or review your designer's.</p></li>
      <li class="step"><span class="ic">{icon('shovel')}</span><h3>Precision Build</h3><p>Our crew handles the install, masonry, irrigation and lighting, with updates at every stage.</p></li>
      <li class="step"><span class="ic">{icon('leaf')}</span><h3>Ongoing Care</h3><p>Add a maintenance plan and the crew that built it keeps it mowed, trimmed and looking new.</p></li>
    </ol>
  </div>
</section>

<section class="section section--soft" aria-labelledby="proj-h">
  <div class="wrap">
    <div class="section-head">
      <span class="kicker">Project Gallery</span>
      <h2 id="proj-h">Outdoor Spaces Worth Coming Home To</h2>
    </div>
    <div class="projects">
      <figure class="proj proj--tall">{img("kitchen", "Covered outdoor kitchen with bar seating")}<figcaption>Outdoor Kitchen<span>Hardscape</span></figcaption></figure>
      <figure class="proj">{img("patio", "Round paver patio with a stone seat wall")}<figcaption>Paver Patio &amp; Seat Wall<span>Hardscape</span></figcaption></figure>
      <figure class="proj">{img("firepit", "Fire pit patio with Adirondack chairs")}<figcaption>Fire Pit Patio<span>Hardscape</span></figcaption></figure>
      <figure class="proj proj--wide">{img("sod", "House with a freshly striped lawn")}<figcaption>Lawn Renovation<span>Landscape</span></figcaption></figure>
    </div>
    <p class="photo-note">Example photos. Real WP project photos will go here.</p>
    <div class="cards-foot"><a class="btn btn--outline" href="work.html">View All Projects</a></div>
  </div>
</section>

<section class="section" aria-labelledby="plan-h">
  <div class="wrap">
    <div class="promo">
      {img("lawn-pavers", "Backyard lawn with paver path and pergola")}
      <div class="promo-body">
        <span class="kicker">New · Cost Planner</span>
        <h2 id="plan-h">See a Price Range Before We Even Visit</h2>
        <ul>
          <li>{icon('tick')}Pick your projects: patio, wall, sod, lighting and more</li>
          <li>{icon('tick')}Set rough sizes and get an instant planning range</li>
          <li>{icon('tick')}Send it straight to us with your estimate request</li>
        </ul>
        <a class="btn btn--gold" href="quote.html">Try the Cost Planner</a>
      </div>
    </div>
  </div>
</section>

<section class="section section--soft" aria-labelledby="rev-h">
  <div class="wrap">
    <div class="section-head">
      <span class="kicker">Our Reviews</span>
      <h2 id="rev-h">What Our Clients Say</h2>
    </div>
    <div class="reviews-top"><span class="stars">{icon('star') * 5}</span><strong>Google reviews</strong></div>
    <div class="reviews">{review_cards()}</div>
    <div class="cards-foot"><a class="btn btn--outline" href="{esc(B['reviewUrl'])}" rel="noopener">Leave Us a Review</a></div>
  </div>
</section>

<section class="section" aria-labelledby="season-h">
  <div class="wrap">
    <div class="section-head">
      <span class="kicker">Yard Calendar</span>
      <h2 id="season-h">The Right Work at the Right Time</h2>
      <p>What East Alabama yards need through the year, so you can book ahead.</p>
    </div>
    {seasons_block()}
  </div>
</section>

<section class="section section--soft" aria-labelledby="areas-h">
  <div class="wrap areas-grid">
    <div>
      <span class="kicker">Service Areas</span>
      <h2 id="areas-h">Proudly Serving East Alabama</h2>
      <p>Based in Auburn, working across Lee County, the surrounding towns and Lake Martin.</p>
      <ul class="area-pills">{pills}</ul>
      <a class="btn btn--green" href="areas.html">See All Service Areas</a>
    </div>
    <div class="map"><iframe title="Map of Auburn, Alabama" loading="lazy" referrerpolicy="no-referrer-when-downgrade" src="https://www.google.com/maps?q=Auburn,+AL&amp;z=10&amp;output=embed"></iframe></div>
  </div>
</section>

<section class="section" aria-labelledby="faq-h">
  <div class="wrap">
    <div class="section-head"><span class="kicker">FAQ</span><h2 id="faq-h">Got Questions? We Have Answers</h2></div>
    {faq_block(DATA['faq'])}
  </div>
</section>
"""
    return (head("WP Landscaping & Hardscaping | Auburn, Opelika & Lake Martin, AL",
                 "Premium landscaping and hardscaping in Auburn, Opelika and Lake Martin, AL: patios, retaining walls, sod, outdoor kitchens, lighting, drainage and maintenance. Free estimates.",
                 "index.html", ld(business_ld()) + ld(faq_ld(DATA["faq"])))
            + header("index.html") + body + cta() + footer())


def page_services():
    jump = "".join(f'<a href="#{g["id"]}">{esc(g["name"])}</a>' for g in DATA["serviceGroups"])
    rows = []
    for g in DATA["serviceGroups"]:
        rows.append(f'<div class="section-head" id="{g["id"]}" style="margin-top:3rem;scroll-margin-top:7rem"><span class="kicker">{esc(g["name"])}</span><h2>{esc(g["intro"])}</h2></div>')
        for s in g["services"]:
            pts = "".join(f"<li>{icon('tick')}{esc(p)}</li>" for p in SVC_POINTS[s["id"]])
            rows.append(f"""<article class="svc-row" id="{s['id']}">
      <div class="svc-media">{img(SVC_IMG[s['id']], s['name'])}</div>
      <div><span class="svc-tag">{esc(g['name'])}</span><h2>{esc(s['name'])}</h2><p>{s['desc']}</p><ul>{pts}</ul>
      <a class="btn btn--green" href="{q(s['quote'])}">Get a Quote for {esc(s['name'])}</a></div>
    </article>""")
    body = page_hero("Our Services", "Everything from a pine straw refresh to a full outdoor kitchen. If it's outside the house, ask us.", "patio", "Services") + f"""
<section class="section">
  <div class="wrap">
    <nav class="svc-jump" aria-label="Service groups">{jump}</nav>
    {''.join(rows)}
  </div>
</section>
"""
    return (head("Landscaping & Hardscaping Services | WP Landscaping, Auburn AL",
                 "Landscape design and installation, sod, pine straw, pavers, retaining walls, masonry, outdoor kitchens, drainage, irrigation, lighting and maintenance in Auburn and Opelika, AL.",
                 "services.html", ld(business_ld())) + header("services.html") + body + cta() + footer())


def page_work():
    cats = [("all", "All"), ("hardscape", "Hardscape"), ("landscape", "Landscape"), ("lighting", "Lighting"), ("maintenance", "Maintenance")]
    btns = "".join(f'<button type="button" data-filter="{c}" aria-pressed="{"true" if c == "all" else "false"}">{n}</button>' for c, n in cats)
    items = [("hardscape", "patio", "Paver patio and seat wall"), ("hardscape", "firepit", "Fire pit patio"), ("landscape", "beds", "Front beds and shrubs"),
             ("hardscape", "wall", "Block retaining wall"), ("lighting", "lighting", "Path lighting"), ("landscape", "sod", "Lawn renovation"),
             ("hardscape", "kitchen2", "Outdoor kitchen"), ("maintenance", "crew-mow", "Weekly maintenance"), ("hardscape", "walkway", "Front walkway"),
             ("lighting", "lighting2", "Garden up-lighting"), ("landscape", "straw", "Bed refresh"), ("hardscape", "steps", "Patio and stone steps")]
    tiles = "".join(f'<figure class="proj" data-cat="{c}">{img(p, t)}<figcaption>{esc(t)}<span>{c.title()}</span></figcaption></figure>' for c, p, t in items)
    body = page_hero("Our Work", "Patios, walls, lawns and lighting around Auburn and the lake. Filter by type.", "firepit", "Our Work") + f"""
<section class="section" aria-labelledby="gal-h">
  <div class="wrap">
    <h2 id="gal-h" class="visually-hidden">Project gallery</h2>
    <div class="filters" role="group" aria-label="Filter projects">{btns}</div>
    <p id="gallery-status" class="visually-hidden" aria-live="polite"></p>
    <div class="gallery">{tiles}</div>
    <p class="photo-note">Example photos. Real WP project photos will go here.</p>
  </div>
</section>
<section class="section section--soft" aria-labelledby="ba-h">
  <div class="wrap">
    <div class="section-head"><span class="kicker">Before &amp; After</span><h2 id="ba-h">The Difference Regular Care Makes</h2></div>
    <div class="ba-pair">
      <figure>{img("before", "Overgrown front lawn before maintenance")}<figcaption>Before</figcaption></figure>
      <figure>{img("after", "Same lawn cut and edged after maintenance")}<figcaption>After</figcaption></figure>
    </div>
    <p class="photo-note">Example photos.</p>
  </div>
</section>
"""
    return (head("Our Work | WP Landscaping & Hardscaping, Auburn AL",
                 "Patios, retaining walls, landscape installs, lighting and maintenance by WP Landscaping & Hardscaping around Auburn, Opelika and Lake Martin.",
                 "work.html") + header("work.html") + body + cta() + footer())


def page_areas():
    cards = []
    for a in DATA["areas"]:
        pts = "".join(f"<li>{esc(x)}</li>" for x in a["points"])
        cards.append(f'<article class="area-card" id="{a["id"]}"><h2>{icon("pin")}{esc(a["name"])}</h2><p class="sub">{esc(a["short"])}</p><p>{esc(a["body"])}</p><ul>{pts}</ul><a class="btn btn--outline" href="quote.html">Get an Estimate in {esc(a["name"])}</a></article>')
    body = page_hero("Service Areas", "Home base is Auburn. We cover Lee County, the towns around it and Lake Martin.", "home-brick", "Service Areas") + f"""
<section class="section section--soft">
  <div class="wrap">
    <div class="map" style="margin-bottom:2.5rem"><iframe title="Map of the WP Landscaping service area" loading="lazy" referrerpolicy="no-referrer-when-downgrade" src="https://www.google.com/maps?q=Auburn,+AL&amp;z=9&amp;output=embed"></iframe></div>
    <div class="area-cards">{''.join(cards)}</div>
    <p class="center" style="margin-top:2.5rem">Don't see your town? <a href="quote.html">Send us your address</a> and we'll let you know.</p>
  </div>
</section>
"""
    return (head("Service Areas | Landscaping in Auburn, Opelika, Lake Martin & Lee County",
                 "WP Landscaping & Hardscaping serves Auburn, Opelika, Lake Martin, Smiths Station, Tuskegee, Notasulga, Loachapoka and the Valley, Alabama.",
                 "areas.html", ld(business_ld())) + header("areas.html") + body + cta() + footer())


def page_about():
    body = page_hero("About Us", "A locally owned Auburn company that does the whole yard, start to finish.", "beds", "About") + f"""
<section class="section">
  <div class="wrap split">
    <div class="split-media">{img("crew-work", "Landscape crew at work")}<div class="badge-float"><strong>Auburn, AL</strong><span>Locally owned and operated.</span></div></div>
    <div>
      <span class="kicker">Our Story</span>
      <h2>Local, Hands-On, and On the Job Site</h2>
      <p>{esc(B['name'])} is run by owner {esc(B['owner'])}, here in Auburn. When you call, you talk to the person who'll be on your property.</p>
      <p>We started with lawns and beds and grew into patios, walls and drainage because customers kept asking, and because a patio is only as good as the ground under it. Doing both lets us plan the water, the stone and the plants together.</p>
      <div class="btn-row"><a class="btn btn--green" href="quote.html">Get a Free Estimate</a><a class="btn btn--outline" href="services.html">Our Services</a></div>
    </div>
  </div>
</section>
<section class="section section--soft">
  <div class="wrap">
    <div class="section-head"><span class="kicker">Why Choose Us</span><h2>What You Can Count On</h2></div>
    <div class="values">
      <div class="value"><span class="ic">{icon('phone')}</span><h3>We Pick Up</h3><p>Or call back the same business day.</p></div>
      <div class="value"><span class="ic">{icon('clip')}</span><h3>Written Estimates</h3><p>Line by line, so you see what you're paying for.</p></div>
      <div class="value"><span class="ic">{icon('users')}</span><h3>Updates While We Build</h3><p>You'll know what's happening each day.</p></div>
      <div class="value"><span class="ic">{icon('shield')}</span><h3>We Come Back</h3><p>If something we built settles, we fix it.</p></div>
    </div>
  </div>
</section>
"""
    return (head("About | WP Landscaping & Hardscaping, Auburn AL",
                 "Meet WP Landscaping & Hardscaping, a locally owned Auburn, Alabama landscaping and hardscaping company.",
                 "about.html") + header("about.html") + body + cta() + footer())


def page_quote():
    seen, uniq = set(), []
    for s in all_services():
        if s["quote"] not in seen:
            seen.add(s["quote"]); uniq.append(s["quote"])
    checks = "".join(f'<label class="check"><input type="checkbox" name="services" value="{esc(s)}">{esc(s)}</label>' for s in uniq)
    towns = "".join(f"<option>{esc(a['name'])}</option>" for a in DATA["areas"])
    body = page_hero("Get Your Free Estimate", "Rough out the cost with the planner, then send us the details. We'll call within one business day to set up a free site walk.", "steps", "Contact") + f"""
<section class="section section--soft" aria-labelledby="planner-h">
  <div class="wrap">
    <div class="section-head"><span class="kicker">Cost Planner</span><h2 id="planner-h">Plan Your Budget</h2><p>Tick what you're thinking about and set rough sizes. Not sure of a size? Leave the default.</p></div>
    <div class="planner-grid">
      <div class="panel"><div class="planner-rows" id="planner-rows"></div></div>
      <aside class="total" aria-live="polite">
        <h3>Planning range</h3>
        <p class="range" id="planner-range">Pick a project</p>
        <ul id="planner-list"></ul>
        <p class="fine">A planning range for budgeting, not a quote. Access, slope, materials and drainage change the price. Your written estimate comes after the site walk.</p>
        <a class="btn btn--gold" href="#quote-h" id="planner-to-form">Use This in My Request</a>
      </aside>
    </div>
  </div>
</section>

<section class="section" aria-labelledby="quote-h">
  <div class="wrap quote-layout">
    <div class="panel" id="quote-wrap">
      <h2 id="quote-h" tabindex="-1">Request Your Free Estimate</h2>
      <ol class="form-steps" aria-label="Form progress"><li aria-current="step">Project</li><li>Property</li><li>Contact</li></ol>
      <form id="quote-form" novalidate>
        <fieldset data-step="0">
          <legend tabindex="-1">What do you need?</legend>
          <div class="field">
            <span class="label" id="services-label">Pick everything that applies</span>
            <div class="checks" role="group" aria-labelledby="services-label">{checks}</div>
            <span class="error" id="services-err" aria-live="polite"></span>
          </div>
          <div class="field">
            <label for="q-plans">Do you already have plans or drawings?</label>
            <select id="q-plans" name="plans"><option value="">Choose one</option><option>Yes, from a designer or architect</option><option>Just a sketch or photos of ideas</option><option>No, I'd like you to design it</option></select>
          </div>
        </fieldset>
        <fieldset data-step="1" hidden>
          <legend tabindex="-1">About the property</legend>
          <div class="field"><label for="q-type">Property type</label>
            <select id="q-type" name="propertyType"><option>Home</option><option>Lake house</option><option>Business or office</option><option>HOA or common area</option><option>New construction</option></select></div>
          <div class="field"><label for="q-address">Street address</label><span class="hint">So we can look at the lot before we come out.</span>
            <input type="text" id="q-address" name="address" autocomplete="street-address" required data-msg="Enter the street address of the property."><span class="error" id="q-address-err"></span></div>
          <div class="field-row">
            <div class="field"><label for="q-city">Town</label><select id="q-city" name="city">{towns}<option>Somewhere else</option></select></div>
            <div class="field"><label for="q-zip">ZIP code</label><input type="text" id="q-zip" name="zip" inputmode="numeric" autocomplete="postal-code" maxlength="10" required data-msg="Enter a 5-digit ZIP code."><span class="error" id="q-zip-err"></span></div>
          </div>
          <div class="field-row">
            <div class="field"><label for="q-timeline">When do you want it done?</label><select id="q-timeline" name="timeline"><option>As soon as possible</option><option>In the next 1 to 3 months</option><option>This season</option><option>Just planning ahead</option></select></div>
            <div class="field"><label for="q-budget">Rough budget</label><select id="q-budget" name="budget"><option>Not sure yet</option><option>Under $2,500</option><option>$2,500 to $10,000</option><option>$10,000 to $25,000</option><option>$25,000 to $50,000</option><option>Over $50,000</option></select></div>
          </div>
        </fieldset>
        <fieldset data-step="2" hidden>
          <legend tabindex="-1">How do we reach you?</legend>
          <div class="field"><label for="q-name">Your name</label><input type="text" id="q-name" name="name" autocomplete="name" required data-msg="Enter your name."><span class="error" id="q-name-err"></span></div>
          <div class="field-row">
            <div class="field"><label for="q-phone">Phone</label><input type="tel" id="q-phone" name="phone" autocomplete="tel" required data-msg="Enter a phone number we can call."><span class="error" id="q-phone-err"></span></div>
            <div class="field"><label for="q-email">Email</label><input type="email" id="q-email" name="email" autocomplete="email" required data-msg="Enter your email."><span class="error" id="q-email-err"></span></div>
          </div>
          <div class="field"><label for="q-pref">Best way to reach you</label><select id="q-pref" name="contactPref"><option>Call</option><option>Text</option><option>Email</option></select></div>
          <div class="field"><label for="q-message">Anything else we should know?</label><textarea id="q-message" name="message" placeholder="Gate code, dogs, problem areas, a photo you saw that you liked..."></textarea></div>
          <div class="field"><label for="q-photos">Photos of the area (optional)</label><input type="file" id="q-photos" name="photos" accept="image/*" multiple></div>
          <div class="hp" aria-hidden="true"><label for="q-company">Company</label><input type="text" id="q-company" name="company" tabindex="-1" autocomplete="off"></div>
        </fieldset>
        <div class="form-nav">
          <button type="button" class="btn btn--outline" id="q-back" hidden>Back</button>
          <button type="button" class="btn btn--green" id="q-next">Next</button>
          <button type="submit" class="btn btn--gold" id="q-submit" hidden>Send My Request</button>
        </div>
        <p class="form-status" id="q-status" role="status"></p>
      </form>
    </div>
    <aside class="side-card">
      <h3>Contact Us Directly</h3>
      <ul>
        <li>{icon('phone')}<a href="tel:{PHONE_HREF}" data-phone data-phone-text="{{phone}}">{PHONE}</a></li>
        <li>{icon('mail')}<a href="mailto:{EMAIL}" data-email>{EMAIL}</a></li>
        <li>{icon('clock')}<span>{esc(B['hours'])}</span></li>
        <li>{icon('pin')}<span>Auburn, Opelika, Lake Martin &amp; Lee County</span></li>
      </ul>
      <a class="btn btn--gold" href="tel:{PHONE_HREF}">{icon('phone')}Call Now</a>
    </aside>
  </div>
</section>
"""
    return (head("Free Estimate & Cost Planner | WP Landscaping & Hardscaping, Auburn AL",
                 "Plan the cost of a patio, retaining wall, sod, drainage, irrigation or lighting project and request a free estimate from WP Landscaping & Hardscaping in Auburn, AL.",
                 "quote.html") + header("quote.html") + body + footer('<script src="js/quote.js"></script>\n'))


def page_privacy():
    body = page_hero("Privacy Policy", "What happens to the information you give us on this website.", "beds", "Privacy") + f"""
<section class="section"><div class="wrap legal">
  <h2>What we collect</h2>
  <p>When you send an estimate request we receive what you type in the form: your name, phone, email, property address and project details, plus any photos you attach. The cost planner saves your selections in your own browser so they're still there if you come back; that data stays on your device.</p>
  <h2>How we use it</h2>
  <p>Only to answer your request, schedule a site walk, give you an estimate and do the work. We don't sell or share your information with marketers.</p>
  <h2>Removing your information</h2>
  <p>Email <a href="mailto:{EMAIL}" data-email>{EMAIL}</a> and we'll delete what we have.</p>
</div></section>
"""
    return head("Privacy | WP Landscaping & Hardscaping", "How WP Landscaping & Hardscaping handles information sent through this website.", "privacy.html") + header("") + body + footer()


def page_404():
    body = page_hero("Page Not Found", "The link may be old. Try the home page or the services list.", "sod", "Not found") + """
<section class="section"><div class="wrap center"><div class="btn-row" style="justify-content:center"><a class="btn btn--green" href="index.html">Go to Home</a><a class="btn btn--outline" href="services.html">See Services</a></div></div></section>
"""
    return head("Page not found | WP Landscaping & Hardscaping", "Page not found.", "404.html") + header("") + body + footer()


PAGES = {"index.html": page_index, "services.html": page_services, "work.html": page_work, "areas.html": page_areas,
         "about.html": page_about, "quote.html": page_quote, "privacy.html": page_privacy, "404.html": page_404}

if __name__ == "__main__":
    for name, fn in PAGES.items():
        (SITE / name).write_text(fn(), encoding="utf-8")
    urls = "".join(f"  <url><loc>{DOMAIN}/{'' if n == 'index.html' else n}</loc></url>\n" for n in PAGES if n != "404.html")
    (SITE / "sitemap.xml").write_text(f'<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n{urls}</urlset>\n', encoding="utf-8")
    (SITE / "robots.txt").write_text(f"User-agent: *\nAllow: /\nSitemap: {DOMAIN}/sitemap.xml\n", encoding="utf-8")
    (SITE / "img" / "favicon.svg").write_text(LOGO.replace(' class="brand-mark"', ' xmlns="http://www.w3.org/2000/svg"').replace(' aria-hidden="true"', ""), encoding="utf-8")
    print("built", len(PAGES), "pages")
