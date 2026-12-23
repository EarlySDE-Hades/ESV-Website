"""Vercel's build step (run by tools/deploy.sh): builds every page, then copies only the public files into public/.

This is what lets a content change go live on its own: Ecosystem (Admin > Website) commits a data file, and
Vercel builds the pages from it. If the build fails, Vercel keeps serving the previous version of the site.
Nothing here is needed to work on the site; use tools/build.py and tools/serve.py for that.
"""
import runpy
import shutil
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "public"
FOLDERS = ("assets", "css", "js")
FILES = ("favicon.ico", "favicon.svg", "robots.txt", "site.webmanifest", "sitemap.xml")

runpy.run_path(str(ROOT / "tools/build.py"))

shutil.rmtree(OUT, ignore_errors=True)
OUT.mkdir()
for name in FOLDERS:
    shutil.copytree(ROOT / name, OUT / name)
for path in [*ROOT.glob("*.html"), *(ROOT / f for f in FILES)]:
    shutil.copy2(path, OUT / path.name)
print("copied the site to public/")
