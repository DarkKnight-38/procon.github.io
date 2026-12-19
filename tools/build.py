"""Build the Procon Infra LLP static site.

Usage:  python build.py [output_folder]
Default output is the folder above this one (the site root).
Edit text in content.py and in the page functions below, then run again.
"""
import os
import sys

from layout import (asset_version, CAPS, ICONS, PHOTOS, SITE, Page, breadcrumb, cta_band, enquiry_form,
                    img, page_hero, write)
from content import PROCESS, PROJECTS, REASONS, STAGES

ROOT = sys.argv[1] if len(sys.argv) > 1 else os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
VERIFY_NOTE = '<p class="note">*Figures are subject to verification before publication.</p>'


def cap(slug):
    return next(c for c in CAPS if c["slug"] == slug)


def proj(slug):
    return next(x for x in PROJECTS if x["slug"] == slug)


def contact_list(p, heading="h3"):
    s = SITE
    return f"""<div class="contact-list">
  <div class="contact-item"><{heading}>Call</{heading}><p><a href="tel:{s['phone_tel']}">{s['phone_display']}</a></p><p class="note">{s['hours']}</p></div>
  <div class="contact-item"><{heading}>Email</{heading}><p><a href="mailto:{s['email']}">{s['email']}</a></p></div>
  <div class="contact-item"><{heading}>Head office</{heading}><address>{'<br>'.join(s['head_office'])}</address></div>
</div>"""


def project_card(p, x, big=False, heading="h3"):
    """Project showcase card. Image-led only when approved photos are switched on.
    Shows name, confirmed location (if any), scope, status and a case-study link.
    Unverified figures are kept off cards; they appear on the case study, labelled."""
    status_cls = "status status--progress" if x["status_key"] == "in-progress" else "status"
    media = img(p, x["img"], x["alt"], "ratio-16x10" if big else "ratio-3x2")
    loc = f'<dt>Location</dt><dd>{x["location"]}</dd>' if x.get("location") else ""
    return f"""<a class="proj-card" href="{p.url('projects/' + x['slug'])}">
  {media}
  <div class="proj-card__top"><span class="{status_cls}">{x['status']}</span><span class="tag">{x['sector']}</span></div>
  <{heading} class="proj-card__title">{x['client']}</{heading}>
  <p class="proj-card__type">{x['type']}</p>
  <dl class="facts">{loc}<dt>Scope</dt><dd>{x['scope']}</dd></dl>
  <span class="link proj-card__more">Read case study</span>
</a>"""


def project_carousel(p, items, label, heading="h3", attrs=None):
    """Depth carousel of project cards. Without JavaScript it is a plain card grid.
    Only used where there are two or more projects to browse."""
    if len(items) < 2:
        return f'<div class="grid-3">{"".join(project_card(p, x, heading=heading) for x in items)}</div>'
    slides = []
    for i, x in enumerate(items, 1):
        extra = attrs(x) if attrs else ""
        slides.append(f'<div class="carousel__slide" role="group" aria-roledescription="slide" aria-label="{i} of {len(items)}: {x["client"]}" data-name="{x["client"]}"{extra}>{project_card(p, x, heading=heading)}</div>')
    return (f'<div class="carousel" data-carousel aria-roledescription="carousel" aria-label="{label}">'
            f'<div class="carousel__track grid-3">{"".join(slides)}</div></div>')


def cap_cards(p, heading="h3"):
    cards = "".join(
        f"""<a class="cap-card" href="{p.url('capabilities/' + c['slug'])}">
  {img(p, c['img'], c['alt'], 'ratio-4x3')}
  <div class="cap-card__body">
    <div class="cap-card__head"><span class="cap-card__icon">{ICONS['cap-' + c['slug']]}</span><span class="cap-card__num">{c['num']}</span></div>
    <{heading}>{c['name']}</{heading}><p>{c['short']}</p><span class="link">Explore<span class="visually-hidden"> {c['name']}</span></span>
  </div>
</a>""" for c in CAPS)
    return f'<div class="cap-grid">{cards}</div>'


def reasons_grid(cards=False):
    out = []
    for i, (title, text, proof) in enumerate(REASONS, 1):
        if cards:
            out.append(f'<article class="reason-card reveal"><span class="reason-card__num">{i:02d}</span><h3>{title}</h3><p>{text}</p><p class="proof"><strong>In practice:</strong> {proof}</p></article>')
        else:
            out.append(f'<li class="reason-row reveal"><span class="reason-row__num">{i:02d}</span><div><h3>{title}</h3><p>{text}</p></div></li>')
    if cards:
        return f'<div class="grid-3">{"".join(out)}</div>'
    return f'<ol class="reason-list">{"".join(out)}</ol>'


def epc_graphic(p, heading="h3", show_details=True):
    """Engineer -> Procure -> Construct as a connected three-stage sequence."""
    steps_html = []
    for st in STAGES:
        details = ""
        if show_details:
            details = f'<ul class="epc__list">{"".join(f"<li>{c}</li>" for c in st["chips"])}</ul>'
        steps_html.append(f"""<li class="epc__step reveal">
  <div class="epc__node" aria-hidden="true"><span>{st['num']}</span></div>
  <div class="epc__body">
    <span class="epc__stage">{st['name']}</span>
    <{heading} class="epc__title">{st['verb']}</{heading}>
    <p>{st['short']}</p>
    {details}
  </div>
</li>""")
    return f'<ol class="epc" aria-label="Way of Working: three stages">{"".join(steps_html)}</ol>'


def odometer(value):
    """Count-up number. The real value is in the HTML, so it shows without JavaScript and
    screen readers read it; the script only animates a decorative copy."""
    return f'<span class="odo" data-odometer="{value}">{value}</span>'


def proof_strip():
    """Company facts from Procon's own material only. No project metrics here."""
    # (value, label, animate). 1989 is a date and is never animated.
    items = [
        ("1989", "Royal Fab Group legacy", True),
        ("In-group", "PEB manufacturing through Metalscope India", False),
        ("4", "Integrated disciplines under one EPC contract", True),
        ("9", "Stage delivery methodology, kick-off to handover", True),
    ]
    lis = "".join(f'<li><strong>{odometer(v) if anim else v}</strong><span>{l}</span></li>' for v, l, anim in items)
    return f'<ul class="proof-strip" aria-label="Company facts">{lis}</ul>'


HERO_FRAME_SVG = """<svg class="hero__frame" viewBox="0 0 640 420" fill="none" aria-hidden="true" focusable="false">
  <g stroke="currentColor" stroke-width="1.5">
    <path d="M80 360V170M560 360V170"/>
    <path d="M80 170L320 70L560 170"/>
    <path d="M80 190L320 92L560 190" opacity=".55"/>
    <path d="M200 120v240M440 120v240" stroke-dasharray="4 6" opacity=".45"/>
    <path d="M40 360h560"/>
    <path d="M60 380h40M540 380h40" opacity=".5"/>
  </g>
  <g stroke="currentColor" stroke-width="1" opacity=".55">
    <path d="M80 400h480M80 394v12M560 394v12M320 394v12"/>
    <path d="M610 170v190M604 170h12M604 360h12"/>
    <path d="M140 145l4 10M200 120l4 10M260 95l4 10M380 95l-4 10M440 120l-4 10M500 145l-4 10"/>
  </g>
  <g font-family="Archivo, Arial, sans-serif" font-size="12" font-weight="700" fill="currentColor" opacity=".7">
    <circle cx="80" cy="30" r="14" stroke="currentColor" fill="none"/><text x="80" y="34" text-anchor="middle">A</text>
    <circle cx="320" cy="30" r="14" stroke="currentColor" fill="none"/><text x="320" y="34" text-anchor="middle">B</text>
    <circle cx="560" cy="30" r="14" stroke="currentColor" fill="none"/><text x="560" y="34" text-anchor="middle">C</text>
    <path d="M80 44v40M320 44v14M560 44v40" stroke="currentColor" stroke-dasharray="3 5"/>
    <text x="200" y="418" text-anchor="middle">SPAN</text>
    <text x="628" y="268" text-anchor="middle" transform="rotate(90 628 268)">EAVE HT</text>
  </g>
  <path d="M320 70l-14 6M320 70l14 6" stroke="#F37021" stroke-width="3"/>
  <circle cx="320" cy="70" r="5" fill="#F37021"/>
</svg>"""


# ---------------------------------------------------------------- Home
BUILD_STAGES = [
    ("Civil works", "Setting out, isolated footings, plinth beams and a level industrial floor slab."),
    ("Steel erection", "Columns and portal frames are erected bay by bay, with crane girders and bracing for stability."),
    ("Envelope and floors", "Purlins, roof sheeting and wall cladding close the building, and deck slabs form the annex floors."),
    ("MEP and utilities", "Representative services: HVAC ducting, cable trays, fire protection mains and a utility yard."),
    ("Commissioning", "The completed facility, with an overhead crane, external paving and landscaping in place."),
]


def build3d_section(p):
    """Scroll-built concept building. Works as a plain stage list and picture without JS."""
    n = len(BUILD_STAGES)
    stages = "".join(
        f'<li class="build3d__step" id="build-stage-{i}" data-stage><span class="build3d__step-num">Stage {i:02d} of {n:02d}</span>'
        f'<h3>{t}</h3><p>{d}</p></li>'
        for i, (t, d) in enumerate(BUILD_STAGES, 1))
    bar = "".join(
        f'<li><a href="#build-stage-{i}"><span class="build3d__track"><span class="build3d__fill"></span></span>'
        f'<span class="build3d__n">{i:02d}</span><span class="build3d__t">{t}</span></a></li>'
        for i, (t, _) in enumerate(BUILD_STAGES, 1))
    return f"""<section class="section build3d" data-build3d aria-labelledby="build3d-title">
  <div class="container">
    <div class="section-head">
      <span class="label">How a facility comes together</span>
      <h2 id="build3d-title">Scroll to build an industrial facility, stage by stage.</h2>
      <p class="lead">An illustrative concept model of a steel-framed industrial building with a G+2 office annex. It shows the typical order of EPC work. It is not a depiction of a specific Procon project.</p>
    </div>
    <div class="build3d__layout">
      <div class="build3d__sticky">
        <div class="build3d__view">
          <img class="build3d__fallback" src="{p.asset('img/build3d/complete.png')}" width="1198" height="758" loading="lazy"
               alt="Illustration of the completed concept building: a steel portal-frame shed with roof sheeting, wall cladding, an overhead crane, a three-storey office annex and a utility yard.">
          <canvas class="build3d__canvas" role="img" aria-label="Illustrative concept model of an industrial building"></canvas>
          <div class="build3d__tools" role="group" aria-label="Model view">
            <button type="button" class="build3d__btn" data-rotate aria-describedby="build3d-rot-hint"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M20 12a8 8 0 1 1-2.3-5.7"/><path d="M20 4v5h-5"/></svg>Rotate</button>
            <button type="button" class="build3d__btn" data-blueprint aria-pressed="false"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><rect x="3" y="3" width="18" height="18" rx="2"/><path d="M3 9h18M9 21V9"/></svg>Blueprint</button>
            <span class="visually-hidden" id="build3d-rot-hint">Each press turns the model by 45 degrees. Left and right arrow keys turn it either way. You can also drag the model sideways.</span>
          </div>
          <div class="build3d__card" aria-hidden="true"><span class="build3d__card-num">Stage 01 of {n:02d}</span><strong class="build3d__card-title">{BUILD_STAGES[0][0]}</strong><span class="build3d__card-text">{BUILD_STAGES[0][1]}</span></div>
        </div>
        <nav class="build3d__progress" aria-label="Construction stages"><ol class="build3d__bar">{bar}</ol></nav>
      </div>
      <ol class="build3d__steps">{stages}</ol>
    </div>
  </div>
</section>
<script src="{p.asset('js/build3d.js')}?v={asset_version(ROOT, 'js/build3d.js')}" defer></script>
"""


def home():
    p = Page("", "Procon Infra LLP | Engineering, Procurement & Construction",
             "Procon Infra LLP is an integrated EPC company delivering industrial and infrastructure projects across civil, PEB and structural steel, composite construction and MEP. Part of Royal Fab Group.")
    photo_hero = PHOTOS
    hero_bg = (f'<div class="hero__media"><img src="{p.photo("hero-construction-sunset.jpg")}" alt="" fetchpriority="high"></div>'
               if photo_hero else f'<div class="blueprint" aria-hidden="true"></div>{HERO_FRAME_SVG}<canvas class="hero__particles" data-particles aria-hidden="true"></canvas>')
    clients = ", ".join(x["client"] for x in PROJECTS[:-1]) + " and " + PROJECTS[-1]["client"]

    body = f"""
<section class="hero{' hero--photo' if photo_hero else ' hero--blueprint'} on-dark">
  {hero_bg}
  <div class="container hero__inner">
    <div class="hero__text">
      <span class="label">Engineering · Procurement · Construction</span>
      <h1 class="display">Engineering Excellence Through <em>Turnkey Execution</em></h1>
      <p class="lead">Industrial and infrastructure projects delivered by one accountable team, from first drawing to handover: civil works, PEB and structural steel, composite construction and MEP.</p>
      <div class="btn-row">
        <a class="btn btn--primary btn--lg" href="{p.url('contact')}">Discuss Your Project <span class="arrow" aria-hidden="true">→</span></a>
        <a class="btn btn--ghost btn--lg" href="{p.url('projects')}">View Projects</a>
      </div>
    </div>
  </div>
</section>

<div class="proof-wrap"><div class="container">{proof_strip()}</div></div>

<section class="section">
  <div class="container split split--57 split--top">
    <div class="reveal">
      <span class="label">Who we are</span>
      <h2>Engineering and execution, built around one accountable team.</h2>
    </div>
    <div class="stack reveal">
      <p class="lead">Procon Infra LLP is an integrated Engineering, Procurement and Construction company. We combine engineering-led planning with procurement, construction and project controls, giving clients a coordinated delivery model from project definition through commissioning and handover.</p>
      <div class="fact-cards">
        <div class="fact-card"><h3 class="h4">Part of Royal Fab Group</h3><p>An established industrial group with a legacy dating back to 1989.</p></div>
        <div class="fact-card"><h3 class="h4">Metalscope India Pvt Ltd</h3><p>The group's PEB division: a high-capacity manufacturing facility for steel structures.</p></div>
      </div>
      <p><a class="link" href="{p.url('about')}">About Procon</a></p>
    </div>
  </div>
</section>

<section class="section section--mist section--grid" aria-labelledby="epc-title">
  <div class="container">
    <div class="section-head section-head--row">
      <div><span class="label">Way of Working</span><h2 id="epc-title">One team from first drawing to final handover.</h2>
      <p class="lead">Engineering, procurement and construction run as connected workstreams, not separate contracts.</p></div>
      <a class="link" href="{p.url('process')}">See the nine-stage process</a>
    </div>
    {epc_graphic(p)}
  </div>
</section>

{build3d_section(p)}

<section class="section">
  <div class="container">
    <div class="section-head section-head--row">
      <div><span class="label">Core capabilities</span><h2>Every discipline, one accountable team.</h2></div>
      <a class="link" href="{p.url('capabilities')}">All capabilities</a>
    </div>
    {cap_cards(p)}
  </div>
</section>

<section class="section section--navy on-dark section--lines">
  <div class="container split split--top">
    <div class="reveal">
      <span class="label">Our industrial ecosystem</span>
      <h2>Backed by the manufacturing strength of Royal Fab Group.</h2>
      <p class="lead" style="margin-top:18px">Where the project scope calls for it, Procon draws on the group's structural steel and PEB manufacturing, for closer coordination between design, fabrication and construction.</p>
      <p style="margin-top:26px"><a class="link" href="{p.url('capabilities/peb-structural-steel', 'metalscope')}">About Metalscope India</a></p>
    </div>
    <ol class="flowline reveal" aria-label="How the group supports a project">
      <li><span class="flowline__n">Design</span><span>Coordinated GA and shop drawings</span></li>
      <li><span class="flowline__n">Fabricate</span><span>CNC cutting, drilling, welding and assembly</span></li>
      <li><span class="flowline__n">Protect</span><span>Shot blasting and protective coatings</span></li>
      <li><span class="flowline__n">Dispatch</span><span>Quality packing and timely delivery to site</span></li>
      <li><span class="flowline__n">Erect</span><span>Safe erection, alignment and bolting by Procon</span></li>
    </ol>
  </div>
</section>

<section class="section section--mist">
  <div class="container">
    <div class="section-head section-head--row">
      <div><span class="label">Projects</span><h2>Work that shows how we deliver.</h2>
      <p class="lead">Industrial projects for {clients}.</p></div>
      <a class="link" href="{p.url('projects')}">All projects</a>
    </div>
    {project_carousel(p, PROJECTS, "Featured projects")}
  </div>
</section>

<section class="section">
  <div class="container">
    <div class="section-head section-head--row">
      <div><span class="label">Why Procon</span><h2>Six reasons clients choose one EPC partner.</h2></div>
      <a class="link" href="{p.url('why-procon')}">Why Procon</a>
    </div>
    {reasons_grid()}
  </div>
</section>

<section class="section section--mist section--grid" id="enquire">
  <div class="container split split--57 split--top">
    <div>
      <span class="label">Discuss your project</span>
      <h2>Planning an industrial or infrastructure project?</h2>
      <p class="lead" style="margin-top:16px">Whether you are at concept stage, evaluating an EPC partner or preparing for execution, share your requirements and our team will help define the right delivery approach.</p>
      <div style="margin-top:28px">{contact_list(p)}</div>
    </div>
    {enquiry_form(p, 'home-enquiry')}
  </div>
</section>
"""
    write(ROOT, p, body)


# ---------------------------------------------------------------- About
def about():
    p = Page("about", "About Procon Infra LLP | Part of Royal Fab Group",
             "Procon Infra LLP is an integrated EPC company and part of Royal Fab Group, an industrial group with a legacy dating back to 1989.", current="about")
    s = SITE
    approach = [
        ("Engineering First", "We focus on design coordination, constructability and execution planning before work reaches site.", "ruler"),
        ("Integrated Execution", "Engineering, procurement and construction are managed as connected workstreams.", "layers"),
        ("Controlled Delivery", "Planning, quality, safety, cost and progress monitoring remain embedded throughout execution.", "target"),
        ("Accountability", "One delivery partner coordinates the project from design development through handover.", "handshake"),
    ]
    values = [
        ("Safety", "Protecting people, assets and operations.", "shield"),
        ("Engineering Excellence", "Designing for constructability, reliability and performance.", "ruler"),
        ("Accountability", "Taking ownership of coordination and delivery.", "handshake"),
        ("Integrity", "Communicating clearly and doing business responsibly.", "check"),
    ]
    appr = "".join(f'<div class="card reveal"><span class="num num--sm">{i:02d}</span><h3>{t}</h3><p>{d}</p></div>' for i, (t, d, _) in enumerate(approach, 1))
    vals = "".join(f'<li>{ICONS[ic]}<h3>{t}</h3><p>{d}</p></li>' for t, d, ic in values)
    people = [
        # Title conflict: the old site says "Managing Partner"; the visiting card says "Director". Confirm.
        ("A. Ragunath", "[Managing Partner / Director: to be confirmed]"),
        ("S. Monishaa", "Director"),
    ]
    ppl = "".join(f'<div class="person">{img(p, None, "", "ratio-4x5", placeholder="Portrait to be provided")}<h3>{n}</h3><span class="role">{r}</span><p class="note">[Short bio to be provided]</p></div>' for n, r in people)
    body = f"""
{page_hero(p, [('About', None)], 'About Procon', 'Engineering and execution, built around one accountable team.',
    'Procon Infra LLP is an integrated Engineering, Procurement and Construction company delivering industrial and infrastructure projects across civil infrastructure, PEB and structural steel, composite construction and MEP services.',
    img(p, 'peb-erection.jpg', 'Steel portal frames being erected on an industrial site', 'ratio-4x3', eager=True))}

<section class="section">
  <div class="container split split--75 split--top">
    <div class="stack reveal">
      <span class="label">Who we are</span>
      <h2>A coordinated delivery model, from project definition to handover.</h2>
      <p class="lead">We combine engineering-led planning with procurement, construction and project controls to give clients a coordinated delivery model from project definition through commissioning and handover.</p>
      <p>Our tagline, <strong>Way of Working</strong>, describes how we deliver: engineering, procurement and construction managed by one team, with the planning, quality, safety and cost controls that industrial projects demand.</p>
    </div>
    <aside class="glance">
      <h3>At a glance</h3>
      <dl>
        <dt>Company</dt><dd>Procon Infra LLP</dd>
        <dt>Delivery model</dt><dd>Turnkey EPC</dd>
        <dt>Group</dt><dd>Royal Fab Group, legacy since 1989</dd>
        <dt>PEB division</dt><dd>Metalscope India Pvt Ltd</dd>
        <dt>Head office</dt><dd>Mylapore, Chennai</dd>
        <dt>Registered office</dt><dd>Puducherry</dd>
      </dl>
    </aside>
  </div>
</section>

<section class="section section--mist" id="group">
  <div class="container">
    <div class="section-head">
      <span class="label">Our industrial ecosystem</span>
      <h2>Built on an established industrial ecosystem.</h2>
      <p class="lead">Procon is part of the Royal Fab Group, an established industrial group with a legacy dating back to 1989. The wider group brings together engineering, manufacturing and execution capabilities, strengthening Procon's ability to coordinate complex industrial projects from engineering and procurement through fabrication and site execution.</p>
    </div>
    <div class="org" role="img" aria-label="Royal Fab Group, with Procon Infra LLP and Metalscope India Pvt Ltd beneath it">
      <div class="org__top">Royal Fab Group <span style="font-weight:400">· since 1989</span></div>
      <div class="org__line"></div>
      <div class="org__kids">
        <div class="org__kid org__kid--us"><h3 class="h4">Procon Infra LLP</h3><p>Integrated EPC: civil, PEB and structural steel, composite construction and MEP.</p></div>
        <div class="org__kid"><h3 class="h4">Metalscope India Pvt Ltd</h3><p>PEB division: high-capacity manufacturing of steel structures.</p></div>
      </div>
    </div>
    <p class="note" style="margin-top:16px">Where appropriate to project scope, Procon can leverage the group's structural steel and PEB manufacturing capabilities.</p>
  </div>
</section>

<section class="section">
  <div class="container">
    <div class="section-head"><span class="label">How we work</span><h2>Our approach.</h2></div>
    <div class="grid-4">{appr}</div>
  </div>
</section>

<section class="section section--mist">
  <div class="container">
    <div class="section-head"><span class="label">What drives us</span><h2>What we stand for.</h2></div>
    <ul class="icon-row icon-row--4">{vals}</ul>
  </div>
</section>

<section class="section" id="leadership">
  <div class="container">
    <div class="section-head"><span class="label">Leadership</span><h2>Led by experienced professionals.</h2>
      <p class="lead">Procon is led by an experienced leadership team supported by multidisciplinary professionals across engineering, procurement, project management, commercial, quality, safety and construction.</p></div>
    <div class="grid-4">{ppl}</div>
  </div>
</section>

<section class="section section--mist section--tight">
  <div class="container grid-2">
    <div class="office"><span class="label" style="margin:0">Head office</span><address>{'<br>'.join(s['head_office'])}</address></div>
    <div class="office"><span class="label" style="margin:0">Registered office</span><address>{'<br>'.join(s['reg_office'])}</address></div>
  </div>
</section>

{cta_band(p, 'Planning an industrial or infrastructure project?', 'Speak with our engineering team about your project requirements.', navy=True)}
"""
    write(ROOT, p, body)


# ---------------------------------------------------------------- Capabilities overview
def capabilities():
    p = Page("capabilities", "Capabilities | Procon Infra LLP",
             "Civil and infrastructure, PEB and structural steel, composite construction and MEP: complementary disciplines under one EPC delivery framework.", current="capabilities")
    rows = []
    for i, c in enumerate(CAPS):
        rev = " split--rev" if i % 2 else ""
        rows.append(f"""<div class="split{rev}" style="padding:24px 0">
  {img(p, c['img'], c['alt'], 'ratio-16x10', placeholder='MEP photo to be provided')}
  <div><div class="cap-card__head" style="justify-content:flex-start;gap:16px;align-items:center"><span class="cap-card__icon">{ICONS['cap-' + c['slug']]}</span><span class="cap-card__num">{c["num"]}</span></div><h2 class="h2" style="margin-top:8px">{c['name']}</h2><p class="lead" style="margin-top:14px">{CAP_INTRO[c['slug']]}</p>
  <ul class="chips">{''.join(f'<li>{x}</li>' for x in CAP_SCOPE[c['slug']][:5])}</ul>
  <a class="link" href="{p.url('capabilities/' + c['slug'])}">Explore {c['name']}</a></div>
</div>""")
    scope_cols = "".join(
        f'<div class="card"><h3>{t}</h3><ul class="bullets">{"".join(f"<li>{b}</li>" for b in items)}</ul></div>'
        for t, items in TURNKEY_SCOPE)
    body = f"""
{page_hero(p, [('Capabilities', None)], 'Capabilities', 'Integrated capabilities for industrial project delivery.',
    'From foundations and structural systems to MEP, utilities and project coordination, Procon brings complementary disciplines together under a single EPC delivery framework.')}

<section class="section">
  <div class="container">{''.join(rows)}</div>
</section>

<section class="section section--mist">
  <div class="container">
    <div class="section-head"><span class="label">Turnkey scope</span><h2>Civil, structural and MEP: complete turnkey solutions.</h2></div>
    <div class="grid-3">{scope_cols}</div>
  </div>
</section>

{cta_band(p, 'Not sure which capability you need?', 'Tell us about your project and our engineering team will scope the right mix of disciplines.', primary=('Talk to Our Team', 'contact'), secondary=('Our Process', 'process'))}
"""
    write(ROOT, p, body)


CAP_INTRO = {
    "civil-infrastructure": "Procon delivers industrial civil works with a focus on constructability, durability and coordination with the overall project programme.",
    "peb-structural-steel": "PEB and structural steel solutions for industrial facilities, supported by the manufacturing capabilities of the group's Metalscope India division.",
    "composite-construction": "Steel and concrete systems combined to optimise structural performance, construction speed and coordination across the project.",
    "mep-utilities": "Building services and utilities coordinated with the architectural, structural and industrial requirements of the project, for efficient installation and reliable operation.",
}
CAP_SCOPE = {
    "civil-infrastructure": ["Foundations & RCC structures", "Industrial flooring", "Roads & external works", "Drainage & site infrastructure", "Associated civil works"],
    "peb-structural-steel": ["PEB buildings", "Structural steel", "Roofing & cladding", "Crane-support structures", "Steel erection", "Fabrication coordination"],
    "composite-construction": ["Composite beams", "Composite columns", "Composite slabs", "Metal deck flooring", "Shear stud systems", "Long-span floors", "Multi-storey buildings", "Design optimisation"],
    "mep-utilities": ["Electrical", "HVAC", "Fire protection", "Plumbing", "Utilities & integration", "Testing & commissioning"],
}
TURNKEY_SCOPE = [
    ("Civil works", ["Site preparation and earthworks", "Foundations, raft, pile and pedestals", "RCC structures and retaining walls", "Industrial flooring and hardstands", "Internal roads, drains and paving"]),
    ("Structural works (PEB & steel)", ["PEB design, supply and erection", "Structural steel fabrication and erection", "Crane-support structures and platforms", "Bolting, welding and grouting", "Protective coatings and NDT inspection"]),
    ("MEP works", ["Electrical: HT/LT power, lighting, earthing", "HVAC: ventilation, VRF/VRV, AHUs, ducting", "Plumbing and sanitation, drainage, rainwater", "Fire protection: hydrant, sprinkler, detection", "BMS, ELV and other utilities"]),
]


# ---------------------------------------------------------------- Capability detail pages
def cap_page(slug, title, lead, hero_img, sections, cta, pills=None):
    c = cap(slug)
    p = Page("capabilities/" + slug, f"{c['name']} | Procon Infra LLP", lead, current="capabilities")
    sub = "".join(f'<li><a href="#{sid}"{" class=\"is-active\"" if i == 0 else ""}>{label}</a></li>' for i, (sid, label, _) in enumerate(sections))
    hero_media = img(p, hero_img[0], hero_img[1], 'ratio-4x3', eager=True, placeholder='MEP photo to be provided') if hero_img else img(p, None, "", "ratio-4x3", placeholder="MEP photo to be provided")
    extra = ""
    if pills:
        extra = f'<ul class="chips">{"".join(f"<li>{x}</li>" for x in pills)}</ul>'
    related = [x for x in PROJECTS if slug in x["caps"]]
    rel_html = ""
    if related:
        rel_html = f"""<section class="section section--mist" id="projects">
  <div class="container">
    <div class="section-head section-head--row"><div><span class="label">Related projects</span><h2>{c['name']} in practice.</h2></div><a class="link" href="{p.url('projects')}">All projects</a></div>
    {project_carousel(p, related, c['name'] + " projects")}
  </div>
</section>"""
    else:
        rel_html = f"""<section class="section section--mist" id="projects">
  <div class="container"><div class="section-head"><span class="label">Related projects</span><h2>{c['name']} in practice.</h2>
  <p class="lead">[Project examples for this capability to be provided by Procon.]</p></div>
  <a class="link" href="{p.url('projects')}">See all projects</a></div>
</section>"""
    blocks = "".join(html_fn(p) for _, _, html_fn in sections if html_fn)
    others = "".join(f'<li><a class="link" href="{p.url("capabilities/" + o["slug"])}">{o["name"]}</a></li>' for o in CAPS if o["slug"] != slug)
    body = f"""
{page_hero(p, [('Capabilities', 'capabilities'), (c['name'], None)], f"{c['num']} · {c['name']}", title, lead, hero_media, extra=extra)}
<nav class="pillnav" data-pills aria-label="On this page"><div class="container"><div class="pills"><span class="pills__glider" aria-hidden="true"></span><ul>{sub}</ul></div></div></nav>
{blocks}
{rel_html}
<section class="section section--tight">
  <div class="container"><span class="label">Other capabilities</span><ul class="chips" style="gap:12px 28px;list-style:none">{others}</ul></div>
</section>
{cta_band(p, cta[0], cta[1], primary=('Discuss Your Project', 'contact?capability=' + slug), secondary=('Our Process', 'process'), navy=True)}
"""
    write(ROOT, p, body)


def numbered_cards(items, cols="grid-4"):
    out = []
    for i, (t, bullets) in enumerate(items, 1):
        out.append(f'<div class="card reveal"><span class="num num--sm">{i:02d}</span><h3>{t}</h3><ul class="bullets">{"".join(f"<li>{b}</li>" for b in bullets)}</ul></div>')
    return f'<div class="{cols}">{"".join(out)}</div>'


STEP_ICONS = {
    "Planning": "drawing", "Earthwork": "shovel", "Foundations": "layers", "Structural works": "building",
    "Finishing & externals": "tool", "Quality & handover": "shield",
    "Plate cutting": "tool", "Fit-up & tack welding": "ruler", "Diaphragms & stiffeners": "layers",
    "Submerged arc welding": "bolt", "Shear stud welding": "gear", "Inspection & camber check": "test",
    "Coordinate": "people", "Design": "drawing", "Optimise": "target", "Execute": "tool", "Deliver": "status",
}


def step_icon(name):
    ic = STEP_ICONS.get(name)
    return f'<span class="step-icon">{ICONS[ic]}</span>' if ic else ""


def steps(items, mod=""):
    lis = "".join(f'<li><div class="step-top"><span class="num num--sm">{i:02d}</span>{step_icon(t)}</div><h3>{t}</h3><p>{d}</p></li>' for i, (t, d) in enumerate(items, 1))
    return f'<ol class="steps {mod}">{lis}</ol>'


def icon_list(items, mod=""):
    return f'<ul class="icon-row {mod}">{"".join(f"<li>{ICONS[ic]}<h3>{t}</h3></li>" for t, ic in items)}</ul>'


def civil():
    def overview(p):
        return f"""<section class="section" id="overview"><div class="container split split--top">
  <div class="stack reveal"><span class="label">Overview</span><h2>Infrastructure built to last, from earthwork to external works.</h2>
  <p class="lead">We build infrastructure that supports operations, enhances productivity and creates long-term value. Civil works are planned with the steel, MEP and equipment that follow, so foundations, levels and services are right first time.</p></div>
  <div>{icon_list([('Quality assured', 'check'), ('Safe execution', 'shield'), ('On-time delivery', 'clock'), ('Cost effective', 'target'), ('Experienced team', 'people'), ('Enduring quality', 'layers')], 'icon-row--3')}</div>
</div></section>"""

    def scope(p):
        return f"""<section class="section section--mist" id="scope"><div class="container">
  <div class="section-head"><span class="label">Scope of work</span><h2>Civil works, engineered end to end.</h2></div>
  {numbered_cards([
      ('Foundations', ['PEB, equipment and machine foundations', 'Strip, isolated, raft and pile foundations', 'Precision layout and quality concrete works']),
      ('RCC works', ['Structural and architectural concrete', 'Columns, beams, slabs, walls and staircases', 'High-grade concrete with stringent quality control']),
      ('Flooring', ['Industrial floors for heavy loads and machinery', 'Power floated and hard trowel finish', 'Epoxy and PU flooring, as per requirement']),
      ('External works', ['Roads, drainage and site development', 'Compound walls, gates and security rooms', 'Paving, curbs, landscaping and utility connections']),
  ])}
  <div class="grid-2" style="margin-top:32px">
    <figure>{img(p, 'civil-flooring.jpg', 'Industrial shed with power-floated concrete floor', 'ratio-16x10')}<figcaption>Industrial flooring</figcaption></figure>
    <figure>{img(p, 'civil-external.jpg', 'Internal road and entrance gate on an industrial site', 'ratio-16x10')}<figcaption>Roads and external works</figcaption></figure>
  </div>
</div></section>"""

    def process(p):
        return f"""<section class="section" id="process"><div class="container">
  <div class="section-head"><span class="label">Our civil execution process</span><h2>Six stages, one continuous build sequence.</h2></div>
  {steps([('Planning', 'Site study, survey and planning'), ('Earthwork', 'Excavation and backfilling'), ('Foundations', 'Formwork, reinforcement, concrete'), ('Structural works', 'RCC structures, formwork, concrete'), ('Finishing & externals', 'Flooring, roads, drains, walls'), ('Quality & handover', 'Inspection, testing, documentation')], 'steps--6')}
</div></section>"""

    cap_page("civil-infrastructure", "Civil infrastructure engineered for industrial performance.", CAP_INTRO["civil-infrastructure"],
             ("civil-foundations.jpg", "Foundation pedestals with reinforcement bars on an industrial site"),
             [("overview", "Overview", overview), ("scope", "Scope", scope), ("process", "Process", process), ("projects", "Projects", None)],
             ("Planning an industrial project?", "Talk to our team about your civil and infrastructure requirements."))


def peb():
    def overview(p):
        return f"""<section class="section" id="overview"><div class="container split split--top">
  <div class="stack reveal"><span class="label">Overview</span><h2>Engineered for strength, built for performance.</h2>
  <p class="lead">From design to handover, we deliver customised PEB and structural steel solutions built for quality, safety and performance.</p></div>
  <div><ul class="chips">{''.join(f'<li>{x}</li>' for x in CAP_SCOPE['peb-structural-steel'])}</ul></div>
</div></section>"""

    def process(p):
        return f"""<section class="section section--mist" id="process"><div class="container">
  <div class="section-head"><span class="label">Our end-to-end process</span><h2>From design to handover.</h2></div>
  <ol class="timeline">
    <li><span class="num">01</span><div class="t-main"><span class="t-icon">{ICONS['drawing']}</span><div><h3>Design → Detailing</h3></div></div><div><ul class="bullets"><li>Design inputs converted into coordinated GA and shop drawings</li><li>Advanced 3D modelling and connection detailing for accuracy</li></ul></div><span class="stage-tag">Engineering</span></li>
    <li><span class="num">02</span><div class="t-main"><span class="t-icon">{ICONS['gear']}</span><div><h3>Fabrication → Dispatch</h3></div></div><div><ul class="bullets"><li>Controlled production in a high-capacity manufacturing facility</li><li>Cutting, drilling, welding, assembly, inspection and logistics</li></ul></div><span class="stage-tag">Procurement</span></li>
    <li><span class="num">03</span><div class="t-main"><span class="t-icon">{ICONS['crane']}</span><div><h3>Erection → Handover</h3></div></div><div><ul class="bullets"><li>Safe erection with precision alignment and bolting</li><li>Envelope closure, inspections and snag-free handover</li></ul></div><span class="stage-tag">Construction</span></li>
  </ol>
</div></section>"""

    def metalscope(p):
        return f"""<section class="section section--navy on-dark" id="metalscope"><div class="container">
  <div class="split split--top">
    <div class="stack reveal"><span class="label">Our PEB division</span><h2>Metalscope India Pvt Ltd</h2>
    <p class="lead">A manufacturing facility delivering precision manufacturing and reliable delivery for industrial and commercial steel structures.</p>
    <div class="group-points">
      <div><h3>Advanced manufacturing</h3><p>CNC cutting, drilling, welding and assembly.</p></div>
      <div><h3>Surface treatment</h3><p>Shot blasting and protective coatings.</p></div>
      <div><h3>Safe packing and dispatch</h3><p>Quality packing and timely delivery to site.</p></div>
    </div>
    <p class="note">[Facility capacity, area and certifications to be provided by Procon.]</p></div>
    <div class="grid-2" style="gap:14px">
      {img(p, 'peb-manufacturing.jpg', 'Fabrication bay with overhead cranes', 'ratio-4x3')}
      {img(p, 'peb-cnc.jpg', 'Fabricated steel sections in the factory', 'ratio-4x3')}
      {img(p, 'project-welding-gantry.jpg', 'Gantry welding machine', 'ratio-4x3')}
      {img(p, 'composite-gallery.jpg', 'Fabricated steel members ready for dispatch', 'ratio-4x3')}
    </div>
  </div>
</div></section>"""

    def why(p):
        return f"""<section class="section" id="why"><div class="container">
  <div class="section-head"><span class="label">Built on strength, delivered with trust</span><h2>What sets our PEB delivery apart.</h2></div>
  {icon_list([('Engineered excellence', 'ruler'), ('Precision fabrication', 'tool'), ('High-capacity facility', 'gear'), ('Timely delivery', 'clock'), ('Quality assured', 'check'), ('Trusted partnership', 'handshake')])}
</div></section>"""

    cap_page("peb-structural-steel", "Structural steel engineered for speed, strength and precision.",
             "Procon delivers PEB and structural steel solutions for industrial facilities, supported by the manufacturing capabilities of the wider group ecosystem.",
             ("peb-erection.jpg", "Steel portal frames being erected with cranes"),
             [("overview", "Overview", overview), ("process", "Process", process), ("metalscope", "Metalscope India", metalscope), ("why", "Why us", why), ("projects", "Projects", None)],
             ("Need a pre-engineered steel building?", "Share your span, height and load requirements and our team will size the right structural solution."))


def composite():
    def overview(p):
        return f"""<section class="section" id="overview"><div class="container">
  <div class="split split--top">
    <div class="stack reveal"><span class="label">How composite action works</span><h2>Two materials, one stronger section.</h2>
    <p class="lead">Shear studs welded to the top flange lock the concrete slab and steel beam into one composite section, so the two materials share load as a single stronger unit rather than acting independently.</p></div>
    <figure>{img(p, 'composite-beam-diagram.jpg', 'Diagram of a composite floor: concrete slab, shear studs, metal deck and steel beam', 'ratio-3x1')}<figcaption>Concrete slab, shear studs, metal deck and steel beam.</figcaption></figure>
  </div>
  <div class="grid-4" style="margin-top:40px">
    <div class="reason"><div class="reason__head"><span class="num num--sm">01</span><h3>Stronger</h3></div><p>Higher load capacity and longer spans.</p></div>
    <div class="reason"><div class="reason__head"><span class="num num--sm">02</span><h3>Faster</h3></div><p>Faster floor cycles, less site time.</p></div>
    <div class="reason"><div class="reason__head"><span class="num num--sm">03</span><h3>Smarter</h3></div><p>Smaller columns, reduced foundation loads.</p></div>
    <div class="reason"><div class="reason__head"><span class="num num--sm">04</span><h3>Sustainable</h3></div><p>Reduced steel tonnage, efficient material use.</p></div>
  </div>
</div></section>"""

    def systems(p):
        return f"""<section class="section section--mist" id="systems"><div class="container">
  <div class="split split--top">
    <div><span class="label">Our capabilities</span><h2>Composite systems we design and build.</h2>
      <ul class="chips">{''.join(f'<li>{x}</li>' for x in CAP_SCOPE['composite-construction'])}</ul></div>
    <div><span class="label">Key advantages</span><ul class="bullets">
      <li>Higher load capacity</li><li>Longer spans</li><li>Smaller column sizes</li><li>Reduced steel tonnage</li>
      <li>Reduced foundation loads</li><li>Faster floor cycles</li><li>Improved seismic performance</li><li>Better cost and space efficiency</li></ul></div>
  </div>
</div></section>"""

    def practice(p):
        return f"""<section class="section" id="practice"><div class="container">
  <div class="section-head"><span class="label">Composite construction in practice</span><h2>Box girder fabrication with shear studs.</h2>
  <p class="lead">Headed shear studs, 20 mm diameter and 100 mm high, in IS 2062 / ASTM A108 material, welded using capacitor discharge stud welding.</p></div>
  {img(p, 'composite-box-girder.jpg', 'Box girder in fabrication, showing top flange shear studs, web, internal diaphragm and bottom flange', 'ratio-21x9')}
  <h3 style="margin:40px 0 20px">Fabrication process flow</h3>
  {steps([('Plate cutting', 'Plates cut to the detailed dimensions.'), ('Fit-up & tack welding', 'Components aligned and tacked.'), ('Diaphragms & stiffeners', 'Internal diaphragm and stiffener welding.'), ('Submerged arc welding', 'Main seams welded by SAW.'), ('Shear stud welding', 'Studs welded to the top flange.'), ('Inspection & camber check', 'Final inspection and camber check.')], 'steps--6')}
</div></section>"""

    cap_page("composite-construction", "Composite construction designed for efficient industrial delivery.", CAP_INTRO["composite-construction"],
             ("composite-gallery.jpg", "Fabricated steel members in the yard"),
             [("overview", "How it works", overview), ("systems", "Systems", systems), ("practice", "In practice", practice), ("projects", "Projects", None)],
             ("Considering composite construction?", "Our engineering team can assess the span, schedule and cost benefits for your building."))


def mep():
    disciplines = [
        ("Electrical", "Power distribution, lighting, earthing and associated coordination.", ["Power distribution and load management", "Lighting design and controls", "Earthing and lightning protection", "Cable routing, trays and conduits"]),
        ("HVAC", "VRF, ventilation and fresh-air systems and equipment coordination.", ["HVAC load calculations", "Ducting and equipment layout", "Ventilation and IAQ systems", "VRF / VRV system coordination"]),
        ("Fire protection", "Hydrant, sprinkler and fire-safety system coordination.", ["Sprinkler system layout", "Hydrant and hose reel systems", "Fire alarm and detection", "Smoke management systems"]),
        ("Plumbing", "Water supply, drainage, sanitary and rainwater systems.", ["Water supply and distribution", "Sanitary drainage and vent systems", "Rainwater harvesting and drainage", "STP / ETP and pumping systems"]),
        ("Utilities & integration", "Process and service routing coordinated with structural and civil works.", ["Process piping and utilities", "Compressed air, gas and steam", "Cable management systems", "Interdisciplinary integration"]),
        ("Testing & commissioning", "Functional testing, quality checks and system commissioning before handover.", ["Functional testing", "Quality checks", "System commissioning", "Handover documentation"]),
    ]

    def approach(p):
        return f"""<section class="section" id="approach"><div class="container">
  <div class="section-head"><span class="label">Our approach</span><h2>Coordinate, design, optimise, execute, deliver.</h2></div>
  {steps([('Coordinate', 'Collaborative planning with all disciplines.'), ('Design', 'Integrated 3D modelling and clash-free design.'), ('Optimise', 'Efficient routing, space and cost optimisation.'), ('Execute', 'Timely execution with quality assurance.'), ('Deliver', 'Reliable systems for long-term performance.')], 'steps--5')}
</div></section>"""

    def systems(p):
        cards = "".join(f'<div class="card reveal"><h3>{t}</h3><p>{d}</p><ul class="bullets">{"".join(f"<li>{b}</li>" for b in bl)}</ul></div>' for t, d, bl in disciplines)
        return f"""<section class="section section--mist" id="systems"><div class="container">
  <div class="section-head"><span class="label">Systems</span><h2>Integrated MEP systems, coordinated from design through commissioning.</h2></div>
  <div class="grid-3">{cards}</div>
</div></section>"""

    def enablers(p):
        return f"""<section class="section" id="enablers"><div class="container">
  <div class="section-head"><span class="label">What enables our success</span><h2>Built on code compliance and lifecycle support.</h2></div>
  {icon_list([('Code compliant', 'check'), ('Expert team', 'people'), ('Advanced tools', 'tool'), ('Quality assurance', 'shield'), ('Lifecycle support', 'gear'), ('Sustainable solutions', 'leaf')])}
</div></section>"""

    cap_page("mep-utilities", "Integrated MEP systems, coordinated from design through commissioning.", CAP_INTRO["mep-utilities"],
             None,
             [("approach", "Approach", approach), ("systems", "Systems", systems), ("enablers", "Why us", enablers), ("projects", "Projects", None)],
             ("Need clash-free MEP coordination?", "Share your architectural and structural models with our team."))


# ---------------------------------------------------------------- Projects
def projects():
    p = Page("projects", "Projects | Procon Infra LLP",
             "Industrial projects delivered by Procon Infra LLP across life sciences, manufacturing and heavy industry.", current="projects")
    cards = project_carousel(p, PROJECTS, "Project list", heading="h2",
        attrs=lambda x: f' data-project data-sector="{x["sector_key"]}" data-status="{x["status_key"]}" data-capability="{" ".join(x["caps"])}"')
    groups = []

    def group(key, legend, opts):
        btns = "".join(f'<button class="chip-btn" type="button" data-value="{v}" aria-pressed="{"true" if v == "all" else "false"}">{l}</button>' for v, l in opts)
        return f'<fieldset class="filter-group" data-key="{key}"><legend>{legend}</legend><div class="filter-group__opts">{btns}</div></fieldset>'

    # Capability filter offers every capability, so a visitor can see where examples are still to come.
    groups.append(group("capability", "Capability", [("all", "All")] + [(c["slug"], c["name"]) for c in CAPS]))
    seen = []
    for x in PROJECTS:
        if (x["sector_key"], x["sector"]) not in seen:
            seen.append((x["sector_key"], x["sector"]))
    groups.append(group("sector", "Sector", [("all", "All")] + seen))
    groups.append(group("status", "Status", [("all", "All"), ("completed", "Completed"), ("in-progress", "Under progress")]))

    body = f"""
{page_hero(p, [('Projects', None)], 'Projects', 'Work that demonstrates our engineering and execution capability.',
    'Our project portfolio spans industrial manufacturing, life sciences and other specialised industrial environments.')}
<section class="section">
  <div class="container">
    <div class="filters" data-filters role="group" aria-label="Filter projects">
      {''.join(groups)}
    </div>
    <div class="result-bar"><p class="result-count" aria-live="polite">Showing {len(PROJECTS)} of {len(PROJECTS)} projects</p>
      <button class="link-btn" type="button" data-filters-reset>Clear filters</button></div>
    {cards}
    <div class="empty-state" role="status"><h2 class="h3">No projects match these filters yet.</h2><p style="margin:10px 0 18px">Project examples for this selection are still to be added. Try another capability, sector or status.</p><button class="btn btn--secondary" type="button" data-filters-reset>Clear filters</button></div>
  </div>
</section>
{cta_band(p, 'Have a project in mind?', 'Share your requirements and we will put together a credential deck tailored to your sector.', secondary=('Our Process', 'process'), navy=True)}
"""
    write(ROOT, p, body)


def pending(text):
    return f'<div class="pending"><span class="pending__tag">To be provided</span><p>{text}</p></div>'


def project_detail(i):
    x = PROJECTS[i]
    p = Page("projects/" + x["slug"], f"{x['client']} | Projects | Procon Infra LLP",
             f"{x['client']}: {x['type']}. Scope: {x['scope']}.", current="projects")
    prev_x = PROJECTS[(i - 1) % len(PROJECTS)]
    next_x = PROJECTS[(i + 1) % len(PROJECTS)]
    status_cls = "status status--progress" if x["status_key"] == "in-progress" else "status"
    caps = "".join(f'<li><a href="{p.url("capabilities/" + c)}">{ICONS["cap-" + c]}<span>{cap(c)["name"]}</span></a></li>' for c in x["caps"])
    def fact(icon, label, value):
        return f'<div><span class="fact-icon">{ICONS[icon]}</span><dt>{label}</dt><dd>{value}</dd></div>'
    loc = fact("pin", "Location", x["location"]) if x.get("location") else ""
    lead_visual = (f'<figure class="cs-hero__media media-std">{img(p, x["img"], x["alt"], "ratio-4x3", eager=True)}</figure>'
                   if PHOTOS else f'<div class="cs-hero__art" aria-hidden="true">{ICONS["cap-" + x["caps"][0]]}</div>')
    gallery_html = ""
    if PHOTOS:
        gallery_html = f"""<section class="cs-section" aria-labelledby="gallery-h"><h2 id="gallery-h" class="cs-section__title">Gallery</h2>
      <div class="gallery" data-gallery>
        <button type="button" data-full="{p.photo(x['img'])}" data-caption="{x['alt']}" aria-label="Enlarge photo: {x['alt']}">
          <img src="{p.photo(x['img'])}" alt="{x['alt']}" loading="lazy">
        </button>
      </div></section>"""
    body = f"""
<section class="cs-hero on-dark">
  <div class="blueprint" aria-hidden="true"></div>
  <div class="container" style="position:relative;z-index:1">
    <div class="cs-hero__grid">
      <div>
        {breadcrumb(p, [('Projects', 'projects'), (x['client'], None)])}
        <div class="proj-card__top"><span class="{status_cls}">{x['status']}</span><span class="tag tag--dark">{x['sector']}</span></div>
        <h1>{x['client']}</h1>
        <p class="lead">{x['type']}</p>
      </div>
      {lead_visual}
    </div>
    <h2 class="visually-hidden">Key project facts</h2>
    <dl class="facts-bar">
      {fact("building", "Client", x['client'])}
      {fact("tag", "Sector", x['sector'])}
      {fact("drawing", "Project type", x['type'])}
      {fact("scope", "Scope", x['scope'])}
      {fact("status", "Status", x['status'])}
      {loc}
    </dl>
  </div>
</section>
<section class="section">
  <div class="container split split--84">
    <div class="cs-body">
      <section class="cs-section" aria-labelledby="challenge-h"><span class="cs-section__num">01</span><h2 id="challenge-h" class="cs-section__title">Challenge</h2>
        {pending("The client's brief and the main constraints of the project, such as programme, site or loads.")}</section>
      <section class="cs-section" aria-labelledby="scope-h"><span class="cs-section__num">02</span><h2 id="scope-h" class="cs-section__title">Scope</h2>
        <p class="lead">{x['scope']}.</p>
        <h3 class="cs-sub">How it was delivered</h3>
        {pending("How Procon engineered, procured and built the project, and how the stages were coordinated.")}</section>
      <section class="cs-section" aria-labelledby="outcome-h"><span class="cs-section__num">03</span><h2 id="outcome-h" class="cs-section__title">Outcome</h2>
        <p class="lead">Status: {x['status'].lower()}.</p>
        <div class="unverified"><span class="unverified__tag">Pending verification</span><p>{x['credential_label']}: {x['credential'].rstrip('*')}. This figure is shown on the old website and will be confirmed before it is published as a result.</p></div></section>
      {gallery_html}
    </div>
    <aside class="side-panel">
      <h2 class="h4">Capabilities used</h2>
      <ul class="cap-links">{caps}</ul>
      <hr class="side-panel__rule">
      <h2 class="h4">Planning something similar?</h2>
      <p class="small">Share your requirements with our engineering team.</p>
      <a class="btn btn--primary btn--block" href="{p.url('contact')}">Discuss Your Project</a>
    </aside>
  </div>
</section>
<section class="section section--mist section--tight">
  <div class="container prev-next">
    <a href="{p.url('projects/' + prev_x['slug'])}"><small>← Previous project</small><strong>{prev_x['client']}</strong></a>
    <a href="{p.url('projects')}" class="link prev-next__all">All projects</a>
    <a href="{p.url('projects/' + next_x['slug'])}" class="prev-next__next"><small>Next project →</small><strong>{next_x['client']}</strong></a>
  </div>
</section>
{lightbox_html if PHOTOS else ''}
"""
    write(ROOT, p, body)


lightbox_html = '''<div class="lightbox" role="dialog" aria-modal="true" aria-label="Photo viewer">
  <button class="lightbox__btn lightbox__close" type="button" aria-label="Close photo viewer">✕</button>
  <button class="lightbox__btn lightbox__prev" type="button" aria-label="Previous photo">←</button>
  <figure><img src="" alt=""><figcaption></figcaption></figure>
  <button class="lightbox__btn lightbox__next" type="button" aria-label="Next photo">→</button>
</div>'''


# ---------------------------------------------------------------- Process
def process():
    p = Page("process", "Our Process | Procon Infra LLP",
             "A structured nine-stage delivery framework from project kick-off to handover, aligning engineering, procurement, construction, quality and safety.", current="process")
    lis = []
    stage_icons = ["flag", "drawing", "box", "tool", "crane", "bolt", "test", "gear", "key"]
    for i, (t, tag, d, bl) in enumerate(PROCESS, 1):
        bullets = f'<ul class="bullets">{"".join(f"<li>{b}</li>" for b in bl)}</ul>' if bl else "<div></div>"
        lis.append(f'<li class="reveal"><span class="num">{i:02d}</span><div class="t-main"><span class="t-icon">{ICONS[stage_icons[i - 1]]}</span><div><h3>{t}</h3><p>{d}</p></div></div>{bullets}<span class="stage-tag">{tag}</span></li>')
    pillars = [("Integrated approach", "Civil, structural, MEP. One team, one goal.", "layers"), ("Planned execution", "Right plan, right resources.", "target"),
               ("Quality & safety focused", "Zero compromise, every step.", "shield"), ("On-time delivery", "Commitment delivered, every time.", "clock")]
    pil = "".join(f'<li>{ICONS[ic]}<h3>{t}</h3><p>{d}</p></li>' for t, d, ic in pillars)
    scope_cols = "".join(
        f'<div class="card"><h3>{t}</h3><ul class="bullets">{"".join(f"<li>{b}</li>" for b in items)}</ul></div>'
        for t, items in TURNKEY_SCOPE)
    legend = "".join(f'<li><span class="num num--sm">{s["letter"]}</span> {s["name"]}</li>' for s in STAGES)
    body = f"""
{page_hero(p, [('Our Process', None)], 'How we deliver', 'A structured approach from project award to handover.',
    'Every project follows a defined delivery framework that aligns engineering, procurement, construction, quality, safety and commercial controls throughout execution.',
    img(p, 'peb-erection.jpg', 'Steel frames being erected on site', 'ratio-4x3', eager=True))}
<section class="section section--tight">
  <div class="container"><ul class="icon-row icon-row--4">{pil}</ul></div>
</section>
<section class="section section--mist section--grid">
  <div class="container">
    <div class="section-head section-head--row">
      <div><span class="label">The nine-stage methodology</span><h2>From kick-off to handover.</h2></div>
      <ul class="chips" aria-label="Stage key" style="margin:0;gap:16px">{legend.replace('<li>', '<li style="display:flex;gap:8px;align-items:center;border:0;background:none;padding:0">')}</ul>
    </div>
    <ol class="timeline">{''.join(lis)}</ol>
    <p class="lead" style="margin-top:32px;font-weight:700;color:var(--navy)">One process. One team. One commitment.</p>
  </div>
</section>
<section class="section">
  <div class="container">
    <div class="section-head"><span class="label">Our scope</span><h2>Civil, structural and MEP: complete turnkey solutions.</h2></div>
    <div class="grid-3">{scope_cols}</div>
  </div>
</section>
{cta_band(p, 'Ready to start with a clear plan?', 'We will walk you through our methodology and how it applies to your project timeline.', secondary=('Why Procon', 'why-procon'), navy=True)}
"""
    write(ROOT, p, body)


# ---------------------------------------------------------------- Why Procon
def why():
    p = Page("why-procon", "Why Procon | Procon Infra LLP",
             "Integrated capability, engineering-led execution and one accountable team: why clients choose Procon Infra LLP as their EPC partner.", current="why-procon")
    body = f"""
{page_hero(p, [('Why Procon', None)], 'Why Procon', 'Integrated capability. Engineering-led execution. One accountable team.',
    'Procon combines engineering, procurement, manufacturing interfaces and construction under a single delivery framework, giving clients one coordinated team throughout the project lifecycle.')}
<section class="section">
  <div class="container">{reasons_grid(cards=True)}</div>
</section>
<section class="section section--mist">
  <div class="container">
    <div class="section-head"><span class="label">One partner, fewer interfaces</span><h2>Separate packages or one EPC partner.</h2>
    <p class="lead">With separate packages the client manages every interface between designer, supplier and contractors. With Procon, those interfaces sit inside one team.</p></div>
    <div class="compare">
      <div class="compare__box"><h3>Separate packages</h3>
        <div class="flow"><span class="n">Client</span><span class="a" aria-hidden="true">→</span><span class="n">Designer</span><span class="n">Steel supplier</span><span class="n">Civil contractor</span><span class="n">MEP contractor</span></div>
        <ul class="bullets"><li>Multiple contracts and points of contact</li><li>Client coordinates the interfaces</li><li>Design issues often found on site</li></ul></div>
      <div class="compare__box compare__box--us"><h3>Procon EPC</h3>
        <div class="flow"><span class="n">Client</span><span class="a" aria-hidden="true">→</span><span class="n n--us">Procon</span><span class="a" aria-hidden="true">→</span><span class="n">Engineering</span><span class="n">Procurement</span><span class="n">Construction</span></div>
        <ul class="bullets"><li>One contract and one point of contact</li><li>Interfaces coordinated by Procon</li><li>Constructability reviewed at design stage</li></ul></div>
    </div>
  </div>
</section>
<section class="section section--tight">
  <div class="container">
    <div class="section-head section-head--row"><div><span class="label">Proof</span><h2>See it in our projects.</h2></div><a class="link" href="{p.url('projects')}">All projects</a></div>
    {project_carousel(p, PROJECTS, "Projects")}
  </div>
</section>
{cta_band(p, 'Planning an industrial or infrastructure project?', 'See how our engineering-led approach applies to your next project.', navy=True)}
"""
    write(ROOT, p, body)


# ---------------------------------------------------------------- Contact
def contact():
    p = Page("contact", "Contact | Discuss Your Project | Procon Infra LLP",
             "Contact Procon Infra LLP to discuss your industrial or infrastructure project. Head office in Chennai, registered office in Puducherry.", current="contact")
    s = SITE
    q = "Procon Infra LLP, Ozone Premia, Dr. Radhakrishnan Salai, Mylapore, Chennai 600004"
    from urllib.parse import quote
    body = f"""
{page_hero(p, [('Contact', None)], 'Discuss your project', 'Planning an industrial or infrastructure project?',
    'Share your project requirements with our team. Whether you are at concept stage, evaluating an EPC partner or preparing for execution, we can help define the right delivery approach.')}
<section class="section">
  <div class="container split split--75 split--top">
    <div><h2 class="h3" style="margin-bottom:20px">Tell us about your project</h2>{enquiry_form(p, 'contact-enquiry')}</div>
    <div class="contact-list">
      <div class="contact-item"><h2 class="h4">Call</h2><p><a href="tel:{s['phone_tel']}">{s['phone_display']}</a></p><p class="note">{s['hours']}</p></div>
      <div class="contact-item"><h2 class="h4">Email</h2><p><a href="mailto:{s['email']}">{s['email']}</a></p></div>
      <div class="contact-item"><h2 class="h4">Head office</h2><address>{'<br>'.join(s['head_office'])}</address></div>
      <div class="contact-item"><h2 class="h4">Registered office</h2><address>{'<br>'.join(s['reg_office'])}</address></div>
    </div>
  </div>
</section>
<section aria-label="Map of the head office">
  <iframe class="map" title="Map showing the Procon head office in Mylapore, Chennai" loading="lazy" referrerpolicy="no-referrer-when-downgrade"
    src="https://www.google.com/maps?q={quote(q)}&amp;output=embed"></iframe>
</section>
"""
    write(ROOT, p, body)


# ---------------------------------------------------------------- Privacy, 404
def privacy():
    p = Page("privacy", "Privacy notice | Procon Infra LLP", "How Procon Infra LLP handles the details you share through this website.")
    s = SITE
    body = f"""
{page_hero(p, [('Privacy', None)], 'Privacy', 'Privacy notice', 'How we handle the details you share with us through this website.')}
<section class="section">
  <div class="container prose">
    <p class="note" style="border-left:4px solid var(--orange);padding:12px 16px;background:var(--mist)"><strong>Draft for review.</strong> This text is a starting point only and must be reviewed by Procon, and by a legal adviser if needed, before the site goes live.</p>
    <h2>What we collect</h2>
    <p>When you send an enquiry we receive the details you enter: your name, company, email address, phone number, project location and project details.</p>
    <h2>How we use it</h2>
    <p>We use these details only to respond to your enquiry and to discuss your project with you. We do not sell your details.</p>
    <h2>How long we keep it</h2>
    <p>[Retention period to be confirmed by Procon.]</p>
    <h2>Cookies and analytics</h2>
    <p>This website does not set cookies of its own. The map on the contact page is provided by Google Maps, which may set its own cookies. [Update this section if analytics are added.]</p>
    <h2>Contact</h2>
    <p>For any question about your data, email <a href="mailto:{s['email']}">{s['email']}</a> or write to Procon Infra LLP, {', '.join(s['reg_office'])}.</p>
  </div>
</section>
"""
    write(ROOT, p, body)


def notfound():
    p = Page("404", "Page not found | Procon Infra LLP", "The page you were looking for could not be found.", absolute=True)
    links = "".join(f'<li><a class="link" href="{p.url(k)}">{l}</a></li>' for k, l in
                    [("capabilities", "Capabilities"), ("projects", "Projects"), ("process", "Our Process"), ("contact", "Contact")])
    body = f"""
<section class="notfound">
  <div class="corner-band" aria-hidden="true"></div>
  <img class="watermark" src="{p.asset('img/brand/tower-mark-navy-alpha.png')}" alt="" aria-hidden="true">
  <div class="container" style="position:relative;z-index:1">
    <p class="notfound__code" aria-hidden="true">404</p>
    <h1>This page could not be found.</h1>
    <p class="lead" style="margin-top:16px">The page may have moved when our website was rebuilt. These links should help.</p>
    <div class="btn-row"><a class="btn btn--primary" href="{p.url('')}">Back to home</a><a class="btn btn--secondary" href="{p.url('contact')}">Contact us</a></div>
    <ul class="chips" style="list-style:none;gap:12px 28px;margin-top:32px">{links}</ul>
  </div>
</section>
"""
    write(ROOT, p, body)


def main():
    home(); about(); capabilities()
    civil(); peb(); composite(); mep()
    projects()
    for i in range(len(PROJECTS)):
        project_detail(i)
    process(); why(); contact(); privacy(); notfound()
    print("Built site in", ROOT)


if __name__ == "__main__":
    main()
