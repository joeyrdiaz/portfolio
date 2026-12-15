# Joey Diaz portfolio

Live site: https://joeyrdiaz.github.io/portfolio/

A research style Data Scientist portfolio for Joey Diaz in Austin TX. Sage paper ground, Newsreader + Source Sans + JetBrains Mono, project map animation, and SVG charts for each case study. Resume at `resume.html` uses the same system.

Static HTML. Local fonts in `assets/fonts/`. No framework. No trackers.

## Preview

```
python3 -m http.server 43123
```

## Commands

```
python3 tools/render.py
node tests/portfolio.test.js
python3 tools/check_deploy.py
```

Edit `tools/template.html`, then render.

## Featured projects

* https://github.com/joeyrdiaz/credit-risk-threshold
* https://github.com/joeyrdiaz/austin-str-rents
* https://github.com/joeyrdiaz/housing-credit-rag
