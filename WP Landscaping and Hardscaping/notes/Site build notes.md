---
title: Site build notes
date: 2026-12-04
tags: [wp-landscaping, website]
---

# Site build notes

## Pages

`site/` is a plain static site: HTML, CSS and JavaScript, no framework, no build step needed to host it.

- `index.html`: home. Section-cut hero, landscaping and hardscaping split, process, before/after, yard calendar, areas, reviews, FAQ.
- `services.html`: 18 services in four groups, each with a "Get a quote" link that pre-ticks it on the form.
- `work.html`: filterable gallery (photo slots) and before/after.
- `areas.html`: a section per town.
- `about.html`: owner and promises.
- `quote.html`: cost planner and three-step quote form.
- `privacy.html`, `404.html`, `sitemap.xml`, `robots.txt`.

## Design

- Colours from the job site: loblolly pine green `#173a2f`, Bermuda sod `#6fa640`, pine straw gold `#d4a23a`, chert `#f2f3ee`, and Alabama red clay `#a8432b` used only in the illustrations.
- Type: Archivo, with its wide width for headlines.
- The one bold element is the hero: a cut through a yard showing sod, topsoil, pine straw, a French drain, pavers, bedding sand, compacted base and red clay, each labelled. The layers settle in from the clay up when the page loads; the animation is off for people who turn off motion.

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
- Gallery filter, keyboard control of the before/after slider, current-season highlight

Related: [Competitor comparison](Competitor%20comparison.md), [Launch checklist](Launch%20checklist.md)
