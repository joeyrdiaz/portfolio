# Joey Diaz portfolio

Live site: https://joeyrdiaz.github.io/portfolio/

One page Data Scientist portfolio for Joey Diaz in Austin TX. It features three public proof projects (credit risk modeling, causal evaluation, applied AI with evals), plus a one page HTML resume at `resume.html`. The page is static: `index.html` at the repo root, no framework, no build step beyond `tools/render.py`, no trackers, and no third party fonts. System fonts only. The page does not call the network except for outbound links to Joey’s GitHub, LinkedIn, and email.

The design keeps the prior light and dark palettes, warm orange accent, and motion: sections fade up on scroll, hero metrics drift with the pointer, and reduced motion turns effects off.

`index.html` is rendered from `tools/template.html` by `tools/render.py`. Edit the template, then re run the renderer.

## Preview locally

Open `index.html` or `resume.html` in a browser.

Or:

```
python3 -m http.server 43123
```

Then open `http://127.0.0.1:43123`.

## What is in the repo

* `index.html` is the rendered portfolio page.
* `resume.html` is the one page resume (print to PDF from the browser for ATS friendly delivery).
* `404.html` is the missing page in the same visual style.
* `favicon.svg` is the tab icon.
* `assets/og.png` is the share image (1200 by 630). Source layout is `tools/og_template.html`.
* `robots.txt` and `.nojekyll` are for GitHub Pages.
* `tools/render.py` copies the template into `index.html`.
* `tools/check_deploy.py` runs pre publish checks.
* `tests/portfolio.test.js` checks DS positioning and required links.

## Featured projects

* https://github.com/joeyrdiaz/credit-risk-threshold
* https://github.com/joeyrdiaz/austin-str-rents
* https://github.com/joeyrdiaz/housing-credit-rag

## Before you publish

1. Run `python3 tools/render.py`
2. Run `node tests/portfolio.test.js`
3. Run `python3 tools/check_deploy.py`
4. Print `resume.html` to PDF and skim both pages on a phone.

Do not reinstate home services, Jobber, or QuickBooks hero copy on this site. Do not invent employer metrics.
