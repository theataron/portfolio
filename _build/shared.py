"""Pieces shared by the homepage and the case study pages."""

GTAG = """<!-- Google tag (gtag.js) -->
<script async src="https://www.googletagmanager.com/gtag/js?id=G-M00644Y2WV"></script>
<script>
  window.dataLayer = window.dataLayer || [];
  function gtag(){dataLayer.push(arguments);}
  gtag('js', new Date());
  gtag('config', 'G-M00644Y2WV');
</script>"""

# Light is the default. A visitor who picked dark keeps it.
THEME_INIT = """<script>
(function(){var t="light";try{t=localStorage.getItem("theme")||"light";}catch(e){}document.documentElement.setAttribute("data-theme",t);})();
</script>"""

FONTS = """<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Archivo:wght@500;600;700;800&family=Inter:wght@400;500;600;700&display=swap" rel="stylesheet">"""

NAV = [("work", "Work"), ("build", "Things I build"), ("tools", "Tools"), ("about", "About")]

MOON = '<svg class="icon-moon" viewBox="0 0 24 24" aria-hidden="true"><path d="M20.4 14.3A8.5 8.5 0 0 1 9.7 3.6a8.5 8.5 0 1 0 10.7 10.7Z"/></svg>'
SUN = ('<svg class="icon-sun" viewBox="0 0 24 24" aria-hidden="true"><circle cx="12" cy="12" r="4.2"/>'
       '<path d="M12 2.4v2.4M12 19.2v2.4M4.2 4.2l1.7 1.7M18.1 18.1l1.7 1.7M2.4 12h2.4M19.2 12h2.4M4.2 19.8l1.7-1.7M18.1 5.9l1.7-1.7"/></svg>')


def header(home=False):
    pre = "" if home else "index.html"
    links = "".join(f'<a href="{pre}#{a}">{t}</a>' for a, t in NAV)
    return f"""<header class="tb">
<div class="tb-in">
<a class="tb-name" href="{pre or '#top'}">Aron Arany-Toth</a>
<nav class="tb-nav" id="tb-nav" aria-label="Main">{links}</nav>
<div class="tb-act">
<button class="tb-theme" type="button" data-theme-toggle aria-label="Switch to dark mode">{MOON}{SUN}<span class="sr-only theme-label">Dark</span></button>
<button class="tb-menu" type="button" data-tb-menu aria-expanded="false" aria-controls="tb-nav">Menu</button>
<button class="tb-cta" type="button" data-connect>Get in touch</button>
</div>
</div>
</header>"""


CONNECT = """<dialog id="connect-panel" class="connect">
  <div class="connect-inner">
    <button class="connect-close" type="button" data-connect-close aria-label="Close">&times;</button>
    <h2 class="connect-title">Get in touch</h2>
    <div class="c-block">
      <p class="c-label">Email</p>
      <p class="c-val">aranytotharon@gmail.com</p>
      <div class="c-actions">
        <a class="btn primary" href="mailto:aranytotharon@gmail.com">Compose an email</a>
        <button class="btn" type="button" data-copy="aranytotharon@gmail.com">Copy address</button>
      </div>
    </div>
    <div class="c-block">
      <p class="c-label">Stay in touch</p>
      <p class="c-note">I am most responsive on LinkedIn.</p>
      <div class="c-actions">
        <a class="btn" href="https://www.linkedin.com/in/aron-arany-toth/" target="_blank" rel="noopener">LinkedIn</a>
      </div>
    </div>
    <div class="c-block">
      <p class="c-label">CV</p>
      <div class="c-actions">
        <a class="btn" href="assets/cv.pdf">Download as PDF</a>
      </div>
    </div>
  </div>
</dialog>"""
