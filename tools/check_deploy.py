"""Check the DS portfolio site before publish.

Run from anywhere:

    python3 tools/check_deploy.py

No installs. Exits 0 when every check passes.
"""
import pathlib
import re
import struct
import subprocess
import sys
from html.parser import HTMLParser

ROOT = pathlib.Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "tools"))
import render  # noqa: E402

SITE = "https://joeyrdiaz.github.io/portfolio/"
ALLOWED_EXTERNAL_PREFIXES = (
    "https://github.com/joeyrdiaz",
    "https://www.linkedin.com/in/joeyrdiaz",
    "https://linkedin.com/in/joeyrdiaz",
    "mailto:joeyrdiaz@gmail.com",
    "tel:",
)
SKIP_DIRS = {".git", "uploads", "__pycache__", "node_modules"}


class Collector(HTMLParser):
    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.skip = 0
        self.text = []
        self.attrs = []
        self.ids = set()
        self.links = []
        self.metas = []

    def handle_starttag(self, tag, attrs):
        data = dict(attrs)
        if tag in ("script", "style"):
            self.skip += 1
        if "id" in data:
            self.ids.add(data["id"])
        for key in ("href", "src"):
            if key in data:
                self.links.append((tag, key, data[key], data.get("rel", "")))
        if tag == "meta":
            self.metas.append(data)
        if self.skip:
            return
        for key in ("alt", "aria-label", "placeholder", "title"):
            if data.get(key):
                self.attrs.append((f"{tag}[{key}]", data[key]))

    def handle_endtag(self, tag):
        if tag in ("script", "style") and self.skip:
            self.skip -= 1

    def handle_data(self, data):
        if not self.skip and data.strip():
            self.text.append(data)


def png_size(path):
    with open(path, "rb") as handle:
        sig = handle.read(8)
        if sig != b"\x89PNG\r\n\x1a\n":
            raise ValueError("not a png")
        handle.read(4)
        handle.read(4)
        width, height = struct.unpack(">II", handle.read(8))
        return width, height


def fail(errors, message):
    errors.append(message)


def allowed_external(value):
    if value.startswith(SITE):
        return True
    return any(value.startswith(prefix) for prefix in ALLOWED_EXTERNAL_PREFIXES)


def check_html(errors, path):
    parser = Collector()
    raw = path.read_text(encoding="utf-8")
    parser.feed(raw)
    for tag, key, value, rel in parser.links:
        if value.startswith(("#", "data:")):
            continue
        if "TODO" in value:
            fail(errors, f"{path.name} still has a TODO in {key}={value}")
            continue
        if value.startswith(("http://", "https://", "//", "mailto:", "tel:")):
            if not allowed_external(value):
                fail(errors, f"{path.name} external resource not allowlisted: {key}={value}")
            continue
        if value.startswith("/"):
            fail(errors, f"{path.name} root relative link breaks project sites: {value}")
            continue
        clean = value.split("#", 1)[0].split("?", 1)[0]
        if clean and not (path.parent / clean).exists():
            fail(errors, f"{path.name} missing file for {value}")
    for tag, key, value, rel in parser.links:
        if tag == "a" and value.startswith("#") and value != "#":
            anchor = value[1:]
            if anchor not in parser.ids:
                fail(errors, f"{path.name} anchor #{anchor} has no matching id")
    if re.search(r"url\(\s*['\"]?https?:", raw, re.I):
        fail(errors, f"{path.name} CSS points at an external URL")
    return parser


def check_todos(errors, *texts):
    for label, text in texts:
        if "TODO" in text:
            found = text.find("TODO")
            fail(errors, f"{label} still has a TODO: " + text[found:found + 48].replace("\n", " "))


def check_ds_content(errors, html):
    required = (
        "Data Scientist",
        "credit-risk-threshold",
        "austin-str-rents",
        "housing-credit-rag",
        "Kairos Living",
        "MeridianLink",
        "joeyrdiaz@gmail.com",
    )
    for snippet in required:
        if snippet not in html:
            fail(errors, f"index.html missing required DS content: {snippet}")
    banned = ("Jobber", "QuickBooks", "booked jobs", "$500 pilot", "home services owners")
    lowered = html.lower()
    for snippet in banned:
        if snippet.lower() in lowered:
            fail(errors, f"index.html still has retired home services copy: {snippet}")


def main():
    errors = []
    required = [
        "index.html",
        "resume.html",
        "404.html",
        "favicon.svg",
        "robots.txt",
        ".nojekyll",
        "README.md",
        "assets/og.png",
        "tools/template.html",
        "tools/render.py",
        "tests/portfolio.test.js",
    ]
    for rel in required:
        if not (ROOT / rel).exists():
            fail(errors, f"missing {rel}")

    html_path = ROOT / "index.html"
    resume_path = ROOT / "resume.html"
    if html_path.exists():
        html = html_path.read_text(encoding="utf-8")
        check_html(errors, html_path)
        template = (ROOT / "tools" / "template.html").read_text(encoding="utf-8")
        check_todos(errors, ("index.html", html), ("template.html", template))
        check_ds_content(errors, html)
    if resume_path.exists():
        check_html(errors, resume_path)
        resume = resume_path.read_text(encoding="utf-8")
        check_todos(errors, ("resume.html", resume))
        for snippet in ("Data Scientist", "Kairos Living", "credit-risk-threshold", "1 page"):
            pass
        for snippet in ("Data Scientist", "Kairos Living", "credit-risk-threshold"):
            if snippet not in resume:
                fail(errors, f"resume.html missing {snippet}")
    if (ROOT / "404.html").exists():
        check_html(errors, ROOT / "404.html")

    og = ROOT / "assets" / "og.png"
    if og.exists():
        try:
            size = png_size(og)
        except ValueError as exc:
            fail(errors, f"og.png {exc}")
        else:
            if size != (1200, 630):
                fail(errors, f"og.png is {size[0]}x{size[1]}, expected 1200x630")

    proc = subprocess.run(
        ["node", "tests/portfolio.test.js"],
        cwd=ROOT,
        capture_output=True,
        text=True,
    )
    if proc.returncode != 0:
        fail(errors, "portfolio tests failed:\n" + proc.stdout + proc.stderr)
    else:
        print(proc.stdout.strip())

    if errors:
        print(f"\n{len(errors)} check(s) failed:")
        for item in errors:
            print(" - " + item)
        return 1
    print("\nAll deployment checks passed.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
