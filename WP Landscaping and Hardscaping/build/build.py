"""Build the WP Landscaping & Hardscaping static site.

Every page shares one header, footer and head from this file, so a phone
number or menu change is made once. Run:  python3 build/build.py
Output goes to ../site/*.html (CSS and JS in site/ are edited by hand).
"""
import html
import json
import pathlib
from urllib.parse import quote

ROOT = pathlib.Path(__file__).resolve().parent.parent
SITE = ROOT / "site"
DATA = json.loads((ROOT / "build" / "site.json").read_text(encoding="utf-8"))

B = DATA["business"]
PHONE, PHONE_HREF, EMAIL = B["phoneDisplay"], B["phoneHref"], B["email"]
DOMAIN = B["domain"].rstrip("/")

NAV = [("services.html", "Services"), ("work.html", "Our work"), ("areas.html", "Service areas"), ("about.html", "About")]


def esc(s):
    return html.escape(s, quote=True)


def q(service):
    return "quote.html?service=" + quote(service)


LOGO = """<svg class="brand-mark" viewBox="0 0 42 42" aria-hidden="true">
  <rect width="42" height="42" rx="6" fill="#d4a23a"/>
  <rect x="0" y="27" width="42" height="15" fill="#a8432b"/>
  <rect x="0" y="24" width="42" height="4" fill="#6fa640"/>
  <path d="M7 9l3.2 12 3.3-9 3.3 9L20 9" fill="none" stroke="#173a2f" stroke-width="2.6" stroke-linejoin="round" stroke-linecap="round"/>
  <path d="M24 21V9h5.2a3.6 3.6 0 010 7.2H24" fill="none" stroke="#173a2f" stroke-width="2.6" stroke-linejoin="round" stroke-linecap="round"/>
  <path d="M3 33h8M14 33h8M25 33h8M8 38h8M19 38h8M30 38h8" stroke="#8a2f1c" stroke-width="1.4"/>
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
<meta property="og:image" content="{DOMAIN}/img/og.png">
<meta name="twitter:card" content="summary_large_image">
<meta name="theme-color" content="#173a2f">
<link rel="icon" href="img/favicon.svg" type="image/svg+xml">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Archivo:wdth,wght@62..125,400..800&display=swap">
<link rel="stylesheet" href="css/site.css">
<script>document.documentElement.classList.add('js')</script>
{extra}</head>
<body>
<a class="skip" href="#main">Skip to content</a>
"""


def header(active):
    links = "\n".join(
        f'      <a href="{href}"{" aria-current=\"page\"" if href == active else ""}>{label}</a>' for href, label in NAV
    )
    return f"""<header class="site-header">
  <div class="wrap">
    <a class="brand" href="index.html" aria-label="{esc(B['name'])} home">
      {LOGO}
      <span class="brand-name">WP Landscaping<small>&amp; Hardscaping · Auburn, AL</small></span>
    </a>
    <button class="nav-toggle" type="button" aria-expanded="false" aria-controls="site-nav">Menu</button>
    <nav class="nav" id="site-nav" aria-label="Main">
{links}
      <a class="nav-phone" href="tel:{PHONE_HREF}" data-phone data-phone-text="{{phone}}">{PHONE}</a>
      <a class="btn btn--straw" href="quote.html"{" aria-current=\"page\"" if active == "quote.html" else ""}>Get a free quote</a>
    </nav>
  </div>
</header>
<main id="main">
"""


def cta_band():
    return f"""<section class="cta-band" aria-labelledby="cta-h">
  <div class="wrap">
    <h2 id="cta-h">Tell us what you're picturing. We'll walk the yard for free.</h2>
    <div class="btn-row">
      <a class="btn btn--pine" href="quote.html">Get a free quote</a>
      <a class="btn btn--line" href="tel:{PHONE_HREF}" data-phone data-phone-text="Call {{phone}}">Call {PHONE}</a>
    </div>
  </div>
</section>
"""


def footer(scripts=""):
    svc = "\n".join(f'          <li><a href="services.html#{s["id"]}">{esc(s["name"])}</a></li>' for s in DATA["footerServices"])
    areas = "\n".join(f'          <li><a href="areas.html#{a["id"]}">{esc(a["name"])}</a></li>' for a in DATA["areas"][:6])
    return f"""</main>
<footer class="site-footer">
  <div class="wrap">
    <div class="foot-grid">
      <div>
        <a class="brand" href="index.html">{LOGO}<span class="brand-name">WP Landscaping<small>&amp; Hardscaping</small></span></a>
        <p style="margin-top:1rem">Landscaping, hardscaping and grounds care for Auburn, Opelika and Lake Martin.</p>
        <p><a href="tel:{PHONE_HREF}" data-phone data-phone-text="{{phone}}">{PHONE}</a><br>
        <a href="mailto:{EMAIL}" data-email>{EMAIL}</a><br>
        {esc(B['hours'])}</p>
      </div>
      <div>
        <h3>Services</h3>
        <ul>
{svc}
          <li><a href="services.html">All services</a></li>
        </ul>
      </div>
      <div>
        <h3>Service areas</h3>
        <ul>
{areas}
          <li><a href="areas.html">All areas</a></li>
        </ul>
      </div>
      <div>
        <h3>Company</h3>
        <ul>
          <li><a href="about.html">About</a></li>
          <li><a href="work.html">Our work</a></li>
          <li><a href="quote.html">Get a free quote</a></li>
          <li><a href="{esc(B['facebook'])}" rel="noopener">Facebook</a></li>
          <li><a href="{esc(B['instagram'])}" rel="noopener">Instagram</a></li>
        </ul>
      </div>
    </div>
    <div class="foot-base">
      <span>© <span data-year>2026</span> {esc(B['name'])}. Auburn, Alabama.</span>
      <a href="privacy.html">Privacy</a>
    </div>
  </div>
</footer>
<script src="js/config.js"></script>
<script src="js/site.js"></script>
{scripts}</body>
</html>
"""


# --------------------------------------------------------------------------
# The hero illustration: a section cut through a yard, lawn on the left and
# a patio build on the right, with every layer labelled. Layers are drawn
# from the clay up so the load animation "builds" the yard.
# --------------------------------------------------------------------------
SECTION_CUT = """<svg viewBox="0 0 1200 430" role="img" aria-labelledby="cut-title cut-desc">
  <title id="cut-title">Cross-section of a yard we build</title>
  <desc id="cut-desc">On the left, Bermuda sod and a pine straw bed over amended topsoil. In the middle, a gravel French drain. On the right, bluestone pavers on bedding sand over a compacted stone base and fabric, with a seat wall and path light. Everything sits on Alabama red clay.</desc>
  <defs>
    <pattern id="speck" width="22" height="18" patternUnits="userSpaceOnUse">
      <circle cx="4" cy="5" r="1.6" fill="#8a2f1c"/><circle cx="15" cy="13" r="1.2" fill="#c45a3d"/><circle cx="18" cy="3" r="0.9" fill="#8a2f1c"/>
    </pattern>
    <pattern id="gravel" width="16" height="12" patternUnits="userSpaceOnUse">
      <circle cx="3" cy="3" r="2.4" fill="#7d8078"/><circle cx="11" cy="7" r="2.8" fill="#b4b6ae"/><circle cx="5" cy="10" r="1.6" fill="#8f928a"/>
    </pattern>
    <pattern id="soil" width="18" height="14" patternUnits="userSpaceOnUse">
      <circle cx="4" cy="4" r="1.1" fill="#4c331f"/><circle cx="13" cy="10" r="1.4" fill="#83603f"/>
    </pattern>
    <pattern id="straw" width="14" height="8" patternUnits="userSpaceOnUse">
      <path d="M0 6l9-4M5 8l9-5" stroke="#9c7322" stroke-width="1.3"/>
    </pattern>
  </defs>

  <!-- 1. Alabama red clay -->
  <g class="stratum">
    <rect x="0" y="286" width="1200" height="144" fill="#a8432b"/>
    <rect x="0" y="286" width="1200" height="144" fill="url(#speck)"/>
  </g>
  <!-- 2. Topsoil (left) and fabric + compacted base (right) -->
  <g class="stratum">
    <rect x="0" y="206" width="560" height="80" fill="#6b4a2f"/>
    <rect x="0" y="206" width="560" height="80" fill="url(#soil)"/>
    <rect x="640" y="226" width="560" height="60" fill="#9a9c94"/>
    <rect x="640" y="226" width="560" height="60" fill="url(#gravel)"/>
    <line x1="640" y1="285" x2="1200" y2="285" stroke="#f2f3ee" stroke-width="2" stroke-dasharray="7 5"/>
  </g>
  <!-- 3. French drain trench -->
  <g class="stratum">
    <rect x="560" y="196" width="80" height="150" fill="#9a9c94"/>
    <rect x="560" y="196" width="80" height="150" fill="url(#gravel)"/>
    <circle cx="600" cy="318" r="17" fill="#1f2a25" stroke="#f2f3ee" stroke-width="3"/>
    <circle cx="593" cy="313" r="2" fill="#f2f3ee"/><circle cx="607" cy="313" r="2" fill="#f2f3ee"/><circle cx="600" cy="327" r="2" fill="#f2f3ee"/>
  </g>
  <!-- 4. Bedding sand -->
  <g class="stratum">
    <rect x="640" y="212" width="560" height="14" fill="#dcc88f"/>
  </g>
  <!-- 5. Pavers + seat wall -->
  <g class="stratum">
    <rect x="640" y="194" width="560" height="18" fill="#b9b4a6"/>
    <path d="M700 194v18M760 194v18M820 194v18M880 194v18M940 194v18M1000 194v18M1060 194v18M1120 194v18M1180 194v18" stroke="#7e7a70" stroke-width="2"/>
    <g fill="#c9c2b0" stroke="#7e7a70" stroke-width="2">
      <rect x="1040" y="164" width="60" height="30"/><rect x="1100" y="164" width="60" height="30"/>
      <rect x="1070" y="134" width="60" height="30"/><rect x="1130" y="134" width="40" height="30"/><rect x="1040" y="134" width="30" height="30"/>
      <rect x="1034" y="122" width="142" height="12" fill="#e2dccb"/>
    </g>
  </g>
  <!-- 6. Sod and pine straw -->
  <g class="stratum">
    <rect x="0" y="194" width="330" height="12" fill="#6fa640"/>
    <path d="M6 194l3-10 3 10M22 194l2-8 4 8M38 194l3-11 2 11M54 194l2-9 4 9M70 194l3-10 3 10M86 194l2-8 4 8M102 194l3-11 2 11M118 194l2-9 4 9M134 194l3-10 3 10M150 194l2-8 4 8M166 194l3-11 2 11M182 194l2-9 4 9M198 194l3-10 3 10M214 194l2-8 4 8M230 194l3-11 2 11M246 194l2-9 4 9M262 194l3-10 3 10M278 194l2-8 4 8M294 194l3-11 2 11M310 194l2-9 4 9" stroke="#8cc257" stroke-width="2" fill="none"/>
    <rect x="330" y="196" width="230" height="10" fill="#c99a35"/>
    <rect x="330" y="196" width="230" height="10" fill="url(#straw)"/>
    <rect x="560" y="192" width="80" height="4" fill="#7d8078"/>
  </g>
  <!-- 7. Plants, tree, light -->
  <g class="stratum">
    <rect x="132" y="96" width="12" height="98" fill="#4c331f"/>
    <circle cx="138" cy="78" r="46" fill="#2f6b3d"/><circle cx="104" cy="98" r="30" fill="#3f7f45"/><circle cx="172" cy="96" r="32" fill="#4e8f4c"/>
    <circle cx="380" cy="172" r="26" fill="#3f7f45"/><circle cx="440" cy="176" r="22" fill="#5d9a48"/><circle cx="500" cy="170" r="28" fill="#2f6b3d"/>
    <circle cx="410" cy="158" r="5" fill="#d4a23a"/><circle cx="470" cy="164" r="4" fill="#f0d79c"/><circle cx="512" cy="150" r="5" fill="#d4a23a"/>
    <rect x="684" y="150" width="5" height="44" fill="#1f2a25"/>
    <path d="M676 150h21l-5-10h-11z" fill="#1f2a25"/>
    <ellipse cx="686" cy="196" rx="36" ry="6" fill="#f0d79c" opacity="0.45"/>
  </g>

  <!-- Labels -->
  <g class="label">
    <line x1="60" y1="170" x2="60" y2="200"/><text x="22" y="160">Bermuda sod</text>
  </g>
  <g class="label">
    <line x1="440" y1="120" x2="440" y2="198"/><text x="392" y="110">Pine straw bed</text>
  </g>
  <g class="label label--minor">
    <line x1="686" y1="96" x2="686" y2="142"/><text x="640" y="86">Path light</text>
  </g>
  <g class="label">
    <line x1="900" y1="150" x2="900" y2="198"/><text x="830" y="140">Bluestone pavers</text>
  </g>
  <g class="label label--minor">
    <line x1="1105" y1="92" x2="1105" y2="120"/><text x="1062" y="82">Seat wall</text>
  </g>
  <g class="label">
    <line x1="80" y1="246" x2="80" y2="352"/><text x="22" y="372">Amended topsoil</text>
  </g>
  <g class="label">
    <line x1="600" y1="338" x2="600" y2="380"/><text x="548" y="402">French drain</text>
  </g>
  <g class="label label--minor">
    <line x1="760" y1="219" x2="760" y2="342"/><text x="712" y="362">1 in. bedding sand</text>
  </g>
  <g class="label">
    <line x1="960" y1="256" x2="960" y2="372"/><text x="900" y="392">6 in. compacted base</text>
  </g>
  <g class="label label--minor">
    <text x="300" y="412">Alabama red clay</text>
  </g>
</svg>"""


def ba_art(kind):
    """Before/after illustrations (stand-ins until real job photos exist)."""
    if kind == "before":
        return """<svg viewBox="0 0 800 450" preserveAspectRatio="xMidYMid slice" aria-hidden="true">
  <rect width="800" height="450" fill="#cdd9e0"/>
  <rect x="470" y="70" width="330" height="200" fill="#e7e2d6"/><rect x="470" y="60" width="330" height="14" fill="#7e7a70"/>
  <rect x="560" y="160" width="70" height="110" fill="#8a7c66"/>
  <path d="M0 270h800v180H0z" fill="#b5553a"/>
  <path d="M0 270c120-10 260 14 400 4s280 8 400-4v30H0z" fill="#9c4a33"/>
  <g fill="#7c8b4a"><ellipse cx="90" cy="300" rx="40" ry="10"/><ellipse cx="260" cy="330" rx="55" ry="12"/><ellipse cx="420" cy="310" rx="30" ry="8"/><ellipse cx="150" cy="390" rx="60" ry="12"/></g>
  <path d="M300 360c40-20 90-20 140 6" stroke="#7a2e1d" stroke-width="6" fill="none"/>
  <path d="M120 420c60-30 140-24 220 0" stroke="#7a2e1d" stroke-width="5" fill="none"/>
</svg>"""
    return """<svg viewBox="0 0 800 450" preserveAspectRatio="xMidYMid slice" aria-hidden="true">
  <rect width="800" height="450" fill="#cdd9e0"/>
  <rect x="470" y="70" width="330" height="200" fill="#e7e2d6"/><rect x="470" y="60" width="330" height="14" fill="#7e7a70"/>
  <rect x="560" y="160" width="70" height="110" fill="#8a7c66"/>
  <path d="M0 270h800v180H0z" fill="#6fa640"/>
  <path d="M430 270h370v180H330z" fill="#b9b4a6"/>
  <g stroke="#8e897d" stroke-width="2"><path d="M410 300h390M390 330h410M370 360h430M352 390h448M340 420h460"/><path d="M520 270l-40 180M640 270l-30 180M760 270l-20 180"/></g>
  <path d="M0 270h300c40 0 60 10 70 22L330 450H0z" fill="#5f9637" opacity="0.35"/>
  <path d="M0 278h420" stroke="#c99a35" stroke-width="16"/>
  <g fill="#2f6b3d"><circle cx="60" cy="262" r="26"/><circle cx="150" cy="258" r="30"/><circle cx="250" cy="262" r="24"/><circle cx="350" cy="260" r="28"/></g>
  <g fill="#d4a23a"><circle cx="150" cy="246" r="5"/><circle cx="350" cy="248" r="5"/></g>
  <rect x="640" y="226" width="140" height="44" fill="#c9c2b0" stroke="#7e7a70" stroke-width="2"/>
  <circle cx="420" cy="300" r="7" fill="#f0d79c"/><rect x="417" y="300" width="6" height="26" fill="#1f2a25"/>
</svg>"""


def ba_block(note):
    return f"""<div class="ba" style="--pos:50%">
  <div class="ba-layer ba-before">{ba_art("before")}</div>
  <div class="ba-layer ba-after">{ba_art("after")}</div>
  <span class="ba-tag ba-tag--before">Before</span><span class="ba-tag ba-tag--after">After</span>
  <input type="range" min="0" max="100" value="50" aria-label="Drag to compare before and after">
  <span class="ba-handle" aria-hidden="true"></span>
</div>
<p class="ba-note">{note}</p>
"""


def seasons_block():
    out = []
    for s in DATA["seasons"]:
        items = "".join(f"<li>{esc(i)}</li>" for i in s["items"])
        out.append(f"""<div class="season" data-season="{s['id']}">
      <span class="now-flag">Right now</span>
      <h3>{esc(s['name'])}</h3>
      <p class="months">{esc(s['months'])}</p>
      <ul>{items}</ul>
    </div>""")
    return '<div class="seasons">\n    ' + "\n    ".join(out) + "\n  </div>"


def faq_block(items):
    out = []
    for f in items:
        out.append(f"<details><summary>{esc(f['q'])}</summary><div><p>{f['a']}</p></div></details>")
    return '<div class="faq">\n' + "\n".join(out) + "\n</div>"


def faq_ld(items):
    import re
    def strip(s):
        return re.sub(r"<[^>]+>", "", s)
    return {
        "@context": "https://schema.org",
        "@type": "FAQPage",
        "mainEntity": [
            {"@type": "Question", "name": f["q"], "acceptedAnswer": {"@type": "Answer", "text": strip(f["a"])}} for f in items
        ],
    }


def business_ld():
    return {
        "@context": "https://schema.org",
        "@type": "HomeAndConstructionBusiness",
        "name": B["name"],
        "url": DOMAIN + "/",
        "telephone": PHONE_HREF,
        "email": EMAIL,
        "image": DOMAIN + "/img/og.png",
        "address": {"@type": "PostalAddress", "addressLocality": "Auburn", "addressRegion": "AL", "addressCountry": "US"},
        "areaServed": [a["name"] for a in DATA["areas"]],
        "openingHours": B["hoursSchema"],
        "sameAs": [B["facebook"], B["instagram"]],
    }


def ld(obj):
    return '<script type="application/ld+json">' + json.dumps(obj, ensure_ascii=False) + "</script>\n"


# --------------------------------------------------------------------------
# Pages
# --------------------------------------------------------------------------
def page_index():
    land = [s for g in DATA["serviceGroups"] if g["id"] in ("landscaping",) for s in g["services"]]
    hard = [s for g in DATA["serviceGroups"] if g["id"] in ("hardscaping", "systems") for s in g["services"]]
    li = lambda arr: "\n".join(f'          <li><a href="services.html#{s["id"]}">{esc(s["name"])}</a></li>' for s in arr)
    areas = "\n".join(
        f'        <li><a href="areas.html#{a["id"]}">{esc(a["name"])}<span>{esc(a["short"])}</span></a></li>' for a in DATA["areas"]
    )
    body = f"""<section class="hero" aria-labelledby="hero-h">
  <div class="wrap hero-copy">
    <h1 id="hero-h">Built from the clay up.</h1>
    <p class="lede">Landscaping and hardscaping for Auburn, Opelika and Lake Martin. One local crew designs it, builds it and keeps it looking right.</p>
    <div class="btn-row">
      <a class="btn btn--straw" href="quote.html">Plan my project</a>
      <a class="btn btn--line" href="tel:{PHONE_HREF}" data-phone data-phone-text="Call {{phone}}">Call {PHONE}</a>
    </div>
    <ul class="hero-facts">
      <li>Design in-house or from your designer's plans</li>
      <li>Free site walk and written quote</li>
      <li>Maintenance plans after every install</li>
    </ul>
  </div>
  <div class="wrap cut">
    {SECTION_CUT}
    <p class="cut-caption">What's under a yard we build. The layers you never see are the reason it still looks right in five years.</p>
  </div>
</section>

<section class="section" aria-labelledby="halves-h">
  <div class="wrap">
    <div class="section-head">
      <h2 id="halves-h">Soft ground and hard ground, one crew</h2>
      <p class="lede">Most companies do plants or stone. We do both, so the patio, the drainage under it and the beds around it are planned together.</p>
    </div>
    <div class="halves">
      <div class="half">
        <h2>Landscaping</h2>
        <p>Living things: lawns, beds, trees and the soil that feeds them.</p>
        <ul>
{li(land)}
        </ul>
        <a class="btn btn--pine" href="services.html#landscaping">See landscaping</a>
      </div>
      <div class="half">
        <h2>Hardscaping</h2>
        <p>Built things: patios, walls, kitchens, plus the water and light that run through them.</p>
        <ul>
{li(hard)}
        </ul>
        <a class="btn btn--pine" href="services.html#hardscaping">See hardscaping</a>
      </div>
    </div>
  </div>
</section>

<section class="section section--dark" aria-labelledby="process-h">
  <div class="wrap">
    <div class="section-head">
      <h2 id="process-h">How a project goes</h2>
      <p class="lede">Same four steps whether it's a sod job or a full backyard build.</p>
    </div>
    <ol class="steps">
      <li><h3>Site walk</h3><p>We walk the property with you, check grade, drainage and sun, and listen to what you want.</p></li>
      <li><h3>Plan</h3><p>We draw it up ourselves, or build straight from your designer's or architect's plans. You pick materials.</p></li>
      <li><h3>Build</h3><p>Our crew does the install, masonry and irrigation. You get updates at each stage, not silence.</p></li>
      <li><h3>Keep it up</h3><p>Optional maintenance plan so the new work gets mowed, trimmed, re-strawed and checked.</p></li>
    </ol>
  </div>
</section>

<section class="section" aria-labelledby="ba-h">
  <div class="wrap">
    <div class="section-head">
      <h2 id="ba-h">Drag to see the difference</h2>
      <p class="lede">Bare clay to a finished patio and lawn. Slide the handle.</p>
    </div>
    {ba_block("Illustration. Real before-and-after job photos go here.")}
  </div>
</section>

<section class="section section--tint" aria-labelledby="season-h">
  <div class="wrap">
    <div class="section-head">
      <h2 id="season-h">The East Alabama yard calendar</h2>
      <p class="lede">What to do when, so you book the right work at the right time.</p>
    </div>
    {seasons_block()}
  </div>
</section>

<section class="section" aria-labelledby="areas-h">
  <div class="wrap areas">
    <div>
      <h2 id="areas-h">Where we work</h2>
      <p class="lede">Based in Auburn. Out to Opelika, Lee County and the lake.</p>
      <p>Not sure if you're in range? <a href="tel:{PHONE_HREF}" data-phone data-phone-text="Call {{phone}}">Call {PHONE}</a> or put your address in the quote form and we'll tell you.</p>
    </div>
    <ul class="area-list">
{areas}
    </ul>
  </div>
</section>

<section class="section section--tint" aria-labelledby="reviews-h">
  <div class="wrap">
    <div class="section-head"><h2 id="reviews-h">What neighbors say</h2></div>
    <div class="reviews-empty">
      <p><strong>Google reviews will show here.</strong> Once the Google Business Profile is linked, the latest reviews load into this space automatically.</p>
      <a class="btn btn--pine" href="{esc(B['reviewUrl'])}" rel="noopener">Leave us a Google review</a>
    </div>
  </div>
</section>

<section class="section" aria-labelledby="faq-h">
  <div class="wrap">
    <div class="section-head"><h2 id="faq-h">Questions people ask</h2></div>
    {faq_block(DATA["faq"])}
  </div>
</section>
"""
    extra = ld(business_ld()) + ld(faq_ld(DATA["faq"]))
    return (
        head("WP Landscaping & Hardscaping | Auburn, Opelika & Lake Martin, AL",
             "Landscape design, installation, pavers, retaining walls, drainage, irrigation, lighting and maintenance in Auburn, Opelika and Lake Martin, Alabama. Free site walk and quote.",
             "index.html", extra)
        + header("index.html") + body + cta_band() + footer()
    )


def page_services():
    groups = []
    for g in DATA["serviceGroups"]:
        items = []
        for s in g["services"]:
            items.append(f"""<article class="svc" id="{s['id']}">
        <h3>{esc(s['name'])}</h3>
        <p>{s['desc']}</p>
        <a class="svc-link" href="{q(s['quote'])}">Get a quote for {esc(s['name'].lower())}</a>
      </article>""")
        groups.append(f"""<section class="svc-group" id="{g['id']}" aria-labelledby="{g['id']}-h">
    <h2 id="{g['id']}-h">{esc(g['name'])}</h2>
    <p>{esc(g['intro'])}</p>
    <div class="svc-list">
      {''.join(items)}
    </div>
  </section>""")
    body = f"""<div class="page-head">
  <div class="wrap">
    <p class="crumbs"><a href="index.html">Home</a> / Services</p>
    <h1>Services</h1>
    <p class="lede">Everything from a pine straw refresh to a full outdoor kitchen. If it's outside the house, ask us.</p>
  </div>
</div>
<div class="section"><div class="wrap">
  {''.join(groups)}
</div></div>
"""
    return head("Landscaping & Hardscaping Services | WP Landscaping, Auburn AL",
                "Landscape design and installation, sod, pine straw, pavers, retaining walls, masonry, outdoor kitchens, drainage, irrigation, lighting and maintenance in Auburn and Opelika, AL.",
                "services.html", ld(business_ld())) + header("services.html") + body + cta_band() + footer()


def page_work():
    cats = [("all", "All"), ("hardscape", "Hardscape"), ("landscape", "Landscape"), ("lighting", "Lighting"), ("maintenance", "Maintenance")]
    btns = "".join(f'<button type="button" data-filter="{c}" aria-pressed="{"true" if c == "all" else "false"}">{n}</button>' for c, n in cats)
    slots = "".join(
        f'<div class="slot" data-cat="{p["cat"]}"><strong>{esc(p["title"])}</strong><span>{esc(p["note"])}</span></div>' for p in DATA["work"]
    )
    body = f"""<div class="page-head">
  <div class="wrap">
    <p class="crumbs"><a href="index.html">Home</a> / Our work</p>
    <h1>Our work</h1>
    <p class="lede">Finished jobs around Auburn and the lake. Filter by type.</p>
  </div>
</div>
<section class="section" aria-labelledby="gal-h">
  <div class="wrap">
    <h2 id="gal-h" class="visually-hidden">Project gallery</h2>
    <div class="filters" role="group" aria-label="Filter projects">{btns}</div>
    <p id="gallery-status" class="visually-hidden" aria-live="polite"></p>
    <div class="gallery">{slots}</div>
  </div>
</section>
<section class="section section--tint" aria-labelledby="ba2-h">
  <div class="wrap">
    <div class="section-head"><h2 id="ba2-h">Before and after</h2></div>
    {ba_block("Illustration. Real before-and-after job photos go here.")}
  </div>
</section>
"""
    return head("Our Work | WP Landscaping & Hardscaping, Auburn AL",
                "Patios, retaining walls, landscape installs, lighting and maintenance projects by WP Landscaping & Hardscaping around Auburn, Opelika and Lake Martin.",
                "work.html") + header("work.html") + body + cta_band() + footer()


def page_areas():
    blocks = []
    for a in DATA["areas"]:
        bullets = "".join(f"<li>{esc(x)}</li>" for x in a["points"])
        blocks.append(f"""<section class="area-block" id="{a['id']}" aria-labelledby="{a['id']}-h">
      <div><h2 id="{a['id']}-h">{esc(a['name'])}</h2><p>{esc(a['short'])}</p></div>
      <div><p>{esc(a['body'])}</p><ul>{bullets}</ul></div>
    </section>""")
    body = f"""<div class="page-head">
  <div class="wrap">
    <p class="crumbs"><a href="index.html">Home</a> / Service areas</p>
    <h1>Service areas</h1>
    <p class="lede">Home base is Auburn. We cover Lee County, the towns around it and Lake Martin.</p>
  </div>
</div>
<div class="section" style="padding-top:1rem"><div class="wrap">
  {''.join(blocks)}
  <p style="margin-top:2rem">Don't see your town? <a href="quote.html">Send us your address</a> and we'll let you know.</p>
</div></div>
"""
    return head("Service Areas | Landscaping in Auburn, Opelika, Lake Martin & Lee County",
                "WP Landscaping & Hardscaping serves Auburn, Opelika, Lake Martin, Smiths Station, Tuskegee, Notasulga, Loachapoka and the Valley, Alabama.",
                "areas.html", ld(business_ld())) + header("areas.html") + body + cta_band() + footer()


def page_about():
    body = f"""<div class="page-head">
  <div class="wrap">
    <p class="crumbs"><a href="index.html">Home</a> / About</p>
    <h1>About WP</h1>
    <p class="lede">A young Auburn company that does the whole yard, start to finish.</p>
  </div>
</div>
<section class="section" aria-labelledby="story-h">
  <div class="wrap about-grid">
    <div class="slot portrait-slot"><strong>Photo of {esc(B['owner'])}</strong><span>Owner photo goes here</span></div>
    <div>
      <h2 id="story-h">Local, hands-on, and on the job site</h2>
      <p>{esc(B['name'])} is run by owner {esc(B['owner'])}, here in Auburn. When you call, you talk to the person who'll be on your property, not a call center.</p>
      <p>We started with lawns and beds and grew into patios, walls and drainage because customers kept asking for them, and because a patio is only as good as the ground under it. Doing both lets us plan the water, the stone and the plants together.</p>
      <ul class="promises">
        <li><strong>We answer the phone.</strong> Or call back the same business day.</li>
        <li><strong>Written quotes.</strong> Line by line, so you can see what you're paying for.</li>
        <li><strong>Updates while we build.</strong> You'll know what's happening each day of a project.</li>
        <li><strong>We come back.</strong> If something we built settles or fails, tell us and we'll fix it.</li>
      </ul>
    </div>
  </div>
</section>
"""
    return head("About | WP Landscaping & Hardscaping, Auburn AL",
                "Meet WP Landscaping & Hardscaping, an Auburn, Alabama landscaping and hardscaping company run by owner " + B["owner"] + ".",
                "about.html") + header("about.html") + body + cta_band() + footer()


def page_quote():
    all_services = [s["quote"] for g in DATA["serviceGroups"] for s in g["services"]]
    seen, uniq = set(), []
    for s in all_services:
        if s not in seen:
            seen.add(s); uniq.append(s)
    checks = "".join(f'<label class="check"><input type="checkbox" name="services" value="{esc(s)}">{esc(s)}</label>' for s in uniq)
    towns = "".join(f"<option>{esc(a['name'])}</option>" for a in DATA["areas"])
    body = f"""<div class="page-head">
  <div class="wrap">
    <p class="crumbs"><a href="index.html">Home</a> / Get a free quote</p>
    <h1>Plan your project</h1>
    <p class="lede">Rough out the cost with the planner, then send us the details. We'll call within one business day to set up a free site walk.</p>
  </div>
</div>

<section class="section" aria-labelledby="planner-h">
  <div class="wrap">
    <div class="section-head">
      <h2 id="planner-h">Cost planner</h2>
      <p>Tick what you're thinking about and set rough sizes. Not sure of a size? Leave the default.</p>
    </div>
    <div class="planner-grid">
      <div class="panel"><div class="planner-rows" id="planner-rows"></div></div>
      <aside class="panel total" aria-live="polite">
        <h3>Planning range</h3>
        <p class="range" id="planner-range">Pick a project</p>
        <ul id="planner-list"></ul>
        <p class="fine">A planning range for budgeting, not a quote. Access, slope, materials and drainage change the price. Your written quote comes after the site walk.</p>
        <a class="btn btn--straw" href="#quote-h" id="planner-to-form">Use this in my request</a>
      </aside>
    </div>
  </div>
</section>

<section class="section section--tint" aria-labelledby="quote-h">
  <div class="wrap" style="max-width:860px">
    <div class="section-head"><h2 id="quote-h" tabindex="-1">Request your free quote</h2></div>
    <div class="panel" id="quote-wrap">
      <ol class="form-steps" aria-label="Form progress">
        <li aria-current="step">Project</li><li>Property</li><li>Contact</li>
      </ol>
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
            <select id="q-plans" name="plans">
              <option value="">Choose one</option>
              <option>Yes, from a designer or architect</option>
              <option>Just a sketch or photos of ideas</option>
              <option>No, I'd like you to design it</option>
            </select>
          </div>
        </fieldset>

        <fieldset data-step="1" hidden>
          <legend tabindex="-1">About the property</legend>
          <div class="field">
            <label for="q-type">Property type</label>
            <select id="q-type" name="propertyType">
              <option>Home</option><option>Lake house</option><option>Business or office</option><option>HOA or common area</option><option>New construction</option>
            </select>
          </div>
          <div class="field">
            <label for="q-address">Street address</label>
            <span class="hint">So we can look at the lot before we come out.</span>
            <input type="text" id="q-address" name="address" autocomplete="street-address" required data-msg="Enter the street address of the property.">
            <span class="error" id="q-address-err"></span>
          </div>
          <div class="field-row">
            <div class="field">
              <label for="q-city">Town</label>
              <select id="q-city" name="city">{towns}<option>Somewhere else</option></select>
            </div>
            <div class="field">
              <label for="q-zip">ZIP code</label>
              <input type="text" id="q-zip" name="zip" inputmode="numeric" autocomplete="postal-code" maxlength="10" required data-msg="Enter a 5-digit ZIP code.">
              <span class="error" id="q-zip-err"></span>
            </div>
          </div>
          <div class="field-row">
            <div class="field">
              <label for="q-timeline">When do you want it done?</label>
              <select id="q-timeline" name="timeline">
                <option>As soon as possible</option><option>In the next 1 to 3 months</option><option>This season</option><option>Just planning ahead</option>
              </select>
            </div>
            <div class="field">
              <label for="q-budget">Rough budget</label>
              <select id="q-budget" name="budget">
                <option>Not sure yet</option><option>Under $2,500</option><option>$2,500 to $10,000</option><option>$10,000 to $25,000</option><option>$25,000 to $50,000</option><option>Over $50,000</option>
              </select>
            </div>
          </div>
        </fieldset>

        <fieldset data-step="2" hidden>
          <legend tabindex="-1">How do we reach you?</legend>
          <div class="field">
            <label for="q-name">Your name</label>
            <input type="text" id="q-name" name="name" autocomplete="name" required data-msg="Enter your name.">
            <span class="error" id="q-name-err"></span>
          </div>
          <div class="field-row">
            <div class="field">
              <label for="q-phone">Phone</label>
              <input type="tel" id="q-phone" name="phone" autocomplete="tel" required data-msg="Enter a phone number we can call.">
              <span class="error" id="q-phone-err"></span>
            </div>
            <div class="field">
              <label for="q-email">Email</label>
              <input type="email" id="q-email" name="email" autocomplete="email" required data-msg="Enter your email.">
              <span class="error" id="q-email-err"></span>
            </div>
          </div>
          <div class="field">
            <label for="q-pref">Best way to reach you</label>
            <select id="q-pref" name="contactPref"><option>Call</option><option>Text</option><option>Email</option></select>
          </div>
          <div class="field">
            <label for="q-message">Anything else we should know?</label>
            <textarea id="q-message" name="message" placeholder="Gate code, dogs, problem areas, a photo you saw that you liked..."></textarea>
          </div>
          <div class="field">
            <label for="q-photos">Photos of the area (optional)</label>
            <input type="file" id="q-photos" name="photos" accept="image/*" multiple>
          </div>
          <div class="hp" aria-hidden="true"><label for="q-company">Company</label><input type="text" id="q-company" name="company" tabindex="-1" autocomplete="off"></div>
        </fieldset>

        <div class="form-nav">
          <button type="button" class="btn btn--line" id="q-back" hidden>Back</button>
          <button type="button" class="btn btn--pine" id="q-next">Next</button>
          <button type="submit" class="btn btn--straw" id="q-submit" hidden>Send my request</button>
        </div>
        <p class="form-status" id="q-status" role="status"></p>
      </form>
    </div>
    <p style="margin-top:1.25rem">Rather talk? <a href="tel:{PHONE_HREF}" data-phone data-phone-text="Call {{phone}}">Call {PHONE}</a>.</p>
  </div>
</section>
"""
    return head("Free Quote & Cost Planner | WP Landscaping & Hardscaping, Auburn AL",
                "Plan the cost of a patio, retaining wall, sod, drainage, irrigation or lighting project and request a free quote from WP Landscaping & Hardscaping in Auburn, AL.",
                "quote.html") + header("quote.html") + body + footer('<script src="js/quote.js"></script>\n')


def page_privacy():
    body = f"""<div class="page-head"><div class="wrap"><p class="crumbs"><a href="index.html">Home</a> / Privacy</p><h1>Privacy</h1></div></div>
<div class="section"><div class="wrap legal">
  <p>This page explains what happens to the information you give us on this website.</p>
  <h2>What we collect</h2>
  <p>When you send a quote request we receive what you type in the form: your name, phone, email, property address and project details, plus any photos you attach. The cost planner saves your selections in your own browser so they're still there if you come back; that data stays on your device.</p>
  <h2>How we use it</h2>
  <p>Only to answer your request, schedule a site walk, quote and do the work. We don't sell or share your information with marketers.</p>
  <h2>Removing your information</h2>
  <p>Email <a href="mailto:{EMAIL}" data-email>{EMAIL}</a> and we'll delete what we have.</p>
</div></div>
"""
    return head("Privacy | WP Landscaping & Hardscaping", "How WP Landscaping & Hardscaping handles information sent through this website.", "privacy.html") + header("") + body + footer()


def page_404():
    body = """<div class="page-head"><div class="wrap"><h1>That page isn't here</h1>
<p class="lede">The link may be old. Try the home page or the services list.</p>
<div class="btn-row" style="margin-top:1.5rem"><a class="btn btn--straw" href="index.html">Go to home</a><a class="btn btn--line" href="services.html">See services</a></div></div></div>
"""
    return head("Page not found | WP Landscaping & Hardscaping", "Page not found.", "404.html") + header("") + body + footer()


PAGES = {
    "index.html": page_index,
    "services.html": page_services,
    "work.html": page_work,
    "areas.html": page_areas,
    "about.html": page_about,
    "quote.html": page_quote,
    "privacy.html": page_privacy,
    "404.html": page_404,
}

if __name__ == "__main__":
    for name, fn in PAGES.items():
        (SITE / name).write_text(fn(), encoding="utf-8")
    urls = "".join(f"  <url><loc>{DOMAIN}/{'' if n == 'index.html' else n}</loc></url>\n" for n in PAGES if n not in ("404.html",))
    (SITE / "sitemap.xml").write_text(f'<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n{urls}</urlset>\n', encoding="utf-8")
    (SITE / "robots.txt").write_text(f"User-agent: *\nAllow: /\nSitemap: {DOMAIN}/sitemap.xml\n", encoding="utf-8")
    (SITE / "img" / "favicon.svg").write_text(LOGO.replace(' class="brand-mark"', ' xmlns="http://www.w3.org/2000/svg"').replace(' aria-hidden="true"', ""), encoding="utf-8")
    print("built", len(PAGES), "pages into", SITE)
