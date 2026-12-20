/* Connect panel, tool filters. No dependencies. */
(function () {
  "use strict";

  /* ---------- Mobile menu ---------- */
  var panelNav = document.getElementById("sidenav");
  var menuBtn = document.querySelector("[data-menu-toggle]");
  var scrim = document.querySelector(".scrim");
  var mobile = window.matchMedia("(max-width: 900px)");

  if (panelNav && menuBtn) {
    var setMenu = function (open) {
      menuBtn.setAttribute("aria-expanded", open ? "true" : "false");
      menuBtn.setAttribute("aria-label", open ? "Close menu" : "Open menu");
      panelNav.hidden = !open;
      if (scrim) scrim.hidden = !open;
      document.body.style.overflow = open ? "hidden" : "";
    };

    // On a phone the panel starts closed; on a wide screen it is the sidebar
    // and must never carry the hidden attribute.
    var sync = function () {
      if (mobile.matches) {
        setMenu(false);
      } else {
        panelNav.hidden = false;
        if (scrim) scrim.hidden = true;
        document.body.style.overflow = "";
        menuBtn.setAttribute("aria-expanded", "false");
      }
    };
    sync();
    if (mobile.addEventListener) mobile.addEventListener("change", sync);
    else if (mobile.addListener) mobile.addListener(sync);

    menuBtn.addEventListener("click", function () {
      setMenu(menuBtn.getAttribute("aria-expanded") !== "true");
    });
    if (scrim) scrim.addEventListener("click", function () { setMenu(false); });
    document.addEventListener("keydown", function (e) {
      if (e.key === "Escape" && menuBtn.getAttribute("aria-expanded") === "true") {
        setMenu(false);
        menuBtn.focus();
      }
    });
    // Connect opens a dialog rather than a page, so the drawer has to get out of the way.
    panelNav.querySelectorAll("[data-connect]").forEach(function (b) {
      b.addEventListener("click", function () { if (mobile.matches) setMenu(false); });
    });
  }

  /* ---------- Connect panel ---------- */
  var panel = document.getElementById("connect-panel");

  if (panel) {
    document.querySelectorAll("[data-connect]").forEach(function (btn) {
      btn.addEventListener("click", function () {
        if (typeof panel.showModal === "function") {
          panel.showModal();
        } else {
          panel.setAttribute("open", "");
        }
      });
    });

    panel.querySelectorAll("[data-connect-close]").forEach(function (btn) {
      btn.addEventListener("click", function () { panel.close(); });
    });

    // click on the backdrop closes it
    panel.addEventListener("click", function (e) {
      if (e.target === panel) panel.close();
    });

    // copy the email address
    panel.querySelectorAll("[data-copy]").forEach(function (btn) {
      var original = btn.textContent;
      btn.addEventListener("click", function () {
        var text = btn.getAttribute("data-copy");
        var done = function () {
          btn.textContent = "Copied";
          btn.classList.add("copied");
          setTimeout(function () {
            btn.textContent = original;
            btn.classList.remove("copied");
          }, 1800);
        };
        if (navigator.clipboard && navigator.clipboard.writeText) {
          navigator.clipboard.writeText(text).then(done, fallback);
        } else {
          fallback();
        }
        function fallback() {
          var ta = document.createElement("textarea");
          ta.value = text;
          ta.setAttribute("readonly", "");
          ta.style.position = "fixed";
          ta.style.opacity = "0";
          document.body.appendChild(ta);
          ta.select();
          try { document.execCommand("copy"); done(); } catch (err) { /* ignore */ }
          document.body.removeChild(ta);
        }
      });
    });
  }

  /* ---------- Tool search and filters ---------- */
  var chips = document.querySelectorAll(".chip[data-filter]");
  var tools = document.querySelectorAll(".tool");
  var empty = document.querySelector(".tools-empty");
  var q = document.getElementById("tool-q");
  var qClear = document.querySelector("[data-tool-clear]");
  var activeKey = "all";

  if (tools.length) {
    var apply = function () {
      var term = q ? q.value.trim().toLowerCase() : "";
      var shown = 0;
      tools.forEach(function (t) {
        var byGroup =
          activeKey === "all" ||
          t.getAttribute("data-cat") === activeKey ||
          t.getAttribute("data-level") === activeKey;
        var hay = t.getAttribute("data-search") || t.textContent.toLowerCase();
        var byTerm = !term || hay.indexOf(term) !== -1;
        var match = byGroup && byTerm;
        t.hidden = !match;
        if (match) shown++;
      });
      if (empty) empty.hidden = shown !== 0;
      if (qClear) qClear.hidden = !term;
    };

    chips.forEach(function (chip) {
      chip.addEventListener("click", function () {
        activeKey = chip.getAttribute("data-filter");
        chips.forEach(function (c) { c.classList.toggle("on", c === chip); });
        apply();
      });
    });

    if (q) {
      q.addEventListener("input", apply);
      q.addEventListener("keydown", function (e) {
        if (e.key === "Escape") { q.value = ""; apply(); }
      });
    }
    if (qClear) {
      qClear.addEventListener("click", function () {
        if (q) { q.value = ""; q.focus(); }
        apply();
      });
    }
  }

  /* ---------- Theme ---------- */
  var root = document.documentElement;
  var next = function () {
    return root.getAttribute("data-theme") === "light" ? "dark" : "light";
  };
  document.querySelectorAll("[data-theme-toggle]").forEach(function (btn) {
    var span = btn.querySelector(".theme-label");
    var paint = function () {
      var to = next();
      var text = to === "light" ? "Light" : "Dark";
      if (span) span.textContent = text;
      btn.setAttribute("title", "Switch to " + to + " mode");
      btn.setAttribute("aria-label", "Switch to " + to + " mode");
    };
    paint();
    btn.addEventListener("click", function () {
      var to = next();
      root.setAttribute("data-theme", to);
      try { localStorage.setItem("theme", to); } catch (e) { /* ignore */ }
      paint();
    });
  });
})();

/* ---------- New header: menu on phones ---------- */
(function () {
  "use strict";
  var btn = document.querySelector("[data-tb-menu]");
  var nav = document.getElementById("tb-nav");
  if (!btn || !nav) return;
  var set = function (open) {
    nav.classList.toggle("open", open);
    btn.setAttribute("aria-expanded", open ? "true" : "false");
    btn.textContent = open ? "Close" : "Menu";
  };
  btn.addEventListener("click", function () { set(btn.getAttribute("aria-expanded") !== "true"); });
  nav.querySelectorAll("a").forEach(function (a) { a.addEventListener("click", function () { set(false); }); });
  document.addEventListener("keydown", function (e) {
    if (e.key === "Escape" && btn.getAttribute("aria-expanded") === "true") { set(false); btn.focus(); }
  });
})();

/* ---------- Homepage tools: search, categories, show all ---------- */
(function () {
  "use strict";
  var list = document.getElementById("tl-list");
  if (!list) return;
  var items = Array.prototype.slice.call(list.querySelectorAll(".tl"));
  var chips = Array.prototype.slice.call(document.querySelectorAll(".chip[data-tcat]"));
  var q = document.getElementById("tl-q");
  var more = document.getElementById("tl-more");
  var count = document.getElementById("tl-count");
  var cat = "all", expanded = false;
  var apply = function () {
    var term = q.value.trim().toLowerCase();
    var filtering = cat !== "all" || term !== "";
    var shown = 0;
    items.forEach(function (li) {
      var match = (cat === "all" || li.getAttribute("data-tcat") === cat) &&
                  (!term || li.getAttribute("data-q").indexOf(term) !== -1);
      var visible = match && (filtering || expanded || !li.hasAttribute("data-more"));
      li.hidden = !visible;
      if (match) shown++;
    });
    more.hidden = filtering;
    more.setAttribute("aria-expanded", expanded ? "true" : "false");
    more.querySelector("span").textContent = expanded ? "Show fewer" : "Show all " + items.length + " tools";
    count.textContent = !filtering ? "" : shown ? "Showing " + shown + " of " + items.length + " tools"
      : 'No tool matches "' + q.value.trim() + '". Try a category instead.';
  };
  chips.forEach(function (c) {
    c.addEventListener("click", function () {
      cat = c.getAttribute("data-tcat");
      chips.forEach(function (x) { x.setAttribute("aria-pressed", x === c ? "true" : "false"); });
      apply();
    });
  });
  q.addEventListener("input", apply);
  q.addEventListener("keydown", function (e) { if (e.key === "Escape") { q.value = ""; apply(); } });
  more.addEventListener("click", function () { expanded = !expanded; apply(); });
  apply();
})();
