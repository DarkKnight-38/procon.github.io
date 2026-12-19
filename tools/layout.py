"""Shared layout for the Procon Infra LLP static site.

Every page is written as <folder>/index.html. Links are relative so the site
works when opened straight from disk and on any static host.
Set CLEAN_URLS = True before building for a server that maps /about/ to
/about/index.html (almost all do) to drop "index.html" from links.
"""
import os
import posixpath

CLEAN_URLS = False

# Photos are switched off for now (Pat, 19 Dec 2026: "remove all the pictures").
# Set to True to bring them back once Procon supplies good-quality photos.
PHOTOS = False

SITE = {
    "name": "Procon Infra LLP",
    "tagline": "Way of Working",
    "descriptor": "Engineering Excellence Through Turnkey Execution",
    # Phone: the brand guidelines list the Chennai number; the old site listed
    # Puducherry numbers (+91-413-2242443 / 2244435). Confirm before launch.
    "phone_display": "+91 44 4202 9791",
    "phone_tel": "+914442029791",
    "email": "info@proconwow.in",
    "web": "www.proconwow.in",
    "hours": "Monday to Saturday, 9:30 AM to 6:30 PM IST",
    "head_office": [
        "Ozone Premia, Door No. 39 (23), 7th Floor",
        "Dr. Radhakrishnan Salai, Mylapore",
        "Chennai – 600004",
    ],
    "reg_office": [
        "No. 8, Old No. 252, Anandarangapillai Nagar",
        "Kamaraj Salai",
        "Puducherry – 605008",
    ],
}

CAPS = [
    {
        "slug": "civil-infrastructure", "num": "01", "name": "Civil & Infrastructure",
        "short": "Foundations, RCC, industrial flooring and external works.",
        "img": "civil-foundations.jpg", "alt": "Foundation pedestals with reinforcement bars on an industrial site",
    },
    {
        "slug": "peb-structural-steel", "num": "02", "name": "PEB & Structural Steel",
        "short": "Pre-engineered buildings and structural steel, through our Metalscope India division.",
        "img": "peb-erection.jpg", "alt": "Steel portal frames being erected with cranes",
    },
    {
        "slug": "composite-construction", "num": "03", "name": "Composite Construction",
        "short": "Steel-concrete systems for higher strength and faster construction.",
        "img": "composite-box-girder.jpg", "alt": "Fabricated steel box girder with shear studs on the top flange",
    },
    {
        "slug": "mep-utilities", "num": "04", "name": "MEP & Utilities",
        "short": "Electrical, HVAC, plumbing and fire protection, coordinated with the build.",
        "img": None, "alt": "",
    },
]

NAV = [
    ("home", "Home"),
    ("about", "About"),
    ("capabilities", "Capabilities"),
    ("process", "Process"),
    ("why-procon", "Why Procon"),
    ("projects", "Projects"),
    ("contact", "Contact"),
]


def nav_href(p, key):
    return p.url("" if key == "home" else key)


def nav_is_current(p, key):
    return p.current == key or (key == "home" and p.key == "")

ICONS = {
    "cap-civil-infrastructure": '<svg viewBox="0 0 32 32" fill="none" stroke="currentColor" stroke-width="2" aria-hidden="true"><path d="M3 27h26"/><path d="M7 27v-6h18v6"/><path d="M12 21v-7h8v7"/><path d="M16 14V5"/><path d="M13 8h6"/><path d="M10 24h2M15 24h2M20 24h2" stroke-width="1.5"/></svg>',
    "cap-peb-structural-steel": '<svg viewBox="0 0 32 32" fill="none" stroke="currentColor" stroke-width="2" aria-hidden="true"><path d="M5 28V13M27 28V13"/><path d="M3 14L16 5l13 9"/><path d="M5 16l11-7 11 7" stroke-width="1.5"/><path d="M11 28V12M21 28V12" stroke-dasharray="2 3" stroke-width="1.5"/><path d="M2 28h28"/></svg>',
    "cap-composite-construction": '<svg viewBox="0 0 32 32" fill="none" stroke="currentColor" stroke-width="2" aria-hidden="true"><path d="M3 7h26v6H3z"/><path d="M8 13v-3M13 13v-3M19 13v-3M24 13v-3" stroke-width="1.5"/><path d="M6 15h20M16 15v10M6 25h20"/></svg>',
    "cap-mep-utilities": '<svg viewBox="0 0 32 32" fill="none" stroke="currentColor" stroke-width="2" aria-hidden="true"><path d="M3 9h11a5 5 0 0 1 5 5v15"/><path d="M3 14h9a2 2 0 0 1 2 2v13"/><path d="M23 3l-4 8h5l-3 7" stroke-width="1.8"/><circle cx="26" cy="25" r="3"/></svg>',
    "menu": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" aria-hidden="true"><path d="M3 6h18M3 12h18M3 18h18"/></svg>',
    "close": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" aria-hidden="true"><path d="M5 5l14 14M19 5L5 19"/></svg>',
    "phone": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" aria-hidden="true"><path d="M5 3h4l2 5-2.5 1.5a11 11 0 0 0 6 6L16 13l5 2v4a2 2 0 0 1-2 2A16 16 0 0 1 3 5a2 2 0 0 1 2-2z"/></svg>',
    "up": '<svg viewBox="0 0 24 24" width="22" height="22" fill="none" stroke="currentColor" stroke-width="2.4" aria-hidden="true"><path d="M12 19V5M5 12l7-7 7 7"/></svg>',
    "shield": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" aria-hidden="true"><path d="M12 3l8 3v6c0 5-3.5 8-8 9-4.5-1-8-4-8-9V6z"/><path d="M8.5 12l2.5 2.5 4.5-5"/></svg>',
    "ruler": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" aria-hidden="true"><path d="M3 17L17 3l4 4L7 21z"/><path d="M7 13l2 2M10 10l2 2M13 7l2 2"/></svg>',
    "target": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" aria-hidden="true"><circle cx="12" cy="12" r="9"/><circle cx="12" cy="12" r="5"/><circle cx="12" cy="12" r="1.5"/></svg>',
    "handshake": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" aria-hidden="true"><path d="M2 12l4-4 4 2 4-3 4 3 4 2"/><path d="M6 8v6l5 5 2-2 2 2 3-3V10"/></svg>',
    "layers": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" aria-hidden="true"><path d="M12 3l9 5-9 5-9-5z"/><path d="M3 13l9 5 9-5"/></svg>',
    "clock": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" aria-hidden="true"><circle cx="12" cy="12" r="9"/><path d="M12 7v5l3 3"/></svg>',
    "people": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" aria-hidden="true"><circle cx="9" cy="8" r="3.5"/><path d="M2.5 20a6.5 6.5 0 0 1 13 0"/><circle cx="17" cy="9" r="2.5"/><path d="M16 14a5 5 0 0 1 6 5"/></svg>',
    "check": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" aria-hidden="true"><rect x="3" y="3" width="18" height="18"/><path d="M7.5 12l3 3 6-6"/></svg>',
    "gear": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" aria-hidden="true"><circle cx="12" cy="12" r="3.2"/><path d="M12 2v3M12 19v3M2 12h3M19 12h3M4.9 4.9l2.1 2.1M17 17l2.1 2.1M4.9 19.1L7 17M17 7l2.1-2.1"/></svg>',
    "leaf": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" aria-hidden="true"><path d="M5 19C5 9 11 4 20 4c0 9-5 15-15 15z"/><path d="M5 19l8-8"/></svg>',
    "tool": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" aria-hidden="true"><path d="M14.5 5.5a4 4 0 0 0 5 5L11 19a2.1 2.1 0 0 1-3-3z"/><path d="M14.5 5.5L17 3l4 4-2.5 2.5"/></svg>',
}


# ---- v6: extra line icons, same 24-unit grid and 2px stroke as the set above ----
def _ic(body):
    return '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" aria-hidden="true">' + body + '</svg>'

ICONS.update({
    "flag": _ic('<path d="M5 21V4"/><path d="M5 4h11l-2 4 2 4H5"/>'),
    "drawing": _ic('<path d="M4 3h11l5 5v13H4z"/><path d="M15 3v5h5"/><path d="M8 17l3-6 3 4 2-2"/>'),
    "box": _ic('<path d="M3 7.5L12 3l9 4.5v9L12 21l-9-4.5z"/><path d="M3 7.5l9 4.5 9-4.5M12 12v9"/>'),
    "crane": _ic('<path d="M6 21V4"/><path d="M3 21h8"/><path d="M6 4l14 3H6"/><path d="M17 7v5"/><path d="M15.5 12h3v2.5h-3z"/><path d="M6 9l4-2M6 13l4-2" stroke-width="1.5"/>'),
    "bolt": _ic('<path d="M13 2L5 13h6l-1 9 8-11h-6z"/>'),
    "test": _ic('<path d="M9 3h6"/><path d="M10 3v6l-5 9a2 2 0 0 0 1.7 3h10.6a2 2 0 0 0 1.7-3l-5-9V3"/><path d="M7.5 15h9"/>'),
    "key": _ic('<circle cx="8" cy="15" r="4"/><path d="M11 12l9-9M17 6l3 3M14.5 8.5l2 2"/>'),
    "building": _ic('<path d="M4 21V5l8-3v19"/><path d="M12 9h8v12"/><path d="M2 21h20"/><path d="M7 8h2M7 12h2M7 16h2M15 13h2M15 17h2"/>'),
    "tag": _ic('<path d="M3 12V3h9l9 9-9 9z"/><circle cx="7.5" cy="7.5" r="1.5"/>'),
    "pin": _ic('<path d="M12 21s-7-6.2-7-12a7 7 0 0 1 14 0c0 5.8-7 12-7 12z"/><circle cx="12" cy="9" r="2.5"/>'),
    "shovel": _ic('<path d="M14 10L4 20"/><path d="M13 5l6 6-3 3a4 4 0 0 1-6-6z"/><path d="M3 19l2 2"/>'),
    "status": _ic('<circle cx="12" cy="12" r="9"/><path d="M8 12.5l2.5 2.5L16 9.5"/>'),
    "scope": _ic('<path d="M4 6h16M4 12h10M4 18h13"/><circle cx="19" cy="15" r="2"/>'),
})

# One icon style everywhere: round line ends and joins on every inline icon.
for _k, _v in list(ICONS.items()):
    if 'stroke-linecap' not in _v:
        ICONS[_k] = _v.replace('<svg ', '<svg stroke-linecap="round" stroke-linejoin="round" ', 1)


# Where the site lives on its web server. The 404 page is served for any missing address,
# so it links to the site from this fixed path. GitHub Pages project site:
# darkknight-38.github.io/procon.github.io/  ->  "/procon.github.io/".
# Change to "/" when the site moves to its own domain (for example www.proconwow.in).
BASE_PATH = "/procon.github.io/"


class Page:
    """Holds the output path of one page and builds relative links from it."""

    def __init__(self, key, title, description, current=None, absolute=False):
        self.key = key  # "" for home, "about", "capabilities/peb-structural-steel", "404"
        self.title = title
        self.description = description
        self.current = current
        self.absolute = absolute  # 404 page is served from any URL, so it uses root paths
        if key == "404":
            self.out = "404.html"
        else:
            self.out = posixpath.join(key, "index.html") if key else "index.html"
        self.dir = posixpath.dirname(self.out)

    def asset(self, path):
        if self.absolute:
            return BASE_PATH + "assets/" + path
        rel = posixpath.relpath("assets/" + path, self.dir or ".")
        return rel

    def url(self, key, anchor=""):
        if self.absolute:
            href = BASE_PATH + (key + "/" if key else "")
        else:
            target_dir = key or "."
            rel = posixpath.relpath(target_dir, self.dir or ".")
            if CLEAN_URLS:
                href = "./" if rel == "." else rel + "/"
            else:
                href = "index.html" if rel == "." else rel + "/index.html"
        return href + (("#" + anchor) if anchor else "")

    def photo(self, name):
        return self.asset("img/photos/" + name)


def img(p, name, alt, ratio="ratio-4x3", cls="", eager=False, placeholder=None):
    """A framed photo, or a branded placeholder when the photo is missing."""
    if not PHOTOS:
        return ""
    if not name:
        text = placeholder or "Photo to be provided"
        return f'<div class="media media--placeholder {ratio} {cls}"><span>{text}</span></div>'
    loading = 'fetchpriority="high"' if eager else 'loading="lazy" decoding="async"'
    return f'<div class="media {ratio} {cls}"><img src="{p.photo(name)}" alt="{alt}" {loading}></div>'


def logo(p, variant="full-colour", alt="Procon Infra LLP, Way of Working"):
    sizes = {"full-colour": 623, "white": 625, "reversed": 624}
    h = round(sizes[variant] * 150 / 600)
    return f'<img src="{p.asset("img/brand/procon-logo-" + variant + ".png")}" alt="{alt}" width="150" height="{h}">'


def dropdown(p):
    items = "".join(
        f'<a class="dropdown__item" href="{p.url("capabilities/" + c["slug"])}"{' aria-current="page"' if p.key == "capabilities/" + c["slug"] else ""}><span class="dropdown__icon">{ICONS["cap-" + c["slug"]]}</span>'
        f'<span><strong>{c["name"]}</strong><span class="d">{c["short"]}</span></span></a>'
        for c in CAPS
    )
    return (
        f'<div class="dropdown" id="dd-capabilities">{items}'
        f'<a class="link dropdown__all" href="{p.url("capabilities")}">All capabilities</a></div>'
    )


def nav_items(p, with_dropdown=True):
    out = []
    for key, label in NAV:
        is_cur = nav_is_current(p, key)
        if key == "capabilities" and with_dropdown:
            cls = ' class="has-dropdown is-current"' if is_cur else ' class="has-dropdown"'
            out.append(
                f'<li{cls}><button class="nav__toggle" type="button" aria-expanded="false" aria-controls="dd-capabilities">'
                f'Capabilities<span class="chev" aria-hidden="true">▾</span></button>{dropdown(p)}</li>'
            )
        else:
            cur = ' aria-current="page"' if is_cur else ""
            out.append(f'<li><a href="{nav_href(p, key)}"{cur}>{label}</a></li>')
    return "".join(out)


def header(p):
    s = SITE
    return f"""<a class="skip-link" href="#main">Skip to content</a>
<header class="site-header">
  <div class="container site-header__bar">
    <a class="brand" href="{p.url('')}">{logo(p)}</a>
    <nav class="nav" aria-label="Main" data-navpill><span class="nav__pill" aria-hidden="true"></span><ul>{nav_items(p)}</ul></nav>
    <a class="header-phone" href="tel:{s['phone_tel']}">{s['phone_display']}</a>
    <a class="btn btn--primary header-cta" href="{p.url('contact')}">Discuss Your Project</a>
    <div class="mobile-actions">
      <a class="call-btn" href="tel:{s['phone_tel']}" aria-label="Call Procon on {s['phone_display']}">{ICONS['phone']}</a>
      <button class="menu-btn" type="button" data-menu-open aria-expanded="false" aria-controls="mobile-menu" aria-label="Open menu">{ICONS['menu']}</button>
    </div>
  </div>
</header>
{mobile_menu(p)}"""


def mobile_menu(p):
    s = SITE
    caps = "".join(f'<a href="{p.url("capabilities/" + c["slug"])}">{c["name"]}</a>' for c in CAPS)
    items = []
    for key, label in NAV:
        if key == "capabilities":
            items.append(
                '<li><button type="button" data-accordion aria-expanded="false" aria-controls="mm-caps">Capabilities<span class="sign" aria-hidden="true">+</span></button>'
                f'<div class="sub" id="mm-caps"><a href="{p.url("capabilities")}">All capabilities</a>{caps}</div></li>'
            )
        else:
            cur = ' aria-current="page"' if nav_is_current(p, key) else ""
            items.append(f'<li><a href="{nav_href(p, key)}"{cur}>{label}</a></li>')
    return f"""<div class="mobile-menu" id="mobile-menu" role="dialog" aria-modal="true" aria-label="Menu">
  <div class="mobile-menu__top">
    <a href="{p.url('')}">{logo(p)}</a>
    <button class="menu-btn" type="button" data-menu-close aria-label="Close menu">{ICONS['close']}</button>
  </div>
  <nav aria-label="Mobile"><ul>{''.join(items)}</ul></nav>
  <div class="mobile-menu__foot">
    <a class="btn btn--primary btn--block" href="{p.url('contact')}">Discuss Your Project</a>
    <a class="btn btn--secondary btn--block" href="tel:{s['phone_tel']}">Call {s['phone_display']}</a>
    <p><a href="mailto:{s['email']}">{s['email']}</a></p>
  </div>
</div>"""


def footer(p):
    s = SITE
    caps = "".join(f'<li><a href="{p.url("capabilities/" + c["slug"])}">{c["name"]}</a></li>' for c in CAPS)
    return f"""<footer class="site-footer on-dark">
  {'' if p.key in ('', 'contact') else ''}<div class="container footer-cta"{' hidden' if p.key in ('', 'contact') else ''}>
    <p class="footer-cta__title">Planning an industrial or infrastructure project?</p>
    <div class="footer-cta__actions"><a class="btn btn--primary" href="{p.url('contact')}">Discuss Your Project <span class="arrow" aria-hidden="true">→</span></a><a class="footer-cta__phone" href="tel:{s['phone_tel']}">{ICONS['phone']}<span>{s['phone_display']}</span></a></div>
  </div>
  <div class="container footer-grid">
    <div class="footer-brand">
      {logo(p, 'white')}
      <p>{s['descriptor']}.</p>
      <p>Part of Royal Fab Group, a legacy since 1989.</p>
    </div>
    <div class="footer-col"><h2>Company</h2><ul>
      <li><a href="{p.url('about')}">About</a></li>
      <li><a href="{p.url('projects')}">Projects</a></li>
      <li><a href="{p.url('process')}">Our Process</a></li>
      <li><a href="{p.url('why-procon')}">Why Procon</a></li>
      <li><a href="{p.url('contact')}">Contact</a></li>
    </ul></div>
    <div class="footer-col"><h2>Capabilities</h2><ul>{caps}</ul></div>
    <div class="footer-col"><h2>Head office</h2><address>{'<br>'.join(s['head_office'])}</address></div>
    <div class="footer-col"><h2>Get in touch</h2><ul>
      <li><a href="tel:{s['phone_tel']}">{s['phone_display']}</a></li>
      <li><a href="mailto:{s['email']}">{s['email']}</a></li>
      <li><address>Registered office:<br>{'<br>'.join(s['reg_office'])}</address></li>
    </ul></div>
  </div>
  <div class="footer-bottom"><div class="container">
    <span>© <span data-year>2026</span> Procon Infra LLP. All rights reserved.</span>
    <span><a href="{p.url('privacy')}">Privacy</a> · Part of Royal Fab Group</span>
  </div></div>
</footer>
<button class="to-top" type="button" aria-label="Back to top">{ICONS['up']}</button>"""


def cta_band(p, title, text, primary=("Discuss Your Project", "contact"), secondary=("View Our Projects", "projects"), navy=False):
    sec = ""
    if secondary:
        cls = "btn--ghost" if navy else "btn--secondary"
        sec = f'<a class="btn {cls}" href="{p.url(secondary[1])}">{secondary[0]}</a>'
    prim_href = primary[1] if primary[1].startswith(("http", "mailto", "tel")) else p.url(primary[1].split("?")[0]) + (("?" + primary[1].split("?")[1]) if "?" in primary[1] else "")
    return f"""<section class="cta-band{' cta-band--navy on-dark' if navy else ''}">
  <div class="container cta-band__inner">
    <div><h2>{title}</h2><p class="lead">{text}</p></div>
    <div class="btn-row"><a class="btn btn--primary" href="{prim_href}">{primary[0]} <span class="arrow" aria-hidden="true">→</span></a>{sec}</div>
  </div>
</section>"""


def breadcrumb(p, trail):
    """trail: list of (label, key or None)."""
    lis = [f'<li><a href="{p.url("")}">Home</a></li>']
    for label, key in trail:
        if key is None:
            lis.append(f'<li><span aria-current="page">{label}</span></li>')
        else:
            lis.append(f'<li><a href="{p.url(key)}">{label}</a></li>')
    return f'<nav class="breadcrumb" aria-label="Breadcrumb"><ol>{"".join(lis)}</ol></nav>'


def page_hero(p, trail, label, title, lead, media="", compact=False, extra=""):
    right = f"<div>{media}</div>" if media else ""
    return f"""<section class="page-hero{' page-hero--compact' if compact or not media else ''}">
  <div class="corner-band" aria-hidden="true"></div>
  <div class="blueprint blueprint--light" aria-hidden="true"></div>
  <canvas class="hero__particles" data-particles="light" aria-hidden="true"></canvas>
  <img class="watermark" src="{p.asset('img/brand/tower-mark-navy-alpha.png')}" alt="" aria-hidden="true">
  <div class="container page-hero__grid">
    <div>{breadcrumb(p, trail)}<span class="label">{label}</span><h1>{title}</h1><p class="lead">{lead}</p>{extra}</div>
    {right}
  </div>
</section>"""


def enquiry_form(p, form_id="enquiry", heading_level="h3"):
    s = SITE
    opts = "".join(f'<option value="{c["slug"]}">{c["name"]}</option>' for c in CAPS)
    return f"""<div class="form-card">
  <form class="form" id="{form_id}" data-enquiry data-endpoint="" data-mailto="{s['email']}" method="post" action="mailto:{s['email']}">
    <div class="form-summary" role="alert" tabindex="-1" hidden><p><strong>Please check the highlighted fields:</strong></p><ul></ul></div>
    <div class="form-grid">
      <div class="field"><label for="{form_id}-name">Full name <span class="req" aria-hidden="true">*</span></label>
        <input id="{form_id}-name" name="name" autocomplete="name" required aria-describedby="{form_id}-name-err"><span class="error" id="{form_id}-name-err">Please enter your name.</span></div>
      <div class="field"><label for="{form_id}-company">Company</label>
        <input id="{form_id}-company" name="company" autocomplete="organization"></div>
      <div class="field"><label for="{form_id}-email">Email <span class="req" aria-hidden="true">*</span></label>
        <input id="{form_id}-email" name="email" type="email" autocomplete="email" required aria-describedby="{form_id}-email-err"><span class="error" id="{form_id}-email-err">Please enter a valid email address.</span></div>
      <div class="field"><label for="{form_id}-phone">Phone <span class="req" aria-hidden="true">*</span></label>
        <input id="{form_id}-phone" name="phone" type="tel" autocomplete="tel" required pattern="[0-9+()\\-\\s]{{8,}}" aria-describedby="{form_id}-phone-err"><span class="error" id="{form_id}-phone-err">Please enter a phone number we can call.</span></div>
      <div class="field"><label for="{form_id}-cap">Capability required</label>
        <select id="{form_id}-cap" name="capability"><option value="">Not sure, please advise</option>{opts}</select></div>
      <div class="field"><label for="{form_id}-loc">Project location</label>
        <input id="{form_id}-loc" name="location" placeholder="City, state"></div>
    </div>
    <div class="field"><label for="{form_id}-details">Project details <span class="req" aria-hidden="true">*</span></label>
      <textarea id="{form_id}-details" name="details" required aria-describedby="{form_id}-details-hint {form_id}-details-err"></textarea>
      <span class="hint" id="{form_id}-details-hint">Building type, approximate size, and when you plan to start.</span>
      <span class="error" id="{form_id}-details-err">Please tell us a little about the project.</span></div>
    <div class="field"><label class="check"><input type="checkbox" name="consent" value="yes" required> <span>I agree that Procon may use these details to respond to my enquiry, as set out in the <a href="{p.url('privacy')}">privacy notice</a>.</span></label>
      <span class="error">Please tick to let us reply to you.</span></div>
    <div class="hp" aria-hidden="true"><label>Leave this empty <input name="website" tabindex="-1" autocomplete="off"></label></div>
    <div class="form-error" role="alert" hidden><p><strong>Your enquiry was not sent.</strong> Please try again, or email <a href="mailto:{s['email']}">{s['email']}</a> or call {s['phone_display']}.</p></div>
    <div class="form-actions"><button class="btn btn--primary" type="submit" data-label="Send enquiry">Send enquiry <span class="arrow" aria-hidden="true">→</span></button>
      <p class="note form-actions__note" data-mode-note>Sending opens your email app with the enquiry filled in. Nothing is sent until you press send there.</p></div>
  </form>
  <div class="form-success" data-state="sent" role="status" tabindex="-1">
    <{heading_level} class="h3">Thank you. Your enquiry has been sent.</{heading_level}>
    <p style="margin-top:8px">Our team will reply from {s['email']}. You can also call {s['phone_display']}.</p>
  </div>
  <div class="form-success form-success--handoff" data-state="handoff" role="status" tabindex="-1">
    <{heading_level} class="h3">Your email app should now be open.</{heading_level}>
    <p style="margin-top:8px">The enquiry is <strong>not sent yet</strong>: please press send in your email app. If nothing opened, email <a href="mailto:{s['email']}">{s['email']}</a> or call <a href="tel:{s['phone_tel']}">{s['phone_display']}</a>.</p>
    <p style="margin-top:14px"><button class="link-btn" type="button" data-form-back>Back to the form</button></p>
  </div>
</div>"""


def asset_version(root, path):
    """Short hash of an asset so browsers never mix a new page with an old cached stylesheet."""
    import hashlib
    try:
        with open(os.path.join(root, "assets", path), "rb") as f:
            return hashlib.md5(f.read()).hexdigest()[:8]
    except OSError:
        return "1"


ROOT_FOR_VERSION = [None]


def document(p, body, extra_head=""):
    css_v = asset_version(ROOT_FOR_VERSION[0], "css/site.css") if ROOT_FOR_VERSION[0] else "1"
    js_v = asset_version(ROOT_FOR_VERSION[0], "js/site.js") if ROOT_FOR_VERSION[0] else "1"
    return f"""<!DOCTYPE html>
<html lang="en-IN"{' class="no-photos"' if not PHOTOS else ''}>
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{p.title}</title>
<meta name="description" content="{p.description}">
<meta name="theme-color" content="#13295C">
<meta property="og:title" content="{p.title}">
<meta property="og:description" content="{p.description}">
<meta property="og:type" content="website">
<link rel="icon" type="image/png" href="{p.asset('img/brand/favicon.png')}">
<link rel="preload" href="{p.asset('fonts/archivo-latin-var.woff2')}" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="{p.asset('css/site.css')}?v={css_v}">
{extra_head}</head>
<body>
{header(p)}
<main id="main" tabindex="-1">
{body}
</main>
{footer(p)}
<script src="{p.asset('js/site.js')}?v={js_v}" defer></script>
</body>
</html>
"""


def strip_empty_photo_blocks(html):
    """With PHOTOS off, drop captions and grids that only held photos."""
    import re
    html = re.sub(r'<figure>\s*<figcaption>.*?</figcaption></figure>', '', html)
    html = re.sub(r'<div class="grid-2"( style="[^"]*")?>\s*</div>', '', html)
    return html


def write(root, p, body, extra_head=""):
    ROOT_FOR_VERSION[0] = root
    if not PHOTOS:
        body = strip_empty_photo_blocks(body)
    path = os.path.join(root, p.out)
    os.makedirs(os.path.dirname(path) or root, exist_ok=True)
    with open(path, "w", encoding="utf-8") as f:
        f.write(document(p, body, extra_head))
