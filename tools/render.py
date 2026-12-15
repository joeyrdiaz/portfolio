"""Render tools/template.html into index.html and refresh tools/og.html.

Run from the repo root:

    python3 tools/render.py

The DS portfolio template is static copy. Edit tools/template.html, then re run.
"""
import os
from datetime import date

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)


def main():
    template_path = os.path.join(HERE, "template.html")
    html = open(template_path, encoding="utf-8").read()
    year = str(date.today().year)
    html = html.replace("{{year}}", year)
    out = os.path.join(ROOT, "index.html")
    with open(out, "w", encoding="utf-8") as handle:
        handle.write(html)
    print(f"Wrote {out}")

    og_template = os.path.join(HERE, "og_template.html")
    if os.path.exists(og_template):
        og = open(og_template, encoding="utf-8").read()
        og = og.replace("{{year}}", year)
        og_out = os.path.join(HERE, "og.html")
        with open(og_out, "w", encoding="utf-8") as handle:
            handle.write(og)
        print(f"Wrote {og_out}")


if __name__ == "__main__":
    main()
