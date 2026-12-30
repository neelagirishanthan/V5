"""Builds the Packages pages: site/packages/{decor,food,venue}/index.html.

Run from the repo root:  python3 tools/make_package_pages.py
Photo sizes are read from site/images/decor/*-sm.jpg, so add a photo there (plus the
1600px version without -sm) and a line in PHOTOS below, then re-run.
"""
from pathlib import Path
from PIL import Image

ROOT = Path(__file__).resolve().parent.parent
SITE = ROOT / "site"

TIERS = [
    {
        "key": "simple", "n": "Level 1", "name": "Simple", "color": "#e3a514", "soft": "#fdf3d6", "ink": "#2a1418",
        "tag": "Three ceremonies, each with one beautiful focal point",
        "lede": "Clean, traditional décor: garland strands on a plain or round backdrop. Beautiful at home or in a small hall.",
        "cer": [("Bride &amp; Groom", "Round panel or hanging backdrop, a decorated seat and brass lamps"),
                ("Mehendi &amp; Sangeet", None),
                ("Haldi", "Marigold garland frame with a haldi tub and brass bowls"),
                ("Marriage", "The mandap design you choose, a decorated doorway and a welcome sign")],
        "booth": "Add-on", "flowers": "Artificial flowers", "team": "Setup and teardown",
        "incl": [("Backdrop", "White or peach drape, or a round panel"),
                 ("Flowers", "Marigold and jasmine strands, flower bowls"),
                 ("Seating", "Gold urli or a simple chair"),
                 ("Props", "Brass lamps, marigold bowls, banana plants")],
        "best": "Home ceremonies and small halls",
    },
    {
        "key": "medium", "n": "Level 2", "name": "Medium", "color": "#d0662a", "soft": "#fbe7da", "ink": "#fff",
        "tag": "Adds Mehendi &amp; Sangeet, and fuller setups at every ceremony",
        "lede": "A styled stage: a printed or painted backdrop or a fuller garland wall, big flower arrangements and a statement seat.",
        "cer": [("Bride &amp; Groom", "+ Fuller garland backdrop, a kolam floor mat and brass urlis"),
                ("Mehendi &amp; Sangeet", "A draped canopy, photo frame, floor seating and a garlanded dance area with uplights"),
                ("Haldi", "+ Hanging marigolds and a second haldi tub"),
                ("Marriage", "+ Fuller garlands on the mandap, a floral aisle, a welcome table and a photo booth")],
        "booth": "Included", "flowers": "Artificial flowers", "team": "Setup and teardown",
        "incl": [("Backdrop", "Printed, painted or full garland wall"),
                 ("Flowers", "Strands plus large flower arrangements"),
                 ("Seating", "Carved chair, sofa or twin seats"),
                 ("Props", "Canopies, screens, hanging bowls, lanterns")],
        "best": "Banquet halls and bigger family gatherings",
    },
    {
        "key": "heavy", "n": "Level 3", "name": "Heavy", "color": "#9b1c2c", "soft": "#f6e4e4", "ink": "#fff",
        "tag": "Everything in Medium, with our richest flowers and details",
        "lede": "The full stage: a custom backdrop from edge to edge, flowers everywhere and a layered setting that fills every photo.",
        "cer": [("Bride &amp; Groom", "+ Backdrop side panels and a decorated entrance"),
                ("Mehendi &amp; Sangeet", "+ A decorated entrance, a second photo spot and garlands around the dance area"),
                ("Haldi", "+ Arch panels with flower clusters and flower stands"),
                ("Marriage", "+ Our richest flowers on the mandap, a draped walkway, floral elephants and a larger photo booth")],
        "booth": "Larger photo booth included", "flowers": "A mix of fresh and silk flowers", "team": "Setup and teardown, plus a day-of coordinator",
        "incl": [("Backdrop", "Solid flower wall, painted art or silk fabric"),
                 ("Flowers", "Dense walls, banks of arrangements, petal rangoli"),
                 ("Seating", "Carved seats or urli on a flower carpet"),
                 ("Props", "Brass spires and lamps, carved furniture, real plants")],
        "best": "Large venues and a stage that's the centre of every photo",
    },
]

CEREMONIES = [
    ("ceremony-bride-groom", "Bride &amp; Groom", "Pelli Koduku and Pelli Kuthuru, with a decorated seat for each blessing.", "All levels"),
    ("ceremony-mehendi-sangeet", "Mehendi &amp; Sangeet", "Bright drapes, a photo frame and a dance area with uplights.", "Medium and Heavy"),
    ("simple-02", "Haldi", "Marigold yellow, with haldi tubs and brass bowls.", "All levels"),
    ("mandap-medium", "Marriage", "The mandap, and the walk that leads to it.", "All levels"),
]

MANDAPS = [
    ("mandap-design-1", "Square frame with hanging garlands"),
    ("mandap-design-2", "Square frame with coloured drapes"),
    ("mandap-design-3", "Carved four-pillar with garland swags"),
    ("mandap-design-4", "Carved four-pillar with a full flower top"),
]

ADDONS = [
    ("Engagement décor", "A stage for the engagement, styled to match your level."),
    ("Reception décor", "Stage and entrance for the reception, at any level."),
    ("Photo booth", "An add-on with Simple. Included with Medium, and larger with Heavy."),
    ("Table décor", "Centrepieces and styling for guest tables."),
    ("Food area décor", "Décor around the buffet and live counters."),
    ("Grazing table styling", "A styled sweets and snacks table."),
    ("Full-room draping", "Drapes around the whole hall for a complete look."),
]

# (file stem, caption, evening setup?, optional photo credit)
PHOTOS = {
    "simple": [
        ("mandap-simple", "Marriage mandap at the Simple level: garland swags and hanging strands", False),
        ("simple-01", "White drapes with jasmine and marigold strands, gold urli", False),
        ("simple-02", "Garden marigold frame with twin gold urlis", False),
        ("simple-03", "Round panel with garland strands and flower discs", False),
        ("simple-04a", "Orange and yellow marigold panels with a wooden bench", False, "decorbykrishna.com"),
        ("simple-04b", "Green leaf wall with marigold swags and a floral sofa", False, "decorbykrishna.com"),
        ("simple-05", "Gold marigold arches, rangoli circle and a low peeta", False, "decorbykrishna.com"),
        ("simple-06", "Round panel in pink and green with banana plants", False),
        ("simple-07", "Red and white strands, petal chair and coconuts", False),
        ("simple-08", "Yellow and navy drapes, white strands, gold lanterns", False),
        ("simple-09", "Peach backdrop with strands and a kolam rug", False),
        ("simple-10", "Gold arches with flowers and fairy lights", True),
        ("simple-11", "Purple drapes with mirror balls", True),
    ],
    "medium": [
        ("mandap-medium", "Marriage mandap at the Medium level: fuller garlands and floral elephants", False),
        ("ceremony-bride-groom", "Bride &amp; Groom: garland pillars, hanging bowls and a decorated seat", False),
        ("ceremony-mehendi-sangeet", "Mehendi &amp; Sangeet: draped frame with flowers and lanterns", False),
        ("medium-01", "Tile-print and navy arches with a flower frame", False),
        ("medium-02", "Yellow arches, printed centre panel and gold urli", False),
        ("medium-03", "Bird-and-flower wall with a carved wooden screen", False),
        ("medium-04", "Lotus wall under a canopy of strands", False),
        ("medium-05", "Wooden frame with marigold swags and banana plants", False),
        ("medium-06", "Garland swags, lotus buds and a velvet sofa", False),
        ("medium-07", "Red flower top, green swags and parrot strands", False),
        ("medium-08", "Straw fringe, swags and hanging flower bowls", False),
        ("medium-09", "Peach backdrop, hanging bowls and kolam rug", False),
        ("medium-10", "Dense strands with a Saraswati painting and cane sofa", False),
        ("medium-11", "Strand wall with a pink garland curtain", False),
        ("medium-12", "Pale strand wall with a green velvet curtain", False),
        ("medium-13", "Bird-print wall, mango-leaf canopy and twin seats", False),
        ("medium-14", "Printed backdrop with maroon and orange swags", False),
        ("medium-15", "Ganesha line art, flower top and silver chair", False),
        ("medium-16", "Painted couple art, strand canopy and silver chairs", False),
        ("medium-17", "Rose garland top, pink drapes and carved gold chairs", False),
        ("medium-18", "Rose top, starlight backdrop and candle globes", True),
        ("medium-19", "Lit arches with gold sequin strands and Rajasthani umbrellas", True, "Aalaya Decors"),
        ("medium-20", "Rose top, sequin drapes and candelabras", True),
    ],
    "heavy": [
        ("mandap-heavy", "Marriage mandap at the Heavy level: our richest flowers", False),
        ("heavy-01", "Full strand wall in greenery, lotus lamps and a big urli", False),
        ("heavy-02", "Solid flower frame around a full strand wall", False),
        ("heavy-03", "Jasmine canopy with twin gold urlis and marigold bowls", False),
        ("heavy-04", "Mustard lotus-arch backdrop with a big petal rangoli", False, "@thesacredspacesdecors"),
        ("heavy-05", "Strand wall, twin gold seats and petal circles", False),
        ("heavy-06", "Long rail of strands with sunflowers and brass charms", True),
        ("heavy-07", "White strand curtain, lotus urli seat and a marigold carpet", False, "@kcraft_a_life"),
        ("heavy-08", "Marigold frame and layered swags on a teal backdrop", False, "decorbykrishna.com"),
        ("heavy-09", "Flower and hedge panels with a red lotus centrepiece", False),
        ("heavy-10", "Jute panel with a painted procession, swags and lotus buds", False, "decorbykrishna.com"),
        ("heavy-11", "Painted bird-and-flower wall, gold chair, kolam floor", False),
        ("heavy-12", "Silk saree backdrop, palm-leaf panels and brass lamps", False),
        ("heavy-13", "Strands over a wall of banana plants, carved seat", False),
        ("heavy-14", "Handloom wall, peacock cane panels and a carved screen", False, "decorbykrishna.com"),
        ("heavy-15", "Crystal curtains on starlight drapes with rose tops", True, "Tradi_Decors"),
        ("heavy-16", "Gold arches, crystal strands and a big flower bed", True),
    ],
}

DD = [("decor", "Décor", "Simple, medium and heavy stages"), ("food", "Food", "Menus and catering"), ("venue", "Venue", "Halls and spaces")]


def esc(s):
    return s.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;").replace('"', "&quot;")


def head(title, desc, path, extra_css=""):
    return f"""<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<title>{esc(title)} · V5 Events</title>
<meta name="description" content="{esc(desc)}">
<link rel="icon" href="/favicon.svg" type="image/svg+xml">
<link rel="canonical" href="https://v5-events.com{path}">
<meta property="og:type" content="website">
<meta property="og:site_name" content="V5 Events">
<meta property="og:title" content="{esc(title)} · V5 Events">
<meta property="og:description" content="{esc(desc)}">
<meta property="og:url" content="https://v5-events.com{path}">
<meta property="og:image" content="https://v5-events.com/images/og-v5-events.jpg">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta name="twitter:card" content="summary_large_image">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Cormorant+Garamond:ital,wght@0,500;0,600;0,700;1,500&family=Hind:wght@400;500;600&family=Martel+Sans:wght@600;700;800&display=swap">
<link rel="stylesheet" href="/assets/site.css">
<link rel="stylesheet" href="/assets/packages.css">
{extra_css}</head>
<body>

<div class="utility"><div class="wrap">
  <span>Weddings, birthdays and corporate events across the Seattle area</span>
  <span>Call or WhatsApp <a href="tel:+14255031212">(425) 503-1212</a> · <a href="mailto:v5eventhub@gmail.com">v5eventhub@gmail.com</a></span>
</div></div>
"""


def header(cur):
    links = "".join(
        f'\n          <a href="/packages/{k}/"{" aria-current=\"page\"" if k == cur else ""}>{t}<small>{d}</small></a>' for k, t, d in DD)
    return f"""
<header class="site-header">
  <div class="wrap" style="position:relative">
    <a class="logo" href="/" aria-label="V5 Events home"><img src="/assets/logo.svg" alt="V5 Events · Event Management · Seattle" width="430" height="120"></a>
    <button class="menu-toggle" type="button" aria-expanded="false" aria-controls="menu">Menu</button>
    <nav class="menu" id="menu" aria-label="Main">
      <a href="/#services">Services</a>
      <a href="/#ceremonies">Ceremonies</a>
      <div class="dd current">
        <button class="dd-btn" type="button" aria-expanded="false" aria-haspopup="true">Packages</button>
        <div class="dd-menu">{links}
        </div>
      </div>
      <a href="/calendar/">Calendar</a>
      <a href="/#weddings">Our work</a>
      <a href="/#about">About</a>
      <a class="btn primary small" href="/intake/">Request a quote</a>
    </nav>
  </div>
</header>
"""


FOOTER = """
<footer class="site-footer">
  <div class="toran" aria-hidden="true"></div>
  <div class="wrap">
    <div>
      <a class="logo" href="/"><img src="/assets/logo-light.svg" alt="V5 Events" width="430" height="120"></a>
      <p style="margin:0;max-width:22em">Indian and Telugu wedding planning across the Seattle area.</p>
    </div>
    <div><h3>Packages</h3><ul><li><a href="/packages/decor/">Décor packages</a></li><li><a href="/packages/food/">Food packages</a></li><li><a href="/packages/venue/">Venue packages</a></li><li><a href="/#services">All services</a></li></ul></div>
    <div><h3>Plan</h3><ul><li><a href="/intake/">Request a quote</a></li><li><a href="/calendar/">Our calendar</a></li><li><a href="/#ceremonies">Ceremonies</a></li><li><a href="/terms/">Service terms</a></li><li><a href="/#about">About us</a></li></ul></div>
    <div><h3>Contact</h3><ul><li><a href="tel:+14255031212">(425) 503-1212</a></li><li>Call or WhatsApp</li><li><a href="mailto:v5eventhub@gmail.com">v5eventhub@gmail.com</a></li><li>Seattle area, WA</li><li><a href="https://v5-events.com/">v5-events.com</a></li></ul></div>
    <div class="legal"><span>© <span data-year>2026</span> V5 Events</span><span>Every ceremony, beautifully planned.</span></div>
  </div>
</footer>
"""


def pkg_nav(cur):
    return '<nav class="pkg-switch" aria-label="Packages">' + "".join(
        f'<a href="/packages/{k}/"{" aria-current=\"page\"" if k == cur else ""}>{t}</a>' for k, t, _ in DD) + "</nav>"


def size(stem):
    with Image.open(SITE / "images" / "decor" / f"{stem}-sm.jpg") as im:
        return im.size


def decor_page():
    hero_imgs = ["mandap-simple", "mandap-medium", "mandap-heavy"]
    hero = "".join(
        f'<figure class="stack s{i}" style="--c:{TIERS[i]["color"]}"><img src="/images/decor/{st}-sm.jpg" alt="" width="{size(st)[0]}" height="{size(st)[1]}"><figcaption>{TIERS[i]["name"]}</figcaption></figure>'
        for i, st in enumerate(hero_imgs))

    cer_cards = ""
    for stem, name, text, where in CEREMONIES:
        w, h = size(stem)
        cer_cards += f"""
        <article class="cer-card reveal">
          <div class="cc-img"><img src="/images/decor/{stem}-sm.jpg" alt="{name} décor" width="{w}" height="{h}" loading="lazy"></div>
          <div class="cc-body"><h3>{name}</h3><p>{text}</p><span class="where">{where}</span></div>
        </article>"""

    cards = ""
    for ti, t in enumerate(TIERS):
        cover = f"mandap-{t['key']}"
        w, h = size(cover)
        rows = "".join(
            f"<li{' class=\"no\"' if v is None else ''}><b>{k}</b>{v if v else 'Not included'}</li>" for k, v in t["cer"])
        cards += f"""
      <a class="tier-card reveal" href="#{t['key']}" style="--c:{t['color']};--soft:{t['soft']};--on:{t['ink']}">
        <div class="tc-img"><img src="/images/decor/{cover}-sm.jpg" alt="" width="{w}" height="{h}" loading="lazy"></div>
        <div class="tc-body">
          <span class="tc-n">{t['n']}</span>
          <h3>{t['name']}</h3>
          <div class="dots" aria-label="{t['n']} of 3">{''.join('<i class="on"></i>' if j <= ti else '<i></i>' for j in range(3))}</div>
          <p class="tc-tag">{t['tag']}</p>
          <ul>{rows}</ul>
          <div class="tc-meta"><span><b>Flowers</b>{t['flowers']}</span><span><b>Our team</b>{t['team']}</span></div>
          <p class="best"><b>Best for</b> {t['best']}</p>
          <span class="tc-go">See {len(PHOTOS[t['key']])} {t['name'].lower()} setups →</span>
        </div>
      </a>"""

    sections = ""
    for t in TIERS:
        figs = ""
        for stem, cap, eve, *cr in PHOTOS[t["key"]]:
            w, h = size(stem)
            tag = '<span class="tag">Evening style</span>' if eve else ""
            credit = f'<small class="credit">Photo: {esc(cr[0])}</small>' if cr else ""
            plain = cap.replace("&amp;", "&")
            figs += f"""
        <figure class="ph-card reveal">
          <button type="button" class="ph-open" data-full="/images/decor/{stem}.jpg" data-cap="{esc(plain)}{(" · Photo: " + esc(cr[0])) if cr else ""}" data-tier="{t['name']}">
            <span class="ph-frame"><img src="/images/decor/{stem}-sm.jpg" alt="{esc(t['name'])} décor: {esc(plain)}" width="{w}" height="{h}" loading="lazy" decoding="async">{tag}<span class="zoom" aria-hidden="true"></span></span>
          </button>
          <figcaption><span>{cap}{credit}</span></figcaption>
        </figure>"""
        rows = "".join(f"<li><b>{k}</b><span>{v}</span></li>" for k, v in t["incl"])
        sections += f"""
  <section class="tier-sec" id="{t['key']}" style="--c:{t['color']};--soft:{t['soft']};--on:{t['ink']}">
    <div class="wrap">
      <div class="tier-band reveal">
        <div class="tb-title">
          <span class="tc-n">{t['n']} · Gallery</span>
          <h2>{t['name']} décor</h2>
          <p>{t['lede']}</p>
        </div>
        <ul class="tb-incl">{rows}</ul>
      </div>
      <div class="gallery">{figs}
      </div>
    </div>
  </section>"""

    def cell(t, v):
        return f'<span style="--c:{t["color"]};--soft:{t["soft"]}">{v}</span>'
    comp_head = '<div class="cr ch"><b>Ceremony</b>' + "".join(f'<span style="--c:{t["color"]};--on:{t["ink"]}">{t["name"]}</span>' for t in TIERS) + "</div>"
    comp = ""
    for i, (lbl, _) in enumerate(TIERS[0]["cer"]):
        comp += f'<div class="cr"><b>{lbl}</b>' + "".join(cell(t, t["cer"][i][1] or '<em class="no">Not included</em>') for t in TIERS) + "</div>"
    for lbl, key in [("Photo booth", "booth"), ("Flowers", "flowers"), ("Our team", "team")]:
        comp += f'<div class="cr"><b>{lbl}</b>' + "".join(cell(t, t[key]) for t in TIERS) + "</div>"
    comp += '<div class="cr"><b>Add-ons</b>' + "".join(cell(t, "Engagement and reception décor" + (", photo booth" if t["key"] == "simple" else "")) for t in TIERS) + "</div>"

    mandaps = "".join(f"""
        <figure class="mandap reveal"><img src="/images/decor/{st}.jpg" alt="Mandap drawing: {cap}" width="800" height="622" loading="lazy"><figcaption><b>Design {i}</b>{cap}</figcaption></figure>""" for i, (st, cap) in enumerate(MANDAPS, 1))
    levels_row = "".join(
        f'<figure class="lvl reveal" style="--c:{t["color"]}"><img src="/images/decor/mandap-{t["key"]}-sm.jpg" alt="Mandap at the {t["name"]} level" width="{size("mandap-" + t["key"])[0]}" height="{size("mandap-" + t["key"])[1]}" loading="lazy"><figcaption><i></i>{t["name"]}</figcaption></figure>'
        for t in TIERS)
    addons = "".join(f'<li class="reveal"><b>{n}</b><span>{d}</span></li>' for n, d in ADDONS)

    total = sum(len(v) for v in PHOTOS.values())
    html = head("Décor Packages", "V5 Events wedding décor in three levels, Simple, Medium and Heavy, for Bride & Groom, Mehendi & Sangeet, Haldi and the Marriage mandap. See what each level includes, mandap designs, add-ons and photos.", "/packages/decor/")
    html += header("decor")
    tabs = [("#ceremonies-covered", "Ceremonies", None), ("#compare", "Compare", None), ("#mandap", "Mandap", None), ("#addons", "Add-ons", None)] + [(f'#{t["key"]}', t["name"], t) for t in TIERS]
    tab_html = "".join(
        (f'<a href="{h}" style="--c:{t["color"]}"><i></i>{n}<small>{len(PHOTOS[t["key"]])}</small></a>' if t else f'<a href="{h}" class="plain">{n}</a>')
        for h, n, t in tabs)
    html += f"""
<main class="pkg">
  <section class="pkg-hero">
    <div class="wrap">
      <div class="ph-copy">
        {pkg_nav('decor')}
        <div class="eyebrow">Packages · Décor</div>
        <h1>Wedding décor in <em>three levels</em></h1>
        <p>One look across every ceremony: Bride &amp; Groom (Pelli Koduku and Pelli Kuthuru), Mehendi &amp; Sangeet, Haldi and the Marriage mandap. Pick how grand you want to go: each level adds fuller setups, richer flowers and more details.</p>
        <div class="hero-cta">
          <a class="btn primary" href="/intake/">Request a quote</a>
          <a class="btn outline" href="#compare">Compare the levels</a>
        </div>
      </div>
      <div class="ph-stack" aria-hidden="true">{hero}</div>
    </div>
  </section>

  <nav class="tier-tabs" aria-label="On this page">
    <div class="wrap">{tab_html}</div>
  </nav>

  <section class="s" id="ceremonies-covered">
    <div class="wrap">
      <div class="s-head"><div><div class="eyebrow">What a package covers</div><h2>Every ceremony, one look</h2><p>Your package decorates each ceremony of the wedding in one matching style. Engagement and reception décor can be added on.</p></div></div>
      <div class="cer-grid">{cer_cards}
      </div>
    </div>
  </section>

  <section class="s tiers" id="compare">
    <div class="wrap">
      <div class="s-head"><div><div class="eyebrow">Choose how grand you want to go</div><h2>Simple, Medium or Heavy?</h2><p>Each level builds on the one before it. A <b>+</b> means it's added on top of the level to its left.</p></div></div>
      <div class="tier-cards">{cards}
      </div>
      <h3 class="sub reveal">What each step up adds</h3>
      <div class="compare-scroll reveal"><div class="compare" role="table" aria-label="What each level includes">{comp_head}{comp}</div></div>
      <p class="fine">Setup and teardown are included at every level. Your final quote depends on your guest count and design.</p>
    </div>
  </section>

  <section class="s" id="mandap">
    <div class="wrap">
      <div class="s-head"><div><div class="eyebrow">Choose your mandap</div><h2>Pick the mandap you love</h2><p>Every level includes a mandap for the marriage, and you can choose any of these four designs whichever level you pick. Drawings show the shape of each design; colours and flowers are chosen with your family.</p></div></div>
      <div class="mandap-grid">{mandaps}
      </div>
      <h3 class="sub reveal">The same mandap at each level</h3>
      <div class="lvl-row">{levels_row}
      </div>
    </div>
  </section>

  <section class="s" id="addons">
    <div class="wrap">
      <div class="s-head"><div><div class="eyebrow">Add-ons</div><h2>Add more to any package</h2><p>Priced in your quote, so you only pay for what you add.</p></div></div>
      <ul class="addons">{addons}
      </ul>
    </div>
  </section>
{sections}

  <section class="s" id="scope">
    <div class="wrap">
      <div class="s-head"><div><div class="eyebrow">One team, the whole wedding</div><h2>Décor, food and venue, planned together</h2><p>We plan your décor, food and venue as one, so every ceremony comes together in a single plan with one team looking after it.</p></div></div>
      <div class="scope">
        <div class="scope-card ours reveal"><h3>Décor</h3><ul><li>Design for every ceremony</li><li>Mandap, stages and lighting</li><li>Entrances, aisle and flowers</li><li>Delivery, setup and teardown</li></ul></div>
        <div class="scope-card reveal"><h3>Food &amp; venue</h3><ul><li>Menus and catering for each ceremony: see our <a href="/packages/food/">food packages</a></li><li>Halls and event spaces: see our <a href="/packages/venue/">venue packages</a></li><li>Floor plan and setup times, matched to your décor</li></ul></div>
      </div>
    </div>
  </section>

  <section class="s">
    <div class="wrap">
      <div class="pkg-cta reveal">
        <div>
          <div class="eyebrow">Designed for you</div>
          <h2>Like a style? Let's make it yours.</h2>
          <p>These {total} photos show the look of each level; photos by other decorators are credited under each one. Your décor is designed with you: we match the colours, flowers and layout to your ceremonies, venue and budget, and agree the design with you before the event.</p>
        </div>
        <div class="hero-cta"><a class="btn gold" href="/intake/">Request a quote</a><a class="btn outline light" href="tel:+14255031212">Call (425) 503-1212</a></div>
      </div>
    </div>
  </section>
</main>

<div class="lightbox" id="lightbox" role="dialog" aria-modal="true" aria-label="Photo viewer" hidden>
  <button class="lb-close" type="button" aria-label="Close">×</button>
  <button class="lb-prev" type="button" aria-label="Previous photo">‹</button>
  <figure><img alt=""><figcaption><b></b><span></span></figcaption></figure>
  <button class="lb-next" type="button" aria-label="Next photo">›</button>
</div>
"""
    html += FOOTER
    html += """
<script src="/assets/site.js"></script>
<script src="/assets/packages.js"></script>
</body>
</html>
"""
    return html


def soon_page(key, title, h1, lede, points):
    lis = "".join(f"<li>{p}</li>" for p in points)
    html = head(f"{title} Packages", lede, f"/packages/{key}/")
    html += header(key)
    html += f"""
<main class="pkg">
  <section class="pkg-hero soon">
    <div class="wrap">
      <div class="ph-copy">
        {pkg_nav(key)}
        <div class="eyebrow">Packages · {title}</div>
        <h1>{h1}</h1>
        <p>{lede}</p>
        <div class="soon-box">
          <span class="soon-tag">Package details coming soon</span>
          <ul>{lis}</ul>
          <p>Until the full packages are up, tell us about your event and we'll send you options and a quote.</p>
        </div>
        <div class="hero-cta">
          <a class="btn primary" href="/intake/">Request a quote</a>
          <a class="btn outline" href="/packages/decor/">See décor packages</a>
        </div>
      </div>
    </div>
  </section>
</main>
"""
    html += FOOTER
    html += """
<script src="/assets/site.js"></script>
</body>
</html>
"""
    return html


def main():
    out = SITE / "packages"
    (out / "decor").mkdir(parents=True, exist_ok=True)
    (out / "decor" / "index.html").write_text(decor_page())
    (out / "food").mkdir(exist_ok=True)
    (out / "food" / "index.html").write_text(soon_page(
        "food", "Food", "Food &amp; catering <em>packages</em>",
        "Vegetarian and non-vegetarian menus for every ceremony, from a simple lunch to a full wedding feast.",
        ["Veg and non-veg menu options for each event", "Live counters (dosa, chaat, jalebi and more)", "Serving staff and setup"]))
    (out / "venue").mkdir(exist_ok=True)
    (out / "venue" / "index.html").write_text(soon_page(
        "venue", "Venue", "Venue <em>packages</em>",
        "Halls and spaces across the Seattle area for each ceremony, with setup and cleaning arranged for you.",
        ["Halls sized for your guest count", "Setup, cleaning and cleaners", "Help choosing the right space for each ceremony"]))
    # /packages/ itself goes to the décor page.
    (out / "index.html").write_text('<!doctype html><meta charset="utf-8"><title>Packages · V5 Events</title><meta http-equiv="refresh" content="0; url=/packages/decor/"><link rel="canonical" href="https://v5-events.com/packages/decor/"><a href="/packages/decor/">Packages</a>\n')
    print("wrote", out)


if __name__ == "__main__":
    main()
