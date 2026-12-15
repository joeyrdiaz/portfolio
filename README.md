# Joey Diaz portfolio

Live site: https://joeyrdiaz.github.io/portfolio/

A quiet, professional Data Scientist portfolio for Joey Diaz in Austin TX. It features three public proof projects and a one page resume at `resume.html`.

The site is static HTML with local fonts in `assets/fonts/`. No framework, no trackers, no third party network calls for styling. Outbound links go only to Joey’s GitHub, LinkedIn, and email.

Light theme is the primary design: cool paper background, teal accent, warm secondary wash. Dark mode uses slate navy rather than pure black.

## Preview

```
python3 -m http.server 43123
```

Open `http://127.0.0.1:43123`.

## Commands

```
python3 tools/render.py
node tests/portfolio.test.js
python3 tools/check_deploy.py
```

Edit copy in `tools/template.html`, then run the renderer.

## Featured projects

* https://github.com/joeyrdiaz/credit-risk-threshold
* https://github.com/joeyrdiaz/austin-str-rents
* https://github.com/joeyrdiaz/housing-credit-rag
