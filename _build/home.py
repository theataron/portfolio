#!/usr/bin/env python3
"""
Builds index.html from the design files in _build/design/
(Main.dc.html and MainLower.dc.html, exported from the Claude design canvas).

Run:  python3 _build/home.py
"""
import hashlib as _hl
import html, json, pathlib, re, sys

sys.path.insert(0, str(pathlib.Path(__file__).parent))
from shared import GTAG, THEME_INIT, FONTS, header, CONNECT

ROOT = pathlib.Path(__file__).resolve().parent.parent
D = ROOT / "_build" / "design"
SITE = "https://theataron.github.io/portfolio/"

main = (D / "Main.dc.html").read_text()
lower = (D / "MainLower.dc.html").read_text()

ROOT_OPEN = '<div style="font-family:Inter,system-ui,sans-serif;color:#15171A;background:#F6F5F2;font-size:16.5px;line-height:1.65">'


def body_of(src):
    i = src.index(ROOT_OPEN) + len(ROOT_OPEN)
    j = src.rindex("</div>\n</x-dc>")
    return src[i:j]


css_design = re.search(r"<helmet>.*?<style>\n(.*?)</style>", main, re.S).group(1)
body = body_of(main) + "\n" + body_of(lower)


def block(s, start_marker, tag):
    """Index range of the element that starts at start_marker, tags balanced."""
    i = s.index(start_marker)
    depth, k = 0, i
    pat = re.compile(rf"<(/?){tag}\b[^>]*>")
    for m in pat.finditer(s, i):
        depth += -1 if m.group(1) else 1
        if depth == 0:
            return i, m.end()
    raise ValueError(start_marker)


def swap(s, start_marker, tag, new):
    i, j = block(s, start_marker, tag)
    return s[:i] + new + s[j:]


def rep(s, old, new, n=1):
    assert s.count(old) == n, (old[:80], s.count(old))
    return s.replace(old, new)


CSSV = _hl.md5(open("site.css","rb").read()).hexdigest()[:8]

# ---------- header ----------
body = swap(body, "<header", "header", header(home=True))

# ---------- ticker, shelf ----------
words = ['SEO', 'CRM', 'CRO', 'Growth marketing', 'Creator campaigns', 'Social media', 'Media planning', 'Email', 'A/B testing', 'AI search', 'Statistics', 'Claude automation']
sp = ['#3D4654', '#E2A520', '#3B5058', '#7A5B23', '#4C3F5E']
tick_item = '<span style="display:inline-flex;align-items:center;gap:18px;padding-right:18px;font-family:Archivo,sans-serif;font-weight:700;font-size:15px;color:#383D45;white-space:nowrap"><span style="display:inline-block;width:8px;height:20px;border-radius:2px;background:{c}"></span>{w}</span>'
ticker = "".join(tick_item.format(c=sp[i % 5], w=w) for i, w in enumerate(words)) * 2
body = re.sub(r'<sc-for list="\{\{tickerItems\}\}".*?</sc-for>', lambda m: ticker, body, flags=re.S)

C = {'sp1': ['#3D4654', '#EEF1F6'], 'sp2': ['#7A5B23', '#FBF1DC'], 'sp3': ['#E2A520', '#241B06'], 'sp4': ['#3B5058', '#E5F0F4'], 'sp5': ['#4C3F5E', '#EDE6F6']}
base = 'width:30px;padding:12px 0;border-radius:3px 3px 1px 1px;font-family:Archivo,sans-serif;font-weight:600;font-size:12px;white-space:nowrap;display:flex;align-items:center;justify-content:center;box-shadow:inset -2px 0 0 rgba(0,0,0,.08),inset 2px 0 0 rgba(255,255,255,.4)'
books = "".join(f'<li class="book" style="{base};height:{h}px;background:{C[k][0]};color:{C[k][1]}"><a href="#work" style="color:inherit;text-decoration:none">{t}</a></li>'
                for t, k, h in [['SEO', 'sp1', 128], ['CRM', 'sp3', 116], ['CRO', 'sp4', 136], ['Maths', 'sp2', 110], ['Social media', 'sp5', 142]])
flats = "".join(f'<li style="height:27px;display:flex;align-items:center;justify-content:center;border-radius:2px;font-family:Archivo,sans-serif;font-weight:600;font-size:12px;white-space:nowrap;width:{w}px;background:{C[k][0]};color:{C[k][1]};{"margin-right:7px" if i % 2 else "margin-left:9px"}">{t}</li>'
                for i, (t, k, w) in enumerate([['Statistics', 'sp4', 124], ['Claude automation', 'sp1', 160], ['Website building', 'sp5', 150], ['Media planning', 'sp2', 150], ['Growth marketing', 'sp3', 176]]))
body = re.sub(r'<sc-for list="\{\{books\}\}".*?</sc-for>', lambda m: books, body, flags=re.S)
body = re.sub(r'<sc-for list="\{\{flats\}\}".*?</sc-for>', lambda m: flats, body, flags=re.S)

# ---------- tools ----------
T = [
    ['Google Analytics 4', 'analytics', 'd', 'AirHint. Traffic, conversion paths and the pages that carry affiliate clicks.'],
    ['Google Search Console', 'analytics', 'd', 'AirHint. Which queries bring traffic and which pages to improve.'],
    ['GrowthBook', 'analytics', 'd', 'AirHint. Running and reading A/B tests on the product.'],
    ['Looker Studio', 'analytics', 'u', 'Publicis. Campaign reporting dashboards.'],
    ['Power BI', 'analytics', 'b', 'Beginner.'],
    ['Brevo', 'crm', 'b', 'AirHint. Building the CRM and email flows from scratch.'],
    ['Mailchimp', 'crm', 'u', 'Synetech. Email campaigns for a B2B audience.'],
    ['Salesforce', 'crm', 'b', 'A ten-hour course. I know what it does.'],
    ['Google Ads', 'paid', 'u', 'AirHint. Search campaigns in English, Spanish and Portuguese.'],
    ['Google Campaign Manager', 'paid', 'u', 'Publicis. Ad serving and tracking across digital campaigns.'],
    ['Meta Ads', 'paid', 'b', 'Planned and monitored budgets at Publicis. Not bought myself.'],
    ['YouScan', 'research', 'u', 'Publicis. Social listening as a digital strategist.'],
    ['AdReal, Gemius, Kantar, TGI', 'research', 'u', 'Publicis. Audience and market data behind media plans.'],
    ['SPSS', 'research', 'u', 'UC3M. Statistical analysis for my thesis.'],
    ['Canva', 'design', 'd', 'Social and presentation work.'],
    ['Illustrator', 'design', 'u', 'Synetech. Brand assets, logos and icons.'],
    ['Premiere Pro', 'design', 'u', 'Synetech. Social video editing.'],
    ['Figma', 'design', 'b', "Enough to work inside someone else's file."],
    ['Claude', 'ai', 'd', 'Analysis, drafting, and building every project on this site.'],
    ['ChatGPT and Perplexity', 'ai', 'd', 'Research and daily use.'],
    ['Excel', 'prod', 'd', 'Media plans, budgets and the competitor database behind the Instagram relaunch.'],
    ['PowerPoint', 'prod', 'd', 'Client strategy decks and monthly reports.'],
    ['Monday.com', 'prod', 'u', 'Publicis. Tasks and team communication.'],
    ['Jira', 'prod', 'u', 'Publicis. Tracking media planning work.'],
    ['SAP', 'prod', 'u', 'Publicis. Two years of vendor and client invoicing.'],
    ['Toggl', 'prod', 'd', 'AirHint. Time tracking.'],
    ['GitHub', 'prod', 'u', 'Hosting this site and my projects.'],
]
CATS = [['all', 'All'], ['analytics', 'Analytics'], ['crm', 'CRM and email'], ['paid', 'Paid media'], ['research', 'Research'], ['design', 'Design'], ['ai', 'AI'], ['prod', 'Productivity']]
LV = {'d': ['Use weekly', 'lv-d'], 'u': ['Used on real work', 'lv-u'], 'b': ['Basics', 'lv-b']}
chips = "".join(f'<button type="button" class="chip" data-tcat="{k}" aria-pressed="{"true" if k == "all" else "false"}">{l}</button>' for k, l in CATS)
items = "".join(
    f'<li class="tl" data-tcat="{c}" data-q="{html.escape((n + " " + note).lower())}"{" data-more" if i >= 9 else ""}>'
    f'<div class="tl-h"><span class="tl-n">{html.escape(n)}</span><span class="lv {LV[l][1]}">{LV[l][0]}</span></div>'
    f'<p>{html.escape(note)}</p></li>'
    for i, (n, c, l, note) in enumerate(T))
tools = f'''<section id="tools" class="w" style="padding-top:96px">
<div style="display:flex;justify-content:space-between;align-items:end;gap:20px;flex-wrap:wrap">
<div>
<h2 style="margin:0;font-family:Archivo,sans-serif;font-weight:700;font-size:40px;letter-spacing:-.025em">Tools I use</h2>
<p style="margin:8px 0 0;color:#555B64;max-width:60ch">The tools I work with, and how well I actually know them.</p>
</div>
<label class="tl-search">Search for a tool
<input type="search" id="tl-q" placeholder="GA4, Brevo, Figma…" autocomplete="off">
</label>
</div>
<div role="group" aria-label="Filter by category" class="tl-chips">{chips}</div>
<p class="tl-count" id="tl-count" aria-live="polite"></p>
<ul class="tg" id="tl-list">{items}</ul>
<button type="button" class="tl-more" id="tl-more" aria-expanded="false" aria-controls="tl-list"><span>Show all {len(T)} tools</span><svg aria-hidden="true" width="14" height="14" viewBox="0 0 14 14"><path d="M3 5 L7 9 L11 5" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/></svg></button>
</section>'''
body = swap(body, '<section id="tools"', "section", tools)

# ---------- brands ----------
def tile(file, name, extra=""):
    return f'<div class="logo-tile"><img src="assets/logos/{file}" alt="{name}">{extra}</div>'


def ctile(file, name, bg):
    return f'<div class="logo-tile" style="background:{bg};border-color:{'transparent' if 'gradient' in bg else bg}"><img src="assets/logos/{file}" alt="{name}"></div>'


brands = f'''<section id="brands" class="w" style="padding-bottom:96px">
<h2 style="margin:0;font-family:Archivo,sans-serif;font-weight:700;font-size:40px;letter-spacing:-.025em">Brands I've worked with</h2>
<p style="margin:8px 0 36px;color:#555B64;max-width:60ch">Grouped by where I worked with them.</p>
<div style="display:flex;flex-direction:column;gap:36px">
<div>
<p style="margin:0 0 14px;font-family:Archivo,sans-serif;font-weight:600;font-size:17px">Through Publicis Groupe Hungary</p>
<div class="g5">
{ctile("disney-plus-white.png", "Disney+", "radial-gradient(120% 140% at 50% 115%,#1A7FA8 0%,#0E3F7A 38%,#0A1C4E 70%,#050B2A 100%)")}
{ctile("natgeo-dark.png", "National Geographic", "#111214")}
{tile("disney-channel.png", "Disney Channel")}
{tile("diageo.png", "Diageo")}
{ctile("lindt.png", "Lindt", "#1E2B45")}
</div>
</div>
<div>
<p style="margin:0 0 14px;font-family:Archivo,sans-serif;font-weight:600;font-size:17px">Through Influnter</p>
<div class="g5">
{tile("nike-1929.png", "Nike fragrances")}
{tile("zen.png", "ZEN.COM")}
{ctile("electrolux-white.png", "Electrolux", "#041E41")}
{ctile("costa-white.png", "Costa Coffee", "#6D1F37")}
{ctile("tussauds-yellow.png", "Madame Tussauds", "#C1121F")}
{ctile("chatgpt-white.png", "ChatGPT", "#10A37F")}
</div>
</div>
</div>
</section>'''
body = swap(body, '<section id="brands"', "section", brands)

body = body.replace('<section id="quotes" style="margin-top:0;', '<section id="quotes" style="margin-top:96px;')
body = body.replace('<div class="split" style="grid-template-columns:minmax(0,1fr) minmax(0,1fr);margin-bottom:80px">', '<div class="split even" style="margin-bottom:80px">')
body = body.replace('<div class="split" style="grid-template-columns:minmax(0,1fr) minmax(0,1fr)">', '<div class="split even">')
body = body.replace('font-family:Caprasimo,Georgia,serif;font-size:24px;line-height:1.05', 'font-family:Caprasimo,Georgia,serif;font-size:clamp(15px,4.2vw,24px);line-height:1.05')
# ---------- closing CTA: availability ----------
body = rep(body, '<p style="margin:10px 0 0;color:#C9CCD1;max-width:52ch">Monthly growth retainers for small teams with no marketer yet, or a full-time growth role. LinkedIn is where I reply fastest.</p>', '<p style="margin:12px 0 0;color:#C9CCD1;max-width:56ch">I\'m based in Madrid and work on-site, hybrid or remote. I have room for a full-time role, part-time work or a project in growth or digital marketing. I\'m an EU citizen, so no sponsorship is needed in Spain, and I work in English, Spanish and Hungarian.</p>')
body = rep(body, "font-family:Caprasimo,Georgia,serif;font-size:clamp(15px,4.2vw,24px);line-height:1.05", "font-family:Archivo,sans-serif;font-weight:800;letter-spacing:-.02em;font-size:clamp(15px,4.2vw,24px);line-height:1.05")



# ---------- examples marquee in Work with me ----------
_EX = ['Growth strategy', 'Growth audit', 'Conversion rate optimisation', 'A/B testing', 'Funnel analysis', 'Social media strategy', 'Content strategy', 'Content writing in three languages', 'Influencer campaigns', 'Product launches', 'Marketing strategy', 'Competitor research', 'Consumer research and surveys', 'CRM and email flows', 'GA4 and dashboards', 'SEO', 'AI search visibility', 'Website or landing page', 'AI workflows with Claude', 'B2B partnerships', 'Campaign planning', 'Entering the Hungarian market']
def _row(xs, cls):
    li = "".join(f"<li>{x}</li>" for x in xs)
    dup = "".join(f'<li aria-hidden="true">{x}</li>' for x in xs)
    return f'<div class="wm-row{cls}"><ul class="wm-track">{li}{dup}</ul></div>'
_half = (len(_EX) + 1) // 2
_wm = ('<div class="wm"><p class="wm-label">Some examples of what I can help with</p>'
       + _row(_EX[:_half], "") + _row(_EX[_half:], " rev") + '</div>')
body = rep(body, '</div>\n</div>\n</footer>', '</div>\n' + _wm + '\n</div>\n</footer>')

# ---------- no shelf ----------
_i = body.find("What's on my shelf"); _j = body.rfind("<section", 0, _i)
body = swap(body, body[_j:_j+60], "section", "")

# ---------- no articles yet ----------
body = swap(body, '<section id="articles"', "section", "")

# ---------- copy fixes and links ----------
body = body.replace('overflow:hidden;background:#0B0B0D', 'overflow:hidden;background:#2E3192')
body = body.replace('transform:translateX(-64%) rotate(-9deg);background:#2E3192', 'transform:translateX(-64%) rotate(-9deg);background:#F0B429')
body = rep(body, 'Brands include Nike, Costa Coffee', 'Brands include Nike fragrances, Costa Coffee')
links = ["airhint.html", None, "disney.html", "publicis.html", "synetech.html"]
parts = body.split('<a href="#" style="display:inline-block;margin-top:10px;font-weight:600">Read the case study</a>')
assert len(parts) == 6
out = parts[0]
for href, rest in zip(links, parts[1:]):
    if href:
        out += f'<a href="{href}" style="display:inline-block;margin-top:10px;font-weight:600">Read the case study</a>'
    out += rest
body = out
body = re.sub(r'<p style="margin:16px 0 0;color:#383D45"><b style="color:#9A6A06">\[N\] people</b> on the waitlist\.</p>\n', '', body)
body = rep(body, '<b style="color:#9A6A06">[N] daily players</b>.', '<b style="color:#9A6A06">1,500+ games</b> played so far.')
body = rep(body, '<a href="#" style="display:inline-block;margin-top:12px;font-weight:600">Read the build log</a>',
           '<a href="streetdare.html" style="display:inline-block;margin-top:12px;margin-right:20px;font-weight:600">Read how I built it</a><a href="https://streetdare.com" target="_blank" rel="noopener" style="display:inline-block;margin-top:12px;font-weight:600">See streetdare.com</a>')
_sd = '<div role="img" aria-label="STREETDARE: the logo'
_i = body.index(_sd); _j = body.index('</div>\n<div>', _i)
body = body[:_i] + '<a href="streetdare.html" aria-label="Read how I built STREETDARE" style="display:block;text-decoration:none">' + body[_i:_j] + '</div></a>' + body[_j+6:]
body = rep(body, '<a href="#" style="display:inline-block;margin-top:12px;font-weight:600">How I built it</a>',
           '<a href="https://rokonszavak.hu" target="_blank" rel="noopener" style="display:inline-block;margin-top:12px;font-weight:600">Play today\'s puzzle</a>')
body = rep(body, '<td style="color:#555B64">[Month] 2026</td>', '<td style="color:#555B64">2026</td>')
body = re.sub(r'<a href="#contact" (style="background:#E2A520[^"]*")>Get in touch</a>', r'<button type="button" data-connect class="btn-reset" \1>Get in touch</button>', body)
body = rep(body, '<a href="#" style="background:#E2A520;color:#241B06;text-decoration:none;padding:14px 26px;border-radius:6px;font-weight:700;font-size:17px">Get in touch</a>',
           '<button type="button" data-connect class="btn-reset" style="background:#E2A520;color:#241B06;padding:14px 26px;border-radius:6px;font-weight:700;font-size:17px">Get in touch</button>')
body = rep(body, '<a href="#" style="border:1px solid #F6F5F2;color:#F6F5F2;text-decoration:none;padding:13px 22px;border-radius:6px;font-weight:600">Check my CV</a>',
           '<a href="assets/cv.pdf" style="border:1px solid #F6F5F2;color:#F6F5F2;text-decoration:none;padding:13px 22px;border-radius:6px;font-weight:600">Check my CV</a>')
body = rep(body, '<a href="#" style="border:1px solid #F6F5F2;color:#F6F5F2;text-decoration:none;padding:11px 22px;border-radius:6px;font-weight:600">LinkedIn</a>',
           '<a href="https://www.linkedin.com/in/aron-arany-toth/" target="_blank" rel="noopener" style="border:1px solid #F6F5F2;color:#F6F5F2;text-decoration:none;padding:13px 22px;border-radius:6px;font-weight:600">LinkedIn</a>')
assert "[N]" not in body and "[Month]" not in body and "[Date]" not in body

# ---------- thesis card at the end of Selected work ----------
_syn = '<a href="synetech.html" style="display:inline-block;margin-top:10px;font-weight:600">Read the case study</a>\n</article>\n</div>'
body = rep(body, _syn, _syn + "\n" + '<article class="split" style="margin-top:56px">\n<div role="img" aria-label="MSc thesis: a chat asking which headphones to buy, and bars showing 30 percent chose the recommended pair without AI and 47 percent with it" style="position:relative;width:100%;aspect-ratio:16 / 10;border-radius:8px;overflow:hidden;background:#15171A;padding:8% 9%;box-sizing:border-box;display:flex;flex-direction:column;justify-content:center;gap:14px;font-family:Inter,sans-serif">\n<span style="align-self:flex-start;background:#2A2E35;color:#E4E1D8;border-radius:14px 14px 14px 4px;padding:9px 14px;font-size:15px">Which headphones should I buy?</span>\n<span style="align-self:flex-end;background:#E2A520;color:#241B06;border-radius:14px 14px 4px 14px;padding:9px 14px;font-size:15px;font-weight:600">Go for the Velion S7</span>\n<div style="margin-top:10px"><p style="margin:0 0 6px;display:flex;justify-content:space-between;color:#C9CCD1;font-size:13px"><span>No AI recommendation</span><b style="font:800 22px/1 Archivo,sans-serif;color:#F6F5F2">30%</b></p><div style="height:12px;border-radius:99px;background:#2A2E35"><div style="width:30%;height:100%;border-radius:99px;background:#7C828B"></div></div></div>\n<div><p style="margin:0 0 6px;display:flex;justify-content:space-between;color:#C9CCD1;font-size:13px"><span>With AI recommendation</span><b style="font:800 22px/1 Archivo,sans-serif;color:#F6F5F2">47%</b></p><div style="height:12px;border-radius:99px;background:#2A2E35"><div style="width:47%;height:100%;border-radius:99px;background:#E2A520"></div></div></div>\n</div>\n<div>\n<p style="margin:0;color:var(--text-dim);font-size:14px">MSc thesis, UC3M, 2026</p>\n<h3 style="margin:4px 0 8px;font-family:Archivo,sans-serif;font-weight:700;line-height:1.2;letter-spacing:-.015em;font-size:32px">Does an AI recommendation change what you buy?</h3>\n<p style="margin:0;color:var(--body)">An experiment with 192 people choosing between two pairs of headphones. The AI recommendation moved choice from 30% to 47%, but people didn\'t decide faster or feel more sure about it.</p>\n<a href="research.html" style="display:inline-block;margin-top:10px;font-weight:600">Read the article</a>\n</div>\n</article>')

# ---------- images ----------
BLOB = {
    "25ad988496643280b594459e9cc57239": "assets/home/streetdare-shirt.webp",
    "29427a37d2acfdbddd822396d665f782": "assets/synetech/post-ia.jpg",
    "351a74c5a67741e21be39485ac06af08": "assets/disney/shogun-shelter.jpg",
    "39c0d45698f6511185cbe626c3752671": "assets/aron.jpg",
    "4852a371abfabb1523926e55835971d8": "assets/work/acronyms.jpg",
    "5151c292f84da73b9e0db97bad4c89fe": "assets/teaching.jpg",
    "59a99ea5719af545b150fa65158027cf": "assets/home/volleyball.jpg",
    "92e6cfbb67839c36c4cf3d38f23caed2": "assets/home/perfect-match.jpg",
    "a6e89257d3ad9096063313332dca0d1a": "assets/home/rokon-og.jpg",
    "a70adce64a2ce801f7ff95e66f7b157d": "assets/work/connections.jpg",
    "b45103e9beeddaaa1c44ea8f8f8841c2": "assets/home/streetdare-logo-white.svg",
    "cb63fb10329ca677dee3d4e6c90eea0b": "assets/home/influnter-white.png",
    "cda1c5d7c449502dfd1175d22735dccd": "assets/synetech/post-learntec.jpg",
    "cdfbfab425ae6c310615d4fb5d2f3e6a": "assets/signature.png",
    "e6a618d05416d8cff8527552ee2e19ec": "assets/work/white-lotus.jpg",
}
body = re.sub(r"/_blob/([0-9a-f]{32})", lambda m: BLOB[m.group(1)], body)
body = body.replace("<img ", '<img loading="lazy" ', ).replace('<img loading="lazy" src="assets/aron.jpg"', '<img src="assets/aron.jpg"')
css_design = css_design.replace("url(/_blob/8ce78aeb9137c2abb3ae1643ec717f63)", "url(assets/fonts/caprasimo.woff2)")
assert "/_blob/" not in body + css_design

# ---------- theme: inline colours become tokens, outside the fixed-colour pieces ----------
KEEP_STARTS = [('<div role="img"', "div"), ('<section id="quotes"', "section"), ('<footer id="contact"', "footer"),
               ('<div class="logo-tile', "div"), ('<header class="tb"', "header")]
kept = []


def stash(s):
    for marker, tag in KEEP_STARTS:
        while marker in s:
            i, j = block(s, marker, tag)
            kept.append(s[i:j])
            s = s[:i] + f"\x00{len(kept) - 1}\x00" + s[j:]
    return s


body = stash(body)
TOK = {"#F6F5F2": "var(--bg)", "#FFFFFF": "var(--bg-raise)", "#EDEBE5": "var(--bg-sink)", "#15171A": "var(--text)",
       "#383D45": "var(--body)", "#555B64": "var(--text-dim)", "#7C828B": "var(--text-mute)", "#E4E1D8": "var(--line-soft)",
       "#D6D3C9": "var(--line)", "#9A6A06": "var(--accent)"}
for k, v in TOK.items():
    body = re.sub(re.escape(k) + r"(?![0-9A-Fa-f])", v, body, flags=re.I)
while "\x00" in body:
    body = re.sub(r"\x00(\d+)\x00", lambda m: kept[int(m.group(1))], body)
css_design = css_design.replace("body{margin:0;background:#F6F5F2}", "")
css_design = css_design.replace("a{color:#9A6A06}a:hover{color:#80580A}", "")
css_design = css_design.replace(".chip{border:1px solid #D6D3C9;background:#FFFFFF;color:#15171A;", ".chip{border:1px solid var(--line);background:var(--bg-raise);color:var(--text);")
css_design = re.sub(r"@media \(max-width:860px\)\{\.nav,\.lang\{[^}]*\}\.menu\{[^}]*\}", "@media (max-width:860px){", css_design)

# ---------- head ----------
DESC = ("Aron Arany-Toth, growth marketer in Madrid. Growth at AirHint, influencer campaigns at Influnter, "
        "media planning for Disney+ at Publicis, builder of STREETDARE.")
PERSON = {
    "@context": "https://schema.org", "@type": "Person",
    "name": "Aron Arany-Toth", "alternateName": ["Áron Arany-Tóth", "Arany-Tóth Áron"],
    "url": SITE, "image": SITE + "assets/aron.jpg",
    "jobTitle": "Growth Marketing Manager",
    "worksFor": [{"@type": "Organization", "name": "AirHint", "url": "https://www.airhint.com"},
                 {"@type": "Organization", "name": "Influnter", "url": "https://www.influnter.com"}],
    "homeLocation": {"@type": "Place", "name": "Madrid, Spain"},
    "knowsLanguage": ["en", "es", "hu"],
    "alumniOf": [{"@type": "CollegeOrUniversity", "name": "Universidad Carlos III de Madrid"},
                 {"@type": "CollegeOrUniversity", "name": "Corvinus University of Budapest"}],
    "knowsAbout": ["Growth marketing", "Conversion rate optimisation", "A/B testing", "CRM and email", "SEO", "AI search",
                   "Creator and influencer campaigns", "Media planning", "Social media strategy"],
    "sameAs": ["https://www.linkedin.com/in/aron-arany-toth/", "https://github.com/theataron"],
}
head = f"""<!DOCTYPE html>
<html lang="en">
<head>
{GTAG}
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Aron Arany-Toth, growth marketer in Madrid</title>
<meta name="description" content="{DESC}">
<link rel="canonical" href="{SITE}">
<meta property="og:type" content="profile">
<meta property="og:title" content="Aron Arany-Toth, growth marketer in Madrid">
<meta property="og:description" content="{DESC}">
<meta property="og:url" content="{SITE}">
<meta property="og:image" content="{SITE}assets/aron.jpg">
<meta name="twitter:card" content="summary">
{FONTS}
<link rel="stylesheet" href="style.css?v={CSSV}">
<link rel="stylesheet" href="site.css?v={CSSV}">
<style>
@font-face{{font-family:"Caprasimo";src:url(assets/fonts/caprasimo.woff2) format("woff2");font-weight:400;font-display:swap}}
{css_design}</style>
{THEME_INIT}
<script type="application/ld+json">
{json.dumps(PERSON, ensure_ascii=False, indent=1)}
</script>
</head>
<body class="home" id="top">
<a class="skip" href="#work">Skip to content</a>
<div class="page">
"""
foot = f"""
</div>
{CONNECT}
<script src="script.js"></script>
</body>
</html>
"""
(ROOT / "index.html").write_text(head + body + foot)
print("index.html", len(head + body + foot))
