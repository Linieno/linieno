"""Checks for the static website, run in CI on every pull request.

- every .html file parses, has <html lang>, a <title> and a meta description
- no inline style="" or <script> (the Content-Security-Policy in _headers forbids them)
- every local link, stylesheet, font and image points at a file that exists
- nothing is loaded from another website (only links to other sites are allowed)

    python3 tools/check_site.py website/public
"""
import html.parser, pathlib, re, sys
from urllib.parse import urlparse

root = pathlib.Path(sys.argv[1] if len(sys.argv) > 1 else "website/public")
errors = []

class Page(html.parser.HTMLParser):
    def __init__(self, path):
        super().__init__(); self.path = path; self.lang = False; self.title = False; self.desc = False; self.refs = []
    def handle_starttag(self, tag, attrs):
        a = dict(attrs)
        if tag == "html" and a.get("lang"): self.lang = True
        if tag == "title": self.title = True
        if tag == "meta" and a.get("name") == "description" and a.get("content"): self.desc = True
        if "style" in a: errors.append(f"{self.path}: inline style on <{tag}>")
        if tag == "script": errors.append(f"{self.path}: <script> not allowed")
        for key in ("src", "href"):
            v = a.get(key)
            if not v: continue
            loads = tag in ("img", "script", "source") or (tag == "link" and a.get("rel") not in ("canonical",))
            self.refs.append((tag, v, loads))

def local_file(ref):
    p = urlparse(ref).path
    if not p or p == "/": return root / "index.html"
    f = root / p.lstrip("/")
    return f if f.suffix else f.with_suffix(".html")

for page in sorted(root.rglob("*.html")):
    parser = Page(page.relative_to(root)); parser.feed(page.read_text(encoding="utf-8"))
    for ok, what in ((parser.lang, "<html lang>"), (parser.title, "<title>"), (parser.desc, "meta description")):
        if not ok: errors.append(f"{parser.path}: missing {what}")
    for tag, ref, loads in parser.refs:
        u = urlparse(ref)
        if u.scheme in ("mailto",) or ref.startswith("#"): continue
        if u.scheme in ("http", "https"):
            if loads and u.netloc != "linieno.com": errors.append(f"{parser.path}: loads from another site: {ref}")
            continue
        if not local_file(ref).exists(): errors.append(f"{parser.path}: broken link {ref}")

for css in root.rglob("*.css"):
    for ref in re.findall(r"url\(\"?([^\")]+)\"?\)", css.read_text(encoding="utf-8")):
        if ref.startswith(("http:", "https:")): errors.append(f"{css.relative_to(root)}: loads from another site: {ref}")
        elif not (root / ref.lstrip("/")).exists(): errors.append(f"{css.relative_to(root)}: missing {ref}")

print("\n".join(errors) if errors else f"OK: {len(list(root.rglob('*.html')))} pages checked")
sys.exit(1 if errors else 0)
