"""Builds research.html, the MSc thesis article, in the new design.

Run from the repo root:  python3 _build/research.py
The text is the same as the old research page. The charts are drawn in HTML from the thesis numbers.
"""
import hashlib, os, sys
sys.path.insert(0, os.path.dirname(__file__))
from shared import GTAG, THEME_INIT, FONTS, header, CONNECT

V = hashlib.md5(open("site.css", "rb").read()).hexdigest()[:8]

CSS = """
main.rs{max-width:none!important;padding:0!important;margin:0!important}
main.rs section{max-width:none!important;margin:0!important;padding-left:0!important;padding-right:0!important}
.rs-w{max-width:1120px;margin:0 auto;padding:0 40px}
.rs-hero{display:grid;grid-template-columns:minmax(0,1.15fr) minmax(0,1fr);gap:56px;align-items:center;padding-top:72px;padding-bottom:88px}
.rs-meta{margin:0 0 18px;color:var(--text-dim);font-size:15px}
.rs-h1{margin:0;font:800 clamp(40px,5vw,64px)/1.02 Archivo,sans-serif;letter-spacing:-.035em;color:var(--text)}
.rs-lede{margin:24px 0 0;font-size:19px;line-height:1.6;color:var(--body);max-width:36em}
.rs-card{background:#15171A;color:#F6F5F2;border-radius:12px;padding:30px 30px 26px;box-shadow:0 30px 60px -40px rgba(0,0,0,.8)}
.rs-ask{display:block;width:max-content;max-width:100%;margin-left:auto;background:#2A2E35;border-radius:14px 14px 4px 14px;padding:10px 14px;font-size:15px;color:#E4E1D8}
.rs-ans{display:block;width:max-content;margin:8px auto 26px 0;background:#E2A520;color:#241B06;border-radius:14px 14px 14px 4px;padding:10px 14px;font-size:15px;font-weight:600}
.rs-bar{margin-top:16px}
.rs-bar p{margin:0 0 6px;display:flex;justify-content:space-between;font-size:14px;color:#C9CCD1}
.rs-bar p b{font:800 26px/1 Archivo,sans-serif;color:#F6F5F2}
.rs-track{height:14px;border-radius:99px;background:#2A2E35;overflow:hidden}
.rs-fill{height:100%;border-radius:99px}
.rs-stats{display:grid;grid-template-columns:repeat(3,auto);justify-content:start;gap:8px 28px;margin:26px 0 0;padding-top:18px;border-top:1px solid #2C3036;font-size:13px;color:#9DA2AB}
.rs-stats dd{margin:2px 0 0;font:700 15px Inter,sans-serif;color:#F6F5F2}
.rs-sec{padding:72px 0;border-top:1px solid var(--line-soft)}
.rs-two{display:grid;grid-template-columns:minmax(0,1fr) minmax(0,2fr);gap:48px}
.rs-h2{margin:0;font:700 clamp(28px,3vw,38px)/1.1 Archivo,sans-serif;letter-spacing:-.025em;color:var(--text)}
.rs-p{margin:0 0 16px;font-size:17px;line-height:1.7;color:var(--body);max-width:40em}
.rs-p:last-child{margin-bottom:0}
.rs-g3{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:20px;margin-top:40px}
.rs-f{background:var(--bg-raise);border:1px solid var(--line-soft);border-radius:10px;padding:24px;display:flex;flex-direction:column}
.rs-f h3{margin:0 0 6px;font:700 20px/1.25 Archivo,sans-serif;color:var(--text)}
.rs-f .rs-tag{margin:0 0 18px;font-size:14px;color:var(--text-dim)}
.rs-f .rs-p{font-size:15px;margin-top:auto;padding-top:18px}
.rs-yes{color:var(--accent);font-weight:700}
.rs-row{display:grid;grid-template-columns:64px 1fr;gap:10px;align-items:center;margin-top:10px;font-size:13px;color:var(--text-dim)}
.rs-stack{display:flex;height:30px;border-radius:6px;overflow:hidden;font:600 12px/30px Inter,sans-serif}
.rs-stack span{padding:0 8px;white-space:nowrap}
.rs-a{background:#7C828B;color:#F6F5F2}
.rs-v{background:#E2A520;color:#241B06;text-align:right}
.rs-key{display:flex;gap:16px;margin-top:14px;font-size:12px;color:var(--text-dim)}
.rs-key i{display:inline-block;width:10px;height:10px;border-radius:2px;margin-right:6px;vertical-align:-1px}
.rs-col{display:flex;align-items:flex-end;gap:22px;height:150px;padding:0 10px;border-bottom:1px solid var(--line)}
.rs-col div{flex:1;display:flex;flex-direction:column;align-items:center;justify-content:flex-end;height:100%}
.rs-col b{font:800 22px/1 Archivo,sans-serif;color:var(--text);margin-bottom:6px}
.rs-col span{width:100%;border-radius:6px 6px 0 0}
.rs-cl{display:flex;gap:22px;padding:8px 10px 0;font-size:13px;color:var(--text-dim)}
.rs-cl span{flex:1;text-align:center}
.rs-fig{margin:0;background:#FFFFFF;border-radius:8px;padding:8px}
.rs-fig img{width:100%;display:block;border-radius:4px}
.rs-quote{margin:56px 0 0;padding:32px 36px;border-left:4px solid #E2A520;background:var(--bg-raise);border-radius:0 10px 10px 0;font:700 clamp(22px,2.4vw,30px)/1.3 Archivo,sans-serif;letter-spacing:-.015em;color:var(--text);max-width:30em}
.rs-note{margin:0;font-size:14px;color:var(--text-dim)}
@media (max-width:900px){.rs-hero,.rs-two{grid-template-columns:minmax(0,1fr);gap:32px}.rs-g3{grid-template-columns:minmax(0,1fr)}}
@media (max-width:600px){.rs-w{padding:0 20px}.rs-lede{font-size:17px}.rs-hero{padding-top:44px;padding-bottom:60px}.rs-sec{padding:52px 0}.rs-card{padding:22px}.rs-quote{padding:22px 20px}}
"""


def bar(label, pct, colour):
    return (f'<div class="rs-bar"><p><span>{label}</span><b>{pct}%</b></p>'
            f'<div class="rs-track"><div class="rs-fill" style="width:{pct}%;background:{colour}"></div></div></div>')


def stack(label, a, v):
    return (f'<div class="rs-row"><span>{label}</span><div class="rs-stack">'
            f'<span class="rs-a" style="width:{a}%">{a}%</span><span class="rs-v" style="width:{v}%">{v}%</span></div></div>')


HERO = f"""
<section><div class="rs-w rs-hero">
<div>
<p class="rs-meta">MSc thesis, Universidad Carlos III de Madrid, 2026</p>
<h1 class="rs-h1">Does an AI recommendation change what you buy?</h1>
<p class="rs-lede">A while ago I typed something like "I don't know anything about vacuum cleaners, which one should I buy" into ChatGPT, and then followed the recommendation. I did not check the specs or compare anything, I went straight to the purchase page. I assumed I was not the only one, and nobody had tested what that does to how we decide, so it became the subject of my master's thesis.</p>
</div>
<div class="rs-card" role="img" aria-label="Share who chose the AI-recommended product: 30 percent without a recommendation, 47 percent with one. n=192, p=.015, Cramer's V .176">
<span class="rs-ask">Which headphones should I buy?</span>
<span class="rs-ans">Go for the Velion S7</span>
<p style="margin:0;font-size:14px;color:#9DA2AB">Share who chose the recommended product</p>
{bar("No AI recommendation", 30, "#7C828B")}
{bar("With AI recommendation", 47, "#E2A520")}
<dl class="rs-stats">
<div><dt>Sample</dt><dd>n = 192</dd></div>
<div><dt>Chi-square</dt><dd>p = .015</dd></div>
<div><dt>Effect size</dt><dd>Cramér's V = .176</dd></div>
</dl>
</div>
</div></section>
"""

METHOD = """
<section class="rs-sec"><div class="rs-w rs-two">
<h2 class="rs-h2">Method</h2>
<div>
<p class="rs-p">A controlled between-subjects experiment with 192 participants. Everyone evaluated two pairs of wireless headphones. One group saw an AI recommendation, the other did not. I measured which product they chose, how long they took, and how confident they felt about the choice. Analysis in SPSS.</p>
<p class="rs-p">The two products were fictional, Auro X3 and Velion S7, so there was no brand preference carried into the task.</p>
</div>
</div></section>
"""

FINDINGS = f"""
<section class="rs-sec"><div class="rs-w">
<h2 class="rs-h2">Findings</h2>
<div class="rs-g3">

<article class="rs-f">
<h3>Choice</h3>
<p class="rs-tag"><span class="rs-yes">Significant</span>, p = .015</p>
<div role="img" aria-label="Product choice by condition. Control group: 70% Auro X3, 30% Velion S7. AI group: 53% Auro X3, 47% Velion S7.">
{stack("Control", 70, 30)}
{stack("AI", 53, 47)}
<div class="rs-key"><span><i style="background:#7C828B"></i>Auro X3</span><span><i style="background:#E2A520"></i>Velion S7, the recommended one</span></div>
</div>
<p class="rs-p">The recommendation shifted product choice. 47% of the AI group picked the recommended product against 30% in the control group, a 17 point difference.</p>
</article>

<article class="rs-f">
<h3>Decision time</h3>
<p class="rs-tag">No significant difference</p>
<figure class="rs-fig"><img loading="lazy" src="assets/research/time.jpg" alt="Box plot of decision time in seconds by condition, control against AI, with overlapping distributions"></figure>
<p class="rs-p">If anything the median ran slightly higher in the AI group rather than lower, with a wide spread in both conditions.</p>
</article>

<article class="rs-f">
<h3>Confidence</h3>
<p class="rs-tag">No significant difference</p>
<div role="img" aria-label="Average confidence on a 1 to 7 scale: 4.46 in the control group, 4.60 in the AI group">
<div class="rs-col">
<div><b>4.46</b><span style="height:{round(4.46/7*100)}%;background:#7C828B"></span></div>
<div><b>4.60</b><span style="height:{round(4.60/7*100)}%;background:#E2A520"></span></div>
</div>
<div class="rs-cl"><span>Control</span><span>AI</span></div>
</div>
<p class="rs-p">Average confidence on a 1 to 7 scale, 4.46 in the control group against 4.60 with the recommendation.</p>
</article>

</div>
<p class="rs-quote">People did not decide any faster and they did not feel any more certain, they simply chose differently. On these results that makes the recommendation a persuasion tool rather than a shortcut.</p>
</div></section>
"""

REST = """
<section class="rs-sec"><div class="rs-w rs-two">
<h2 class="rs-h2">The hypothesis</h2>
<div><p class="rs-p">Dual-process theory and the heuristic-systematic model suggest you offload the thinking, decide faster and feel better about it. Only the first hypothesis held. Two things probably explain the rest. The AI group was looking at a structurally larger information environment, which may have cancelled out any time saved. And people in a research setting think more deliberately than people spending their own money, where leaning on a shortcut is more natural.</p></div>
</div></section>

<section class="rs-sec"><div class="rs-w rs-two">
<h2 class="rs-h2">Limitations</h2>
<div><p class="rs-p">The sample was a convenience one, 75% female and skewed young and educated, the brands were fictional and there was only a single product category, so the effect could look quite different for a higher stakes purchase or for someone less used to AI.</p></div>
</div></section>

<section class="rs-sec"><div class="rs-w rs-two">
<h2 class="rs-h2">Context</h2>
<div><p class="rs-p">Amazon Rufus, Google AI Overviews and Klarna are already steering millions of purchase decisions a day. Adobe Analytics reported a 1,200% increase in retail traffic from generative AI sources between mid 2024 and early 2025. The technology is ahead of the regulation and the evidence base is still thin.</p></div>
</div></section>

<section class="rs-sec"><div class="rs-w rs-two">
<h2 class="rs-h2">Open question</h2>
<div><p class="rs-p">AI shifts the decision. Whether it shifts it in a better direction is a separate question, and this experiment does not answer it. I measured what people chose and how sure they felt while choosing, not whether the product was right for them or whether they were still happy with it a month later. A recommendation that moves choice and raises satisfaction and one that moves choice and lowers it look identical in my data. Measuring satisfaction after the purchase instead of confidence during it is where I would take this next.</p></div>
</div></section>
"""

ONWARD = """
<div class="rs-w">
<nav class="onward" aria-label="More pages">
  <p class="onward-label">Want to browse more?</p>
  <div class="onward-links desk-only">
    <a href="airhint.html">Growth at AirHint</a>
    <a href="research-booking.html">Website nudges (research)</a>
    <a href="streetdare.html">STREETDARE</a>
  </div>
  <div class="onward-links mob-only">
    <a href="index.html">Home</a>
    <a href="airhint.html">Growth at AirHint</a>
    <a href="publicis.html">Instagram rebranding (Publicis)</a>
    <a href="disney.html">Media planning (Disney)</a>
    <a href="synetech.html">LinkedIn content strategy (Synetech)</a>
    <a href="streetdare.html">STREETDARE</a>
    <a href="research-booking.html">Website nudges (research)</a>
    <a href="content.html">Content</a>
    <a href="skills.html">Skills and tools</a>
    <a href="about.html">About</a>
  </div>
</nav>
<footer class="pagefoot">
  <button class="foot-connect btn primary" type="button" data-connect>Get in touch</button>
</footer>
</div>
"""

DESC = ("My MSc thesis at UC3M: an experiment with 192 people on whether an AI recommendation changes "
        "what you buy. It moved choice from 30% to 47%, but not speed or confidence.")

page = f"""<!DOCTYPE html>
<html lang="en">
<head>
{GTAG}
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Does an AI recommendation change what you buy? — Aron Arany-Toth</title>
<meta name="description" content="{DESC}">
<link rel="canonical" href="https://theataron.github.io/portfolio/research.html">
<meta property="og:title" content="Does an AI recommendation change what you buy?">
<meta property="og:description" content="{DESC}">
<meta property="og:image" content="https://theataron.github.io/portfolio/assets/thesis-chart.jpg">
{FONTS}
<link rel="stylesheet" href="style.css?v={V}">
<link rel="stylesheet" href="site.css?v={V}">
<style>{CSS}</style>
{THEME_INIT}
</head>
<body>
<a class="skip" href="#main">Skip to content</a>
{header()}
<main id="main" class="rs">
{HERO}{METHOD}{FINDINGS}{REST}{ONWARD}
</main>
{CONNECT}
<script src="script.js"></script>
</body>
</html>
"""

open("research.html", "w").write(page)
print("research.html", len(page))
