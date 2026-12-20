#!/usr/bin/env python3
"""
Moves the case study pages onto the new design: the sidebar is swapped for the
shared header, light becomes the default theme, and site.css is loaded.
Safe to run more than once. Run after build.py if you regenerate the pages.

Run:  python3 _build/restyle.py
"""
import pathlib, re, sys
sys.path.insert(0, str(pathlib.Path(__file__).parent))
from shared import header, THEME_INIT

ROOT = pathlib.Path(__file__).resolve().parent.parent
PAGES = ["airhint", "publicis", "disney", "synetech", "research", "research-booking", "content", "skills", "about"]

for name in PAGES:
    p = ROOT / f"{name}.html"
    s = p.read_text()
    # sidebar and scrim become the shared header
    s = re.sub(r'<aside class="sidebar">.*?</aside>\s*<div class="scrim"[^>]*></div>', header(), s, flags=re.S)
    s = re.sub(r'<header class="tb">.*?</header>', header(), s, flags=re.S)  # rerun keeps one header
    # dark by default (THEME_INIT in shared.py)
    s = re.sub(r'<script>\s*\(function\(\)\{var t="(?:dark|light)";try\{t=localStorage.getItem\("theme"\)\|\|"(?:dark|light)";\}.*?</script>', THEME_INIT, s, flags=re.S)
    if 'href="site.css"' not in s:
        s = s.replace('<link rel="stylesheet" href="style.css">', '<link rel="stylesheet" href="style.css">\n<link rel="stylesheet" href="site.css">')
    s = s.replace("family=Archivo:wght@500;600;700&", "family=Archivo:wght@500;600;700;800&")
    # the Nike work was Nike Parfums
    s = s.replace("Nike Parfums", "Nike fragrances")
    p.write_text(s)
    print(name, "ok" if 'class="tb"' in s and "sidebar" not in s.split("<main")[0] else "CHECK")
