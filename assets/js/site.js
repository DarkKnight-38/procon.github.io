/* Procon Infra LLP website: shared behaviour.
   No dependencies. Every feature checks that its markup exists first. */
(function () {
  "use strict";

  // Preview switch: add ?motion=on to a page URL to see the animations even when the device
  // asks for reduced motion (for example Windows "Animation effects" turned off).
  // It lasts for the browser tab; ?motion=auto goes back to following the device setting.
  var motionPref = null;
  try {
    var mq = /[?&]motion=(on|auto)/.exec(location.search);
    if (mq) { if (mq[1] === "on") sessionStorage.setItem("procon-motion", "on"); else sessionStorage.removeItem("procon-motion"); }
    motionPref = sessionStorage.getItem("procon-motion");
  } catch (e) {}
  var reduceMotion = motionPref === "on" ? false : window.matchMedia("(prefers-reduced-motion: reduce)").matches;
  if (motionPref === "on") document.documentElement.classList.add("motion-on");
  var $ = function (sel, root) { return (root || document).querySelector(sel); };
  var $$ = function (sel, root) { return Array.prototype.slice.call((root || document).querySelectorAll(sel)); };

  /* ---------- Capabilities dropdown (desktop) ---------- */
  $$(".has-dropdown").forEach(function (item) {
    var btn = $(".nav__toggle", item);
    var panel = $(".dropdown", item);
    if (!btn || !panel) return;
    var closeTimer;
    function open() { clearTimeout(closeTimer); panel.classList.add("is-open"); btn.setAttribute("aria-expanded", "true"); }
    function close() { panel.classList.remove("is-open"); btn.setAttribute("aria-expanded", "false"); }
    btn.addEventListener("click", function () { panel.classList.contains("is-open") ? close() : open(); });
    item.addEventListener("mouseenter", function () { if (window.matchMedia("(hover: hover)").matches) open(); });
    item.addEventListener("mouseleave", function () { if (window.matchMedia("(hover: hover)").matches) closeTimer = setTimeout(close, 180); });
    item.addEventListener("keydown", function (e) {
      var links = $$("a", panel);
      var i = links.indexOf(document.activeElement);
      if (e.key === "Escape") { close(); btn.focus(); }
      else if (e.key === "ArrowDown") { e.preventDefault(); open(); (links[i + 1] || links[0]).focus(); }
      else if (e.key === "ArrowUp" && i > -1) { e.preventDefault(); (links[i - 1] || btn).focus(); }
    });
    item.addEventListener("focusout", function (e) { if (!item.contains(e.relatedTarget)) close(); });
    document.addEventListener("click", function (e) { if (!item.contains(e.target)) close(); });
  });

  /* ---------- Mobile menu ---------- */
  var menu = $(".mobile-menu");
  if (menu) {
    var lastFocus;
    var openers = $$("[data-menu-open]");
    var closer = $("[data-menu-close]", menu);
    function focusables() { return $$("a[href], button:not([disabled])", menu).filter(function (el) { return el.offsetParent !== null; }); }
    function openMenu() {
      lastFocus = document.activeElement;
      menu.classList.add("is-open");
      document.body.classList.add("menu-open");
      openers.forEach(function (b) { b.setAttribute("aria-expanded", "true"); });
      if (closer) closer.focus();
    }
    function closeMenu() {
      menu.classList.remove("is-open");
      document.body.classList.remove("menu-open");
      openers.forEach(function (b) { b.setAttribute("aria-expanded", "false"); });
      if (lastFocus) lastFocus.focus();
    }
    openers.forEach(function (b) { b.addEventListener("click", openMenu); });
    if (closer) closer.addEventListener("click", closeMenu);
    menu.addEventListener("keydown", function (e) {
      if (e.key === "Escape") { closeMenu(); return; }
      if (e.key !== "Tab") return;
      var f = focusables(); if (!f.length) return;
      var first = f[0], last = f[f.length - 1];
      if (e.shiftKey && document.activeElement === first) { e.preventDefault(); last.focus(); }
      else if (!e.shiftKey && document.activeElement === last) { e.preventDefault(); first.focus(); }
    });
    $$("[data-accordion]", menu).forEach(function (b) {
      var sub = document.getElementById(b.getAttribute("aria-controls"));
      b.addEventListener("click", function () {
        var openNow = b.getAttribute("aria-expanded") !== "true";
        b.setAttribute("aria-expanded", String(openNow));
        if (sub) sub.classList.toggle("is-open", openNow);
        var sign = $(".sign", b); if (sign) sign.textContent = openNow ? "−" : "+";
      });
    });
    $$("a", menu).forEach(function (a) { a.addEventListener("click", function () { if (a.getAttribute("href").charAt(0) === "#") closeMenu(); }); });
  }

  /* ---------- Header: hides when scrolling down, returns when scrolling up ---------- */
  var header = $(".site-header");
  var toTop = $(".to-top");
  var lastY = window.scrollY;
  var ticking = false;
  function onScroll() {
    var y = window.scrollY;
    if (header && !document.body.classList.contains("menu-open")) {
      var h = header.offsetHeight;
      var hidden = header.classList.contains("is-hidden");
      if (y <= h) hidden = false;
      else if (y > lastY + 4) hidden = true;
      else if (y < lastY - 4) hidden = false;
      if (header.contains(document.activeElement)) hidden = false;
      header.classList.toggle("is-hidden", hidden);
      document.body.classList.toggle("header-shown", !hidden && y > h);
      document.documentElement.style.setProperty("--header-shown-h", (h - 1) + "px");
    }
    if (toTop) toTop.classList.toggle("is-visible", y > window.innerHeight * 1.5);
    lastY = y; ticking = false;
  }
  window.addEventListener("scroll", function () { if (!ticking) { ticking = true; requestAnimationFrame(onScroll); } }, { passive: true });
  if (header) header.addEventListener("focusin", function () { header.classList.remove("is-hidden"); });
  if (toTop) toTop.addEventListener("click", function () {
    window.scrollTo({ top: 0, behavior: reduceMotion ? "auto" : "smooth" });
    var skip = $("#main"); if (skip) skip.focus({ preventScroll: true });
  });

  /* ---------- Section navs: story nav (home) and sub nav (capability pages) ---------- */
  $$("[data-spy]").forEach(function (nav) {
    var links = $$("a[href^='#']", nav);
    var targets = links.map(function (a) { return document.getElementById(a.getAttribute("href").slice(1)); });
    if (!("IntersectionObserver" in window)) return;
    var io = new IntersectionObserver(function (entries) {
      entries.forEach(function (en) {
        if (!en.isIntersecting) return;
        var i = targets.indexOf(en.target);
        links.forEach(function (l, j) {
          l.classList.toggle("is-active", j === i);
          if (j === i) l.setAttribute("aria-current", "true"); else l.removeAttribute("aria-current");
        });
      });
    }, { rootMargin: "-35% 0px -55% 0px" });
    targets.forEach(function (t) { if (t) io.observe(t); });
  });

  /* ---------- Project filters (state kept in the URL) ---------- */
  var filterRoot = $("[data-filters]");
  if (filterRoot) {
    var cards = $$("[data-project]");
    var count = $(".result-count");
    var empty = $(".empty-state");
    var state = {};
    var params = new URLSearchParams(location.search);
    $$(".filter-group", filterRoot).forEach(function (g) {
      var key = g.getAttribute("data-key");
      state[key] = params.get(key) || "all";
    });
    function render() {
      $$(".filter-group", filterRoot).forEach(function (g) {
        var key = g.getAttribute("data-key");
        $$(".chip-btn", g).forEach(function (b) { b.setAttribute("aria-pressed", String(b.getAttribute("data-value") === state[key])); });
      });
      var shown = 0;
      cards.forEach(function (c) {
        var ok = Object.keys(state).every(function (k) {
          if (state[k] === "all") return true;
          return (c.getAttribute("data-" + k) || "").split(" ").indexOf(state[k]) > -1;
        });
        c.hidden = !ok; if (ok) shown++;
      });
      if (count) count.textContent = "Showing " + shown + " of " + cards.length + " projects";
      if (empty) empty.classList.toggle("is-visible", shown === 0);
      document.dispatchEvent(new CustomEvent("projects:filtered"));
      var q = new URLSearchParams();
      Object.keys(state).forEach(function (k) { if (state[k] !== "all") q.set(k, state[k]); });
      var qs = q.toString();
      history.replaceState(null, "", location.pathname + (qs ? "?" + qs : ""));
    }
    filterRoot.addEventListener("click", function (e) {
      var b = e.target.closest(".chip-btn"); if (!b) return;
      state[b.closest(".filter-group").getAttribute("data-key")] = b.getAttribute("data-value");
      render();
    });
    $$("[data-filters-reset]").forEach(function (b) {
      b.addEventListener("click", function () { Object.keys(state).forEach(function (k) { state[k] = "all"; }); render(); });
    });
    render();
  }

  /* ---------- Lightbox ---------- */
  var gallery = $("[data-gallery]");
  var lb = $(".lightbox");
  if (gallery && lb) {
    var items = $$("button[data-full]", gallery);
    var img = $("img", lb), cap = $("figcaption", lb), idx = 0, opener;
    if (items.length < 2) { $(".lightbox__prev", lb).hidden = true; $(".lightbox__next", lb).hidden = true; }
    function show(i) {
      idx = (i + items.length) % items.length;
      img.src = items[idx].getAttribute("data-full");
      img.alt = $("img", items[idx]).alt;
      cap.textContent = items[idx].getAttribute("data-caption") || img.alt;
    }
    function closeLb() { lb.classList.remove("is-open"); document.body.classList.remove("menu-open"); if (opener) opener.focus(); }
    items.forEach(function (b, i) {
      b.addEventListener("click", function () { opener = b; show(i); lb.classList.add("is-open"); document.body.classList.add("menu-open"); $(".lightbox__close", lb).focus(); });
    });
    $(".lightbox__close", lb).addEventListener("click", closeLb);
    $(".lightbox__prev", lb).addEventListener("click", function () { show(idx - 1); });
    $(".lightbox__next", lb).addEventListener("click", function () { show(idx + 1); });
    lb.addEventListener("click", function (e) { if (e.target === lb) closeLb(); });
    lb.addEventListener("keydown", function (e) {
      if (e.key === "Escape") closeLb();
      else if (e.key === "ArrowLeft") show(idx - 1);
      else if (e.key === "ArrowRight") show(idx + 1);
      else if (e.key === "Tab") {
        var f = $$("button", lb), first = f[0], last = f[f.length - 1];
        if (e.shiftKey && document.activeElement === first) { e.preventDefault(); last.focus(); }
        else if (!e.shiftKey && document.activeElement === last) { e.preventDefault(); first.focus(); }
      }
    });
  }

  /* ---------- Enquiry forms ----------
     States: validation errors (summary + inline), sending, sent, failed, and email hand-off.
     A form only reports "sent" after a configured data-endpoint answers with success.
     With no endpoint, the enquiry is handed to the visitor's email app and the page says
     plainly that it is not sent until they press send there. */
  $$("form[data-enquiry]").forEach(function (form) {
    var card = form.parentNode;
    var sent = card.querySelector("[data-state=sent]");
    var handoff = card.querySelector("[data-state=handoff]");
    var summary = form.querySelector(".form-summary");
    var failBox = form.querySelector(".form-error");
    var btn = form.querySelector("button[type=submit]");
    var endpoint = form.getAttribute("data-endpoint");
    var modeNote = form.querySelector("[data-mode-note]");
    if (endpoint && modeNote) modeNote.hidden = true;

    var cap = new URLSearchParams(location.search).get("capability");
    var sel = form.querySelector("select[name=capability]");
    if (cap && sel && sel.querySelector("option[value='" + cap + "']")) sel.value = cap;

    function labelOf(field) {
      var l = field.querySelector("label");
      return l ? l.textContent.replace("*", "").trim() : "This field";
    }
    function check(field) {
      var input = field.querySelector("input, select, textarea");
      if (!input) return true;
      var ok = input.type === "checkbox" ? input.checked || !input.required : input.checkValidity();
      field.classList.toggle("has-error", !ok);
      input.setAttribute("aria-invalid", String(!ok));
      return ok;
    }
    $$(".field", form).forEach(function (f) {
      var input = f.querySelector("input, select, textarea");
      if (!input) return;
      input.addEventListener("blur", function () { if (f.classList.contains("has-error") || (input.value && input.type !== "checkbox")) check(f); });
      input.addEventListener("input", function () { if (f.classList.contains("has-error")) check(f); });
      input.addEventListener("change", function () { if (f.classList.contains("has-error")) check(f); });
    });
    form.setAttribute("novalidate", "");

    function setBusy(busy) {
      btn.disabled = busy;
      btn.classList.toggle("is-busy", busy);
      form.setAttribute("aria-busy", String(busy));
      btn.innerHTML = busy ? "Sending…" : btn.getAttribute("data-label") + ' <span class="arrow" aria-hidden="true">→</span>';
    }
    function show(state) {
      form.hidden = true;
      state.classList.add("is-visible");
      state.focus();
    }
    var back = card.querySelector("[data-form-back]");
    if (back) back.addEventListener("click", function () {
      handoff.classList.remove("is-visible"); form.hidden = false; btn.focus();
    });

    form.addEventListener("submit", function (e) {
      e.preventDefault();
      var trap = form.querySelector(".hp input");
      if (trap && trap.value) return; // spam trap
      if (failBox) failBox.hidden = true;
      var bad = $$(".field", form).filter(function (f) { return !check(f); });
      if (bad.length) {
        if (summary) {
          var ul = summary.querySelector("ul");
          ul.innerHTML = "";
          bad.forEach(function (f) {
            var input = f.querySelector("input, select, textarea");
            var li = document.createElement("li");
            var a = document.createElement("a");
            a.href = "#" + input.id;
            a.textContent = f.querySelector(".error") ? f.querySelector(".error").textContent : labelOf(f);
            a.addEventListener("click", function (ev) { ev.preventDefault(); input.focus(); });
            li.appendChild(a); ul.appendChild(li);
          });
          summary.hidden = false;
          summary.focus();
        } else {
          bad[0].querySelector("input, select, textarea").focus();
        }
        return;
      }
      if (summary) summary.hidden = true;

      var data = new FormData(form);
      if (endpoint) {
        setBusy(true);
        fetch(endpoint, { method: "POST", body: data, headers: { Accept: "application/json" } })
          .then(function (r) { if (!r.ok) throw new Error(String(r.status)); setBusy(false); show(sent); })
          .catch(function () { setBusy(false); if (failBox) { failBox.hidden = false; failBox.focus && failBox.setAttribute("tabindex", "-1"); failBox.focus(); } });
      } else {
        var lines = [];
        data.forEach(function (v, k) { if (k !== "website" && k !== "consent" && v) lines.push(k.charAt(0).toUpperCase() + k.slice(1) + ": " + v); });
        var to = form.getAttribute("data-mailto") || "info@proconwow.in";
        location.href = "mailto:" + to + "?subject=" + encodeURIComponent("Project enquiry from the website") + "&body=" + encodeURIComponent(lines.join("\n"));
        show(handoff);
      }
    });
  });

  /* ---------- Scroll reveal (v7) ----------
     Content is visible by default (no JS, reduced motion, no IntersectionObserver).
     With JS, items resolve from a slight blur and offset as they scroll into view, and
     reset once fully out of view:
     headings and text rise slightly, split columns and side panels slide in from their
     own side, grid cards rise in a short stagger. Carousels, the header and heroes are
     left alone. Anything focused or printed is shown at once. */
  (function () {
    if (reduceMotion || !("IntersectionObserver" in window)) return;
    var SKIP = ".carousel, .build3d__layout, .site-header, .mobile-menu, .pillnav, .hero, .page-hero, .cs-hero, .proof-wrap, .site-footer, .lightbox";
    var picks = [];
    var narrow = window.innerWidth < 700;
    function add(el, kind, delay) {
      if (!el || el.__rv || el.closest(SKIP)) return;
      if (narrow) kind = "up"; // no sideways movement on small screens
      el.__rv = { kind: kind, delay: delay || 0 }; picks.push(el);
    }
    $$(".split").forEach(function (sp) {
      var kids = Array.prototype.slice.call(sp.children);
      kids.forEach(function (k, i) { add(k, kids.length > 1 ? (i === 0 ? "left" : "right") : "up"); });
    });
    $$(".side-panel, .glance").forEach(function (el) { add(el, "right"); });
    $$(".grid-2").forEach(function (g) {
      Array.prototype.slice.call(g.children).forEach(function (k, i) { add(k, i % 2 ? "right" : "left"); });
    });
    $$(".cap-grid, .grid-3, .grid-4, .reason-list, .steps, .icon-row, .fact-cards, .stages__grid").forEach(function (g) {
      Array.prototype.slice.call(g.children).forEach(function (k) { add(k, "up"); });
    });
    $$(".timeline > li").forEach(function (li) { add(li, "left"); });
    $$(".section-head, .cs-section, .reveal, .cta-band__inner, .epc__step, .reason-row, .compare__box, .person, .office, .story-panel, .org, .media, .prev-next").forEach(function (el) { add(el, "up"); });
    // never animate an item inside another animated item
    picks = picks.filter(function (el) {
      for (var n = el.parentElement; n; n = n.parentElement) if (n.__rv) return false;
      return true;
    });
    // Repeating reveal: an item eases in each time it scrolls into view, and slips back to
    // its offset once it has fully left the screen (so the reset itself is never seen).
    var vh = window.innerHeight;
    function settle(el) {
      clearTimeout(el.__rvT);
      el.__rvT = setTimeout(function () { el.classList.remove("rv-wait", "rv-in", "rv-now"); el.style.removeProperty("--rv-d"); }, 800 + el.__rv.delay);
    }
    function show(el, delay) {
      if (!el.classList.contains("rv-wait") || el.classList.contains("rv-in")) return;
      el.__rv.delay = delay || 0;
      if (delay) el.style.setProperty("--rv-d", delay + "ms"); else el.style.removeProperty("--rv-d");
      el.classList.add("rv-in");
      settle(el); // afterwards the item is back to normal, so card hover effects are untouched
    }
    function hide(el) {
      clearTimeout(el.__rvT);
      el.classList.remove("rv-in", "rv-now");
      el.style.removeProperty("--rv-d");
      el.classList.add("rv-wait");
    }
    picks.forEach(function (el) {
      el.setAttribute("data-rv", el.__rv.kind);
      if (el.getBoundingClientRect().top > vh * 0.98) el.classList.add("rv-wait"); // below the first screen
    });
    var io = new IntersectionObserver(function (entries) {
      // items arriving together resolve in reading order, 60 ms apart (at most 300 ms)
      var batch = [];
      entries.forEach(function (en) {
        if (!en.isIntersecting) hide(en.target);
        else if (en.intersectionRatio >= 0.1 || en.intersectionRect.height >= 100) batch.push(en);
      });
      batch.sort(function (a, b) { return (a.boundingClientRect.top - b.boundingClientRect.top) || (a.boundingClientRect.left - b.boundingClientRect.left); });
      batch.forEach(function (en, i) { show(en.target, Math.min(i, 5) * 60); });
    }, { threshold: [0, 0.02, 0.05, 0.1, 0.2, 0.4] });
    picks.forEach(function (el) { io.observe(el); });
    var showAll = function () { picks.forEach(show); };
    window.addEventListener("beforeprint", showAll);
    document.addEventListener("focusin", function (e) {
      // keyboard focus never lands on blurred content: reveal at once, without the fade
      for (var n = e.target; n && n !== document; n = n.parentNode) if (n.classList && n.classList.contains("rv-wait")) { n.classList.add("rv-now"); show(n); break; }
    });
  })();

  /* ---------- Header pill (v8) ----------
     The pill marks the current page only. It is measured after the web font has loaded,
     re-measured whenever the navigation changes size (ResizeObserver, resize, fonts,
     back/forward cache), and never follows hover, focus or the Capabilities dropdown,
     so it cannot jump or drift. Arriving from another page, it glides from the item
     that was current there. If it cannot be measured, it stays hidden and the current
     link keeps its own static highlight (CSS), so the indicator is never misplaced. */
  (function () {
    var nav = $("[data-navpill]"); if (!nav) return;
    var pill = $(".nav__pill", nav); if (!pill) return;
    var current = $$(":scope > ul > li > a, :scope > ul > li > .nav__toggle", nav).filter(function (el) {
      return el.getAttribute("aria-current") === "page" || el.parentNode.classList.contains("is-current");
    })[0] || null;
    var KEY = "procon-navpill";
    var last = null; // last rect we applied, to skip no-op updates

    function measure() {
      if (!current || !nav.offsetWidth || !current.offsetWidth) return null;
      var n = nav.getBoundingClientRect(), r = current.getBoundingClientRect();
      if (!r.width || !r.height) return null;
      return { x: r.left - n.left - nav.clientLeft, y: r.top - n.top - nav.clientTop, w: r.width, h: r.height }; // pill is placed inside the nav's border
    }
    function apply(m, animate) {
      nav.classList.toggle("nav--still", !animate || reduceMotion);
      pill.style.width = m.w + "px"; pill.style.height = m.h + "px";
      pill.style.transform = "translate(" + m.x.toFixed(2) + "px," + m.y.toFixed(2) + "px)";
      last = m;
    }
    function off() { nav.classList.remove("nav--pill"); pill.style.opacity = "0"; last = null; }
    function on() { pill.style.opacity = "1"; nav.classList.add("nav--pill"); }
    function sync(animate) {
      var m = measure();
      if (!m) { off(); return; }
      if (last && Math.abs(last.x - m.x) < 0.5 && Math.abs(last.w - m.w) < 0.5 && Math.abs(last.y - m.y) < 0.5 && Math.abs(last.h - m.h) < 0.5) return;
      apply(m, animate);
      on();
    }

    // remember where the pill rests, for the next page's glide
    $$(":scope > ul > li > a", nav).forEach(function (a) {
      a.addEventListener("click", function () {
        try { if (last && a !== current) sessionStorage.setItem(KEY, JSON.stringify({ x: last.x, y: last.y, w: last.w, h: last.h, vw: window.innerWidth })); } catch (e) {}
      });
    });

    function start() {
      var prev = null;
      try { prev = JSON.parse(sessionStorage.getItem(KEY) || "null"); sessionStorage.removeItem(KEY); } catch (e) {}
      var m = measure();
      if (!m) { off(); return; }
      if (prev && !reduceMotion && prev.vw === window.innerWidth && Math.abs(prev.h - m.h) < 2) {
        apply(prev, false); on();
        void pill.offsetWidth; // commit the start position before gliding
        requestAnimationFrame(function () { requestAnimationFrame(function () { last = null; sync(true); }); });
      } else { apply(m, false); on(); }
      requestAnimationFrame(function () { nav.classList.remove("nav--still"); });
    }

    // wait for the web font so the first measurement is the final one (max 600 ms)
    var started = false;
    function go() { if (started) return; started = true; start(); }
    if (document.fonts && document.fonts.ready) { document.fonts.ready.then(go); setTimeout(go, 600); } else go();

    var queued = false;
    function later() { if (queued) return; queued = true; requestAnimationFrame(function () { queued = false; if (started) sync(false); }); }
    if ("ResizeObserver" in window) { var ro = new ResizeObserver(later); ro.observe(nav); if (current) ro.observe(current); }
    window.addEventListener("resize", later);
    window.addEventListener("pageshow", function (e) { if (e.persisted) { last = null; later(); } });
    if (document.fonts && document.fonts.addEventListener) document.fonts.addEventListener("loadingdone", later);
  })();

  /* =====================================================================
     Effects (v4): odometers, depth carousel, gliding pills, particle grid.
     Each one enhances markup that already works without JavaScript.
     ===================================================================== */

  /* ---------- 1. Number odometers ----------
     The real number stays in the DOM for screen readers and shows if JavaScript is off.
     With JavaScript, a decorative copy waits at zero and rolls to the final value once,
     only after the visitor has scrolled and that number is fully in view.
     Nothing animates on page load, even if a number is already on screen. */
  (function () {
    var odos = $$("[data-odometer]").filter(function (el) { return /^\d+$/.test(el.getAttribute("data-odometer")); });
    if (!odos.length || reduceMotion || !("IntersectionObserver" in window)) return;
    var hasScrolled = false, inView = new Set();
    odos.forEach(function (el) {
      var value = el.getAttribute("data-odometer");
      var sr = document.createElement("span"); sr.className = "visually-hidden"; sr.textContent = value;
      var roll = document.createElement("span"); roll.className = "odo__roll"; roll.setAttribute("aria-hidden", "true");
      value.split("").forEach(function (d) {
        var col = document.createElement("span"); col.className = "odo__col";
        var strip = document.createElement("span"); strip.className = "odo__strip";
        for (var i = 0; i <= 9; i++) { var n = document.createElement("span"); n.textContent = i; strip.appendChild(n); }
        strip.setAttribute("data-digit", d);
        col.appendChild(strip); roll.appendChild(col);
      });
      el.textContent = ""; el.appendChild(sr); el.appendChild(roll);
      el.classList.add("odo--ready");
    });
    function run(el) {
      if (el.classList.contains("odo--done")) return;
      el.classList.add("odo--done");
      $$(".odo__strip", el).forEach(function (st, k) {
        st.style.transitionDelay = (k * 90) + "ms";
        st.style.transform = "translateY(-" + (Number(st.getAttribute("data-digit")) * 10) + "%)";
      });
      io.unobserve(el);
    }
    var io = new IntersectionObserver(function (entries) {
      entries.forEach(function (en) {
        if (en.isIntersecting) { inView.add(en.target); if (hasScrolled) run(en.target); }
        else inView.delete(en.target);
      });
    }, { threshold: 1 });
    odos.forEach(function (el) { io.observe(el); });
    window.addEventListener("scroll", function onFirstScroll() {
      if (window.scrollY < 2) return;
      hasScrolled = true;
      inView.forEach(run);
    }, { passive: true });
  })();

  /* ---------- 2. Depth carousel ----------
     Used for every section that browses several projects. Works with the project filters:
     hidden (filtered-out) slides are skipped, and with fewer than two visible projects the
     carousel falls back to the plain card layout. */
  $$("[data-carousel]").forEach(function (root) {
    var track = $(".carousel__track", root);
    var all = $$(".carousel__slide", root);
    if (all.length < 2) return;
    var slides = [], idx = 0, lastPointer = 0;

    var controls = document.createElement("div");
    controls.className = "carousel__controls";
    controls.innerHTML =
      '<button class="carousel__btn" type="button" data-dir="-1" aria-label="Previous project"><span aria-hidden="true">←</span></button>' +
      '<div class="carousel__dots" role="group" aria-label="Choose a project"></div>' +
      '<p class="carousel__pos" aria-live="polite"></p>' +
      '<button class="carousel__btn" type="button" data-dir="1" aria-label="Next project"><span aria-hidden="true">→</span></button>';
    root.appendChild(controls);
    var dots = $(".carousel__dots", controls), pos = $(".carousel__pos", controls);

    function rel(i) { var n = slides.length, d = (i - idx + n) % n; return d > n / 2 ? d - n : d; }
    function layout() {
      if (!root.classList.contains("carousel--on")) { track.style.height = ""; return; }
      var h = 0; slides.forEach(function (s) { h = Math.max(h, s.offsetHeight); });
      track.style.height = h + "px";
    }
    function render() {
      all.forEach(function (s) { s.removeAttribute("data-pos"); s.classList.remove("is-active"); });
      slides.forEach(function (s, i) {
        var r = rel(i);
        s.setAttribute("data-pos", r === 0 ? "0" : Math.abs(r) > 1 ? "far" : r < 0 ? "-1" : "1");
        s.classList.toggle("is-active", r === 0);
      });
      $$(".carousel__dot", dots).forEach(function (d, i) { d.setAttribute("aria-current", i === idx ? "true" : "false"); });
      pos.innerHTML = '<span class="visually-hidden">Project </span>' + (idx + 1) + ' <span aria-hidden="true">/</span><span class="visually-hidden"> of</span> ' + slides.length;
    }
    function go(i) { if (slides.length) { idx = (i + slides.length) % slides.length; render(); } }
    function refresh() {
      slides = all.filter(function (s) { return !s.hidden; });
      var on = slides.length >= 2;
      root.classList.add("carousel--still");
      root.classList.toggle("carousel--on", on);
      track.classList.toggle("grid-3", !on);
      controls.hidden = !on;
      dots.innerHTML = "";
      slides.forEach(function (s, i) {
        s.setAttribute("aria-label", (i + 1) + " of " + slides.length + ": " + s.getAttribute("data-name"));
        var b = document.createElement("button");
        b.type = "button"; b.className = "carousel__dot";
        b.setAttribute("aria-label", "Show project " + (i + 1) + ": " + s.getAttribute("data-name"));
        b.addEventListener("click", function () { go(i); });
        dots.appendChild(b);
      });
      idx = 0;
      if (on) render(); else all.forEach(function (s) { s.removeAttribute("data-pos"); s.classList.remove("is-active"); });
      layout();
      requestAnimationFrame(function () { requestAnimationFrame(function () { root.classList.remove("carousel--still"); }); });
    }
    $$(".carousel__btn", controls).forEach(function (b) { b.addEventListener("click", function () { go(idx + Number(b.getAttribute("data-dir"))); }); });
    root.addEventListener("keydown", function (e) {
      if (!root.classList.contains("carousel--on")) return;
      if (e.key === "ArrowLeft") { e.preventDefault(); go(idx - 1); }
      else if (e.key === "ArrowRight") { e.preventDefault(); go(idx + 1); }
    });
    // A click on a card behind the active one brings it forward instead of following its link.
    // Every card link stays in the tab order; focusing one by keyboard brings it to the front.
    all.forEach(function (s) {
      s.addEventListener("click", function (e) {
        var i = slides.indexOf(s);
        if (root.classList.contains("carousel--on") && i > -1 && i !== idx) { e.preventDefault(); go(i); }
      });
      s.addEventListener("focusin", function () {
        var i = slides.indexOf(s);
        if (root.classList.contains("carousel--on") && i > -1 && i !== idx && Date.now() - lastPointer > 600) go(i);
      });
    });
    var startX = null, startY = null, moved = false;
    track.addEventListener("pointerdown", function (e) { lastPointer = Date.now(); startX = e.clientX; startY = e.clientY; moved = false; });
    track.addEventListener("pointermove", function (e) { if (startX !== null && Math.abs(e.clientX - startX) > 8) moved = true; });
    track.addEventListener("pointerup", function (e) {
      if (startX === null || !root.classList.contains("carousel--on")) { startX = null; return; }
      var dx = e.clientX - startX, dy = e.clientY - startY;
      if (Math.abs(dx) > 40 && Math.abs(dx) > Math.abs(dy)) go(idx + (dx < 0 ? 1 : -1));
      startX = null;
    });
    track.addEventListener("pointercancel", function () { startX = null; });
    track.addEventListener("dragstart", function (e) { e.preventDefault(); });
    $$("a, img", track).forEach(function (a) { a.setAttribute("draggable", "false"); });
    track.addEventListener("click", function (e) { if (moved) { e.preventDefault(); e.stopPropagation(); moved = false; } }, true);
    window.addEventListener("resize", layout);
    if (document.fonts && document.fonts.ready) document.fonts.ready.then(layout);
    document.addEventListener("projects:filtered", refresh);
    refresh();
  });

  /* ---------- 3. Gliding section pills (capability pages) ---------- */
  $$("[data-pills]").forEach(function (nav) {
    var wrap = $(".pills", nav);
    var glider = $(".pills__glider", nav);
    var links = $$("a[href^='#']", nav);
    var targets = links.map(function (a) { return document.getElementById(a.getAttribute("href").slice(1)); });
    var current = -1, lockUntil = 0;
    function place(i, instant) {
      if (i === current && !instant) return;
      current = i;
      links.forEach(function (l, j) {
        l.classList.toggle("is-active", j === i);
        if (j === i) l.setAttribute("aria-current", "location"); else l.removeAttribute("aria-current");
      });
      var a = links[i]; if (!a) return;
      if (instant) glider.style.transition = "none";
      glider.style.width = a.offsetWidth + "px";
      glider.style.transform = "translateX(" + a.offsetLeft + "px)";
      if (instant) { glider.offsetWidth; glider.style.transition = ""; }
      // keep the active pill in view when the row scrolls sideways on small screens
      var left = a.offsetLeft - 16, right = a.offsetLeft + a.offsetWidth + 16;
      if (left < wrap.scrollLeft || right > wrap.scrollLeft + wrap.clientWidth) {
        wrap.scrollTo({ left: left, behavior: reduceMotion ? "auto" : "smooth" });
      }
    }
    nav.classList.add("pillnav--on");
    place(0, true);
    links.forEach(function (a, i) {
      a.addEventListener("click", function (e) {
        var t = targets[i]; if (!t) return;
        e.preventDefault();
        place(i);
        lockUntil = Date.now() + 900;
        // hide the site header while jumping so it cannot cover the heading
        var hdr = $(".site-header"); if (hdr) hdr.classList.add("is-hidden");
        document.body.classList.remove("header-shown");
        var y = t.getBoundingClientRect().top + window.scrollY - nav.offsetHeight - 12;
        window.scrollTo({ top: y, behavior: reduceMotion ? "auto" : "smooth" });
        history.replaceState(null, "", "#" + t.id);
        if (!t.hasAttribute("tabindex")) t.setAttribute("tabindex", "-1");
        t.focus({ preventScroll: true });
      });
    });
    function spy() {
      if (Date.now() < lockUntil) return;
      var line = nav.getBoundingClientRect().bottom + 40, best = 0;
      targets.forEach(function (t, i) { if (t && t.getBoundingClientRect().top <= line) best = i; });
      place(best);
    }
    window.addEventListener("scroll", function () { requestAnimationFrame(spy); }, { passive: true });
    window.addEventListener("resize", function () { place(current, true); });
    if (document.fonts && document.fonts.ready) document.fonts.ready.then(function () { place(current, true); });
    if (location.hash) { var k = targets.findIndex(function (t) { return t && "#" + t.id === location.hash; }); if (k > -1) place(k, true); }
  });

  /* ---------- 4. Particle grid (homepage hero and page heroes) ----------
     A structural grid of points and fine lines, drawn behind the hero text.
     - Always drawn once as a still image (so it shows on every device).
     - Scatter-and-settle animation only for mouse/trackpad users without reduced motion,
       on devices that are not low-powered; it runs only while something is moving.
     - pointer-events: none on the canvas, so clicks and scrolling are untouched.
     data-particles="light" draws navy lines for the pale inner-page heroes. */
  function initParticles(canvas) {
    if (!canvas.getContext) return;
    var ctx = canvas.getContext("2d"); if (!ctx) return;
    var host = canvas.parentNode;
    var light = canvas.getAttribute("data-particles") === "light";
    var rgb = light ? "19,41,92" : "201,212,238";
    var lineA = light ? 0.26 : 0.34, dotA = light ? 0.45 : 0.62;
    var conn = navigator.connection || {};
    var lowPower = (navigator.hardwareConcurrency && navigator.hardwareConcurrency <= 2) || conn.saveData === true;
    var canHover = window.matchMedia("(any-hover: hover)").matches || window.matchMedia("(hover: hover)").matches;
    var animate = canHover && !reduceMotion && !lowPower;
    var dpr = Math.min(window.devicePixelRatio || 1, 1.5);
    var pts = [], W = 0, H = 0, mouse = { x: -9999, y: -9999 }, running = false, visible = true, raf = 0;
    var LINK = 96, RADIUS = 120;
    function build() {
      W = host.clientWidth; H = host.clientHeight;
      if (!W || !H) return;
      canvas.width = Math.round(W * dpr); canvas.height = Math.round(H * dpr);
      ctx.setTransform(dpr, 0, 0, dpr, 0, 0);
      pts = [];
      var step = W < 700 ? 64 : 72;
      var seed = 7; function rnd() { seed = (seed * 9301 + 49297) % 233280; return seed / 233280; }
      for (var y = step * 0.5; y < H + step; y += step) {
        for (var x = step * 0.5; x < W + step; x += step) {
          var hx = x + (rnd() - .5) * 24, hy = y + (rnd() - .5) * 24;
          // fade points out towards the headline side so text stays clean
          var a = Math.min(1, Math.max(0.15, (hx / W - 0.25) * 1.6));
          pts.push({ hx: hx, hy: hy, x: hx, y: hy, vx: 0, vy: 0, a: a });
        }
      }
      draw();
    }
    function draw() {
      ctx.clearRect(0, 0, W, H);
      ctx.lineWidth = 1;
      for (var i = 0; i < pts.length; i++) {
        var p = pts[i];
        for (var j = i + 1; j < pts.length; j++) {
          var q = pts[j], dx = p.x - q.x, dy = p.y - q.y;
          if (dx > LINK || dx < -LINK || dy > LINK || dy < -LINK) continue;
          var d2 = dx * dx + dy * dy;
          if (d2 < LINK * LINK) {
            var al = lineA * (1 - Math.sqrt(d2) / LINK) * Math.min(p.a, q.a);
            ctx.strokeStyle = "rgba(" + rgb + "," + al.toFixed(3) + ")";
            ctx.beginPath(); ctx.moveTo(p.x, p.y); ctx.lineTo(q.x, q.y); ctx.stroke();
          }
        }
      }
      for (var k = 0; k < pts.length; k++) {
        ctx.fillStyle = "rgba(" + rgb + "," + (dotA * pts[k].a).toFixed(3) + ")";
        ctx.fillRect(pts[k].x - 1.5, pts[k].y - 1.5, 3, 3);
      }
    }
    function tick() {
      var moving = false;
      for (var i = 0; i < pts.length; i++) {
        var p = pts[i], dx = p.x - mouse.x, dy = p.y - mouse.y, d2 = dx * dx + dy * dy;
        if (d2 < RADIUS * RADIUS && d2 > 0.01) {
          var d = Math.sqrt(d2), f = (1 - d / RADIUS) * 1.8;
          p.vx += dx / d * f; p.vy += dy / d * f;
        }
        p.vx += (p.hx - p.x) * 0.04; p.vy += (p.hy - p.y) * 0.04;
        p.vx *= 0.85; p.vy *= 0.85;
        p.x += p.vx; p.y += p.vy;
        if (Math.abs(p.vx) > 0.03 || Math.abs(p.vy) > 0.03) moving = true;
      }
      // At rest: stop the loop. If the pointer has left, snap exactly home.
      if (!moving && mouse.x < -1000) pts.forEach(function (p) { p.x = p.hx; p.y = p.hy; p.vx = p.vy = 0; });
      draw();
      if (moving && visible && !document.hidden) raf = requestAnimationFrame(tick); else running = false;
      canvas.setAttribute("data-running", String(running));
    }
    function kick() { if (animate && !running && visible) { running = true; raf = requestAnimationFrame(tick); } }
    if (animate) {
      host.addEventListener("pointermove", function (e) {
        if (e.pointerType === "touch") return;
        var r = canvas.getBoundingClientRect(); mouse.x = e.clientX - r.left; mouse.y = e.clientY - r.top; kick();
      }, { passive: true });
      host.addEventListener("pointerleave", function () { mouse.x = mouse.y = -9999; kick(); });
      if ("IntersectionObserver" in window) {
        new IntersectionObserver(function (en) { visible = en[0].isIntersecting; if (!visible) { cancelAnimationFrame(raf); running = false; } }).observe(host);
      }
    }
    var rt; window.addEventListener("resize", function () { clearTimeout(rt); rt = setTimeout(build, 200); });
    canvas.classList.add("is-on");
    canvas.setAttribute("data-mode", animate ? "interactive" : (reduceMotion ? "static-reduced-motion" : (lowPower ? "static-low-power" : "static-touch")));
    build();
    if (document.fonts && document.fonts.ready) document.fonts.ready.then(build);
  }
  $$("[data-particles]").forEach(initParticles);

  /* ---------- Year in footer ---------- */
  $$("[data-year]").forEach(function (el) { el.textContent = new Date().getFullYear(); });
})();
