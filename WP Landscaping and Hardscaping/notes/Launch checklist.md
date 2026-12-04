---
title: Launch checklist
date: 2026-12-04
tags: [wp-landscaping, todo]
---

# Launch checklist

Nothing below is confirmed. Each item is a placeholder in the site until the owner gives the real answer.

## Business facts (edit `build/site.json` and `site/js/config.js`, then run `python3 build/build.py`)

- [ ] Exact business name: "WP Landscaping & Hardscaping" or "WP Landscaping"
- [ ] Phone number. The site shows (334) 555-0142, which is a dummy 555 number.
- [ ] Email address and domain. The site uses wplandscapingal.com, which is not registered for him.
- [ ] Hours
- [ ] Owner name as he wants it shown (About page says "William Johnson")
- [ ] Facebook, Instagram and Google review links (currently point at the bare sites)
- [ ] Which services he actually offers. Remove any he doesn't do (outdoor kitchens, irrigation, tree removal and masonry are the most likely to cut).
- [ ] Which towns he actually covers
- [ ] Planner price ranges in `site/js/config.js`. They are rough planning numbers, not his prices.

## Before saying licensed or insured

The site makes no licensing or insurance claims yet. Check what he holds before adding any: Alabama requires state licensing for some landscape work, and larger hardscape jobs can need a contractor's license. Add the claims and license numbers only once confirmed.

## Content

- [ ] Replace the Unsplash stand-in photos in `site/img/` with real WP job photos (same file names), including a real before/after pair, then remove the "Example photos" notes
- [ ] Logo: the site uses a placeholder "WP" mark
- [ ] Google Business Profile, then put the review widget in the "What neighbors say" section

## Going live

- [ ] Quote form delivery: set `formEndpoint` in `site/js/config.js` (a free Formspree form is easiest) so requests and photos go to his inbox. Without it the form opens the customer's email app.
- [ ] Hosting: Netlify, Cloudflare Pages or GitHub Pages all host this folder as-is
- [ ] Update `domain` in `build/site.json`, rebuild, and submit `sitemap.xml` in Google Search Console

Related: [Site build notes](Site%20build%20notes.md), [Business research log](Business%20research%20log.md)
