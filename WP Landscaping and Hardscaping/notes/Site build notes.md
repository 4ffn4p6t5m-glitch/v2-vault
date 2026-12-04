---
title: Site build notes
date: 2026-12-04
tags: [wp-landscaping, website]
---

# Site build notes

## Pages

`site/` is a plain static site: HTML, CSS and JavaScript, no framework, no build step needed to host it.

- `index.html`: home. Full-photo hero with call buttons and a trust row, 8 service photo cards, about split, stats band, 3-step process, project photo grid, cost planner promo, Google review cards, yard calendar, service areas with map, FAQ, photo call-to-action, dark footer, and a fixed Call / Estimate bar on phones.
- `services.html`: 18 services in four groups, each with a "Get a quote" link that pre-ticks it on the form.
- `work.html`: filterable photo gallery and a before/after photo pair.
- `areas.html`: a section per town.
- `about.html`: owner and promises.
- `quote.html`: cost planner and three-step quote form.
- `privacy.html`, `404.html`, `sitemap.xml`, `robots.txt`.

## Design

- Redesigned on 4 December 2026 to match the look and layout of rivalslandscaping.com and ulchmulch.com: photo-led, white header with a gold estimate button, green and gold palette, rounded photo cards.
- Colours: green `#1f4d2e`, dark green `#143521`, gold `#c9a24a`, soft background `#f4f6f1`.
- Type: Montserrat for headings, Inter for body text.
- Photos in `site/img/` are free Unsplash stock photos used as stand-ins. Every gallery has an "Example photos" note. Replace them with real WP job photos before launch, keeping the same file names.

## Editing

1. Business facts and all text live in `build/site.json`. Contact details and planner prices also live in `site/js/config.js`.
2. Run `python3 build/build.py` to rebuild the HTML pages.
3. CSS is `site/css/site.css`; behaviour is `site/js/site.js` and `site/js/quote.js`.

## Quote form

- Without a form endpoint: it checks every field, then opens the customer's email app with the request filled in and shows a confirmation with a copy of what was sent.
- With `formEndpoint` set (Formspree or similar): it posts the form, photos included, shows a confirmation, and shows a clear error with the phone number if sending fails.
- A hidden honeypot field stops simple spam bots.

## Test results (4 December 2026)

Headless Chromium, desktop 1366 px and phone 390 px, all passed:

- All 8 pages load with no JavaScript errors
- Every internal link and `#anchor` resolves
- No sideways scrolling on phone width
- Mobile menu opens and closes (Escape closes it too)
- Planner maths (400 sq ft patio = $6,400 to $12,000) and carry-over into the form
- Service deep links pre-tick the right box
- Validation: no service picked, missing address, bad ZIP, bad email
- Email fallback, form-service success, and form-service failure paths
- Gallery filter, before/after photos load, current-season highlight
- Every image on every page loads (no broken photos)
- Quote form shows only the right buttons on each step

Related: [Competitor comparison](Competitor%20comparison.md), [Launch checklist](Launch%20checklist.md)
