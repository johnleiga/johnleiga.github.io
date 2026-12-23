"""Run python3 .github/scripts/check_site.py from the repository root. No dependencies."""

import re
import sys
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import unquote, urlsplit

ROOT = Path(__file__).resolve().parents[2]
ORIGIN = "https://johnleiga.github.io/"
files = {p.relative_to(ROOT).as_posix() for p in ROOT.rglob("*")
         if ".git" not in p.parts and p.is_file()}
errors = []
links = []
ids = {}


class Page(HTMLParser):
    def __init__(self, path):
        super().__init__()
        self.path = path
        self.h1 = 0
        ids[path] = set()

    def handle_starttag(self, tag, attrs):
        a = dict(attrs)
        if tag == "h1":
            self.h1 += 1
        if "id" in a:
            if a["id"] in ids[self.path]:
                errors.append(f"{self.path}: duplicate id {a['id']}")
            ids[self.path].add(a["id"])
        if tag == "img" and not {"alt", "src", "width", "height"} <= a.keys():
            errors.append(f"{self.path}: image needs alt, src and dimensions")
        for key in ("src", "href"):
            if key in a:
                links.append((self.path, a[key]))
        for item in a.get("srcset", "").split(","):
            if item.strip():
                links.append((self.path, item.split()[0]))
        if a.get("property") in ("og:image", "og:url"):
            links.append((self.path, a["content"]))
        for key in ("aria-controls", "aria-labelledby"):
            links.extend((self.path, "#" + name) for name in a.get(key, "").split())


for path in sorted(files):
    if path.endswith(".html"):
        page = Page(path)
        page.feed((ROOT / path).read_text(encoding="utf-8"))
        if page.h1 != 1:
            errors.append(f"{path}: expected one h1")
    if path.endswith(".css"):
        css = (ROOT / path).read_text(encoding="utf-8")
        links.extend((path, ref.strip(" '\"")) for ref in re.findall(r"url\((.*?)\)", css))

local = 0
for source, ref in links:
    url = urlsplit(ref)
    if url.scheme or url.netloc:
        if not ref.startswith(ORIGIN):
            continue
    local += 1
    if not ref or ref == "#":
        errors.append(f"{source}: empty destination")
        continue
    base = ROOT if url.netloc or url.path.startswith("/") else (ROOT / source).parent
    if url.path:
        target = base / unquote(url.path.lstrip("/"))
    else:
        target = ROOT / ("index.html" if url.netloc else source)
    if target.is_dir():
        target /= "index.html"
    try:
        name = target.resolve().relative_to(ROOT).as_posix()
    except ValueError:
        errors.append(f"{source}: outside site {ref}")
        continue
    if name not in files or (url.fragment and unquote(url.fragment) not in ids.get(name, set())):
        errors.append(f"{source}: missing or incorrect case {ref}")

if errors:
    sys.exit("\n".join(errors))
print(f"Checked {len(ids)} pages and {local} local references.")
