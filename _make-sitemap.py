"""Rebuild sitemap.xml from every published HTML page. Run from the repo root:  python3 _make-sitemap.py"""
import pathlib, subprocess, datetime

SITE = "https://temirkhansmagulov.github.io"
SKIP = set()  # folder names to leave out of the sitemap, e.g. {"colors"}
root = pathlib.Path(__file__).parent

def last_modified(p):
    out = subprocess.run(["git", "log", "-1", "--format=%cs", "--", str(p)], cwd=root, capture_output=True, text=True).stdout.strip()
    return out or datetime.date.today().isoformat()

urls = []
for p in sorted(root.rglob("*.html")):
    rel = p.relative_to(root)
    if any(part.startswith((".", "_")) or part in SKIP for part in rel.parts):
        continue
    if rel.name == "404.html" or "<!-- REDIRECT" in p.read_text(encoding="utf-8")[:400]:
        continue  # moved pages only forward to their new address
    path = "/" + str(rel.as_posix())
    if path.endswith("index.html"):
        path = path[: -len("index.html")]
    urls.append(f"  <url><loc>{SITE}{path}</loc><lastmod>{last_modified(p)}</lastmod></url>")

xml = '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' + "\n".join(urls) + "\n</urlset>\n"
(root / "sitemap.xml").write_text(xml, encoding="utf-8")
print(f"sitemap.xml: {len(urls)} pages")
