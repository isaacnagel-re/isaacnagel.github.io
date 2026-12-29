#!/usr/bin/env python3
"""Builds the Neighborhoods section: /neighborhoods/ (hub) and one page per area.

Edit the AREAS list or KW_SEARCH_URL below, then run from the repo root:

    python3 _tools/build_neighborhoods.py

It rewrites neighborhoods/*.html. Folders starting with "_" are not published by
GitHub Pages, so this script never shows up on the live site.
"""
import html
import os

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(ROOT, "neighborhoods")

# Isaac's KW agent-site home search (free, built-in IDX). {place} is filled from
# KW_PLACE_IDS below, e.g. "Wayzata-MN-USA/951973". An area without a place id
# (or an empty KW_SEARCH_URL) sends people to the buyer intake form instead.
# To find a new city's id: search it on isaacnagel.kw.com and copy the URL path.
KW_SEARCH_URL = "https://isaacnagel.kw.com/search/sale/{place}"
KW_PLACE_IDS = {
    "wayzata": "Wayzata-MN-USA/951973",
    "excelsior": "Excelsior-MN-USA/934551",
    "minnetonka": "Minnetonka-MN-USA/942821",
    "orono": "Orono-MN-USA/944765",
    "mound": "Mound-MN-USA/943295",
    "shorewood": "Shorewood-MN-USA/949000",
    "deephaven": "Deephaven-MN-USA/932869",
    "chanhassen": "Chanhassen-MN-USA/931347",
    "victoria": "Victoria-MN-USA/951349",
    "edina": "Edina-MN-USA/933898",
    "eden-prairie": "Eden-Prairie-MN-USA/933871",
    "plymouth": "Plymouth-MN-USA/946004",
}

FILTERS = [
    ("all", "All areas"),
    ("lake", "On Lake Minnetonka"),
    ("hennepin", "Hennepin County"),
    ("carver", "Carver County"),
]

AREAS = [
    {
        "slug": "wayzata", "name": "Wayzata", "county": "Hennepin County", "tags": ["lake", "hennepin"],
        "feature": True,
        "tagline": "A walkable lakefront downtown on Wayzata Bay.",
        "schools": "Mostly Wayzata Public Schools",
        "intro": [
            "Wayzata wraps around the north shore of Lake Minnetonka, and its downtown sits right on the water. Lake Street is lined with locally owned shops, restaurants and coffee spots, with the public docks and Wayzata Bay a few steps away.",
            "Homes range from lake-view condos and townhomes near downtown to established neighborhoods on wooded lots and lakeshore estates. It's small, so homes here tend to go quickly.",
        ],
        "favorites": [
            ("Lake Street", "Boutiques, patios and some of the best people-watching on the lake."),
            ("Wayzata Bay docks", "Watch the sailboats, or tie up your own boat and walk to dinner."),
            ("James J. Hill Days", "The town's late-summer festival, named for the railroad builder."),
        ],
        "great_for": "Walkability, lake views and a true small-town downtown",
        "nearby": ["orono", "minnetonka", "plymouth"],
        "photo": {"caption": "Wayzata Bay from the public docks", "author": "Thomson200", "license": "CC0",
                  "url": "https://commons.wikimedia.org/wiki/File:Wayzata_Bay_Aug_2022_1.jpg"},
    },
    {
        "slug": "excelsior", "name": "Excelsior", "county": "Hennepin County", "tags": ["lake", "hennepin"],
        "feature": True,
        "tagline": "Historic main street charm on the south shore.",
        "schools": "Minnetonka Public Schools",
        "intro": [
            "Excelsior is a tiny lake town with a big personality. Water Street's historic storefronts lead straight down to the docks, The Commons park and a public beach on Excelsior Bay.",
            "Expect older homes with character, cottages a short walk from the lake, and lakeshore homes on the bays. The Lake Minnetonka LRT Regional Trail makes it easy to bike to neighboring towns.",
        ],
        "favorites": [
            ("Water Street", "Ice cream, bookstores, bakeries and restaurants in a historic district."),
            ("The Commons", "Lakeside park with a beach, ball fields and the town's Fourth of July fireworks."),
            ("Excelsior docks", "Home port for lake cruises and the restored Steamboat Minnehaha."),
        ],
        "great_for": "Character homes, summer on the water and a walk-to-everything downtown",
        "nearby": ["shorewood", "deephaven", "chanhassen"],
        "photo": {"caption": "Lake homes and docks in Excelsior", "author": "Tony Webster", "license": "CC BY 2.0",
                  "url": "https://commons.wikimedia.org/wiki/File:Lake_Minnetonka_Homes_and_Docks_-_Excelsior_-_Minnesota.jpg"},
    },
    {
        "slug": "minnetonka", "name": "Minnetonka", "county": "Hennepin County", "tags": ["lake", "hennepin"],
        "tagline": "Wooded neighborhoods, top schools and easy commutes.",
        "schools": "Minnetonka, Hopkins and Wayzata districts, depending on the address",
        "intro": [
            "Minnetonka is the biggest city on our list, with tree-lined neighborhoods, creeks and ponds, and its own corner of the big lake at Gray's Bay. It's close to everything, with quick access to Highway 7, I-494 and I-394.",
            "Housing is the most varied in the area: ramblers and split-levels on big wooded lots, newer construction, townhomes and condos. That mix makes it a great place to start a search.",
        ],
        "favorites": [
            ("Ridgedale Center", "The area's main shopping destination, plus restaurants nearby."),
            ("Minnehaha Creek", "Paddle or walk along the creek as it winds through town."),
            ("City parks and trails", "Purgatory Park, Lone Lake Park and miles of connected trails."),
        ],
        "great_for": "Variety of homes, strong schools and a central location",
        "nearby": ["wayzata", "deephaven", "eden-prairie"],
        "photo": {"caption": "Gray's Bay, Lake Minnetonka", "author": "Tony Webster", "license": "CC BY-SA 3.0",
                  "url": "https://commons.wikimedia.org/wiki/File:01_Gray%27s_Bay,_Lake_Minnetonka,_Minnesota_2307444116_o.jpg"},
    },
    {
        "slug": "orono", "name": "Orono", "county": "Hennepin County", "tags": ["lake", "hennepin"],
        "tagline": "Room to breathe, from lakeshore estates to hobby farms.",
        "schools": "Mostly Orono Public Schools",
        "intro": [
            "Orono covers a huge stretch of Lake Minnetonka shoreline, including much of Big Island. Away from the water, it's quiet and green, with larger lots, horse properties and winding roads.",
            "Homes here lean toward acreage and lakeshore, with a few close-knit neighborhoods around Navarre and Crystal Bay. If privacy and space are at the top of your list, start here.",
        ],
        "favorites": [
            ("Big Island", "A wooded island park in the middle of the lake, reachable by boat."),
            ("Noerenberg Gardens", "Free formal gardens on Crystal Bay, run by Three Rivers Park District."),
            ("Orono schools", "A small district with a strong reputation and a single campus."),
        ],
        "great_for": "Space, privacy, acreage and lakeshore",
        "nearby": ["wayzata", "mound", "shorewood"],
        "photo": {"caption": "Big Island, Lake Minnetonka", "author": "August Schwerdfeger", "license": "CC BY 4.0",
                  "url": "https://commons.wikimedia.org/wiki/File:Big_Island,_Lake_Minnetonka_2021-05-09.jpg"},
    },
    {
        "slug": "mound", "name": "Mound", "county": "Hennepin County", "tags": ["lake", "hennepin"],
        "tagline": "Lake living with a more relaxed price tag.",
        "schools": "Westonka Public Schools",
        "intro": [
            "Mound sits on the west end of Lake Minnetonka, surrounded by bays and channels. Lots of homes here have lake access, lake views or a short walk to the water.",
            "It's often the most budget-friendly way into the lake lifestyle, with cabins and cottages, updated ramblers and newer construction.",
        ],
        "favorites": [
            ("Dakota Rail Regional Trail", "A paved trail that runs right through town toward Wayzata and beyond."),
            ("Bays and channels", "Easy boating to the rest of the lake from the quieter west side."),
            ("Westonka schools", "A small district serving Mound and nearby lake communities."),
        ],
        "great_for": "Getting onto the lake without the top-of-market price",
        "nearby": ["orono", "shorewood", "victoria"],
        "photo": {"caption": "Dakota Rail Regional Trail in Mound", "author": "TheRoadDudeMN", "license": "CC BY-SA 4.0",
                  "url": "https://commons.wikimedia.org/wiki/File:Dakota_Rail_Regional_Trail_in_Mound.jpg"},
    },
    {
        "slug": "shorewood", "name": "Shorewood", "county": "Hennepin County", "tags": ["lake", "hennepin"],
        "tagline": "Quiet streets between the big lake and Christmas Lake.",
        "schools": "Mostly Minnetonka Public Schools",
        "intro": [
            "Shorewood is a peaceful, mostly residential city on the south side of Lake Minnetonka. It touches several bays of the big lake and also surrounds much of Christmas Lake, one of the clearest lakes in the metro.",
            "You'll find classic family neighborhoods, wooded lots and lakeshore homes, all minutes from downtown Excelsior.",
        ],
        "favorites": [
            ("Christmas Lake", "A clear, spring-fed lake that's a local favorite for swimming."),
            ("Freeman Park", "The city's biggest park, with fields, trails and playgrounds."),
            ("LRT Regional Trail", "Bike or walk to Excelsior, Victoria and Hopkins."),
        ],
        "great_for": "Quiet neighborhoods close to Excelsior",
        "nearby": ["excelsior", "chanhassen", "mound"],
        "photo": {"caption": "Swans on Christmas Lake", "author": "Chardonnay Vance", "license": "CC BY-SA 3.0",
                  "url": "https://commons.wikimedia.org/wiki/File:Christmas_Lake_Swans_2006.JPG"},
    },
    {
        "slug": "deephaven", "name": "Deephaven", "county": "Hennepin County", "tags": ["lake", "hennepin"],
        "tagline": "Historic lake estates and wooded, winding roads.",
        "schools": "Minnetonka Public Schools",
        "intro": [
            "Deephaven was one of Lake Minnetonka's original summer getaways. In the 1880s, it was home to the grand Hotel St. Louis. Today it's a small, wooded town with winding roads and historic homes on the bays.",
            "Homes range from mid-century houses on generous lots to landmark lakeshore estates. With so few homes, the right one doesn't come up often.",
        ],
        "favorites": [
            ("Historic lake homes", "Some of the lake's oldest and most storied properties."),
            ("Carson's Bay and St. Louis Bay", "Calm bays for boating and paddling."),
            ("Close to Excelsior and Wayzata", "Two lake downtowns, each a short drive away."),
        ],
        "great_for": "Privacy, history and established lakeshore",
        "nearby": ["excelsior", "minnetonka", "wayzata"],
        "photo": {"caption": "Sunset on Lake Minnetonka", "author": "Mnkittycat", "license": "CC BY-SA 4.0",
                  "url": "https://commons.wikimedia.org/wiki/File:Lake_Minnetonka_sunset.jpg"},
    },
    {
        "slug": "chanhassen", "name": "Chanhassen", "county": "Carver County", "tags": ["carver"],
        "feature": True,
        "tagline": "Parks, lakes and newer neighborhoods just south of the lake.",
        "schools": "Eastern Carver County Schools, or Minnetonka in the north",
        "intro": [
            "Chanhassen sits just south of Lake Minnetonka and is full of smaller lakes, parks and trails. It's known for great schools and a strong sense of community.",
            "You'll find a lot of newer construction and family neighborhoods, plus homes on Lake Minnewashta, Lake Ann and Lotus Lake.",
        ],
        "favorites": [
            ("Lake Minnewashta Regional Park", "Beach, trails and a boat launch."),
            ("Chanhassen Dinner Theatres", "A Twin Cities classic for dinner and a show."),
            ("Minnesota Landscape Arboretum", "Over a thousand acres of gardens and trails, right next door."),
        ],
        "great_for": "Newer homes, parks and family neighborhoods",
        "nearby": ["victoria", "shorewood", "eden-prairie"],
        "photo": {"caption": "Lake Minnewashta Regional Park", "author": "Thomson200", "license": "CC0",
                  "url": "https://commons.wikimedia.org/wiki/File:Lake_Minnewashta_Regional_Park,_Aug_2023.jpg"},
    },
    {
        "slug": "victoria", "name": "Victoria", "county": "Carver County", "tags": ["carver"],
        "tagline": "A growing small town surrounded by lakes and parkland.",
        "schools": "Mostly Eastern Carver County Schools",
        "intro": [
            "Victoria has a small-town downtown and a lot of open space. Carver Park Reserve covers a big part of the city, and lakes like Steiger, Zumbra and Auburn are never far away.",
            "It's one of the faster-growing cities in the area, with many newer neighborhoods alongside older homes near downtown.",
        ],
        "favorites": [
            ("Carver Park Reserve", "Thousands of acres of trails, lakes and the Lowry Nature Center."),
            ("Downtown Victoria", "Local restaurants, coffee and small shops along Victoria Drive."),
            ("LRT Regional Trail", "A paved trail east toward Excelsior and Hopkins."),
        ],
        "great_for": "Newer construction, nature and small-town feel",
        "nearby": ["chanhassen", "mound", "excelsior"],
        "photo": {"caption": "Steiger Lake, Victoria", "author": "Thomson200", "license": "CC0",
                  "url": "https://commons.wikimedia.org/wiki/File:Steiger_Lake,_Victoria_MN_Sept_2019.jpg"},
    },
    {
        "slug": "edina", "name": "Edina", "county": "Hennepin County", "tags": ["hennepin"],
        "tagline": "Classic neighborhoods, shopping and dining near the city.",
        "schools": "Mostly Edina Public Schools",
        "intro": [
            "Edina sits right next to Minneapolis, with established neighborhoods, top-rated schools and some of the best shopping and dining in the metro.",
            "Housing ranges from historic homes in the Country Club District to mid-century ramblers and newer condos near Southdale and Centennial Lakes.",
        ],
        "favorites": [
            ("50th & France", "A walkable district of shops, restaurants and a theater."),
            ("Southdale Center", "The first fully enclosed shopping mall in the U.S., opened in 1956."),
            ("Centennial Lakes Park", "Walking paths, paddle boats in summer and skating in winter."),
        ],
        "great_for": "City convenience with a suburban feel",
        "nearby": ["minnetonka", "eden-prairie", "plymouth"],
        "photo": {"caption": "50th Street, Edina", "author": "Thomson200", "license": "CC0",
                  "url": "https://commons.wikimedia.org/wiki/File:50th_Street,_Edina,_MN_Oct_2017_1.jpg"},
    },
    {
        "slug": "eden-prairie", "name": "Eden Prairie", "county": "Hennepin County", "tags": ["hennepin"],
        "tagline": "Parks, trails and river bluffs in a well-planned suburb.",
        "schools": "Mostly Eden Prairie Schools",
        "intro": [
            "Eden Prairie is known for its parks, its trails and its views of the Minnesota River valley. It's a big employment hub, so many people live close to work.",
            "You'll find everything from starter townhomes to large homes on the bluffs, plus lots of homes on or near its many small lakes.",
        ],
        "favorites": [
            ("Purgatory Creek Park", "Boardwalks and trails through wetlands and prairie."),
            ("Staring Lake Park", "Beach, fishing pier, amphitheater and a big trail loop."),
            ("Minnesota River Bluffs Trail", "A crushed-limestone trail along the river valley."),
        ],
        "great_for": "Parks, trails and short commutes",
        "nearby": ["minnetonka", "chanhassen", "edina"],
        "photo": {"caption": "Purgatory Creek Park, Eden Prairie", "author": "Thomson200", "license": "CC0",
                  "url": "https://commons.wikimedia.org/wiki/File:Purgatory_Creek_Park,_Eden_Prairie,_MN_Aug_2023_01.jpg"},
    },
    {
        "slug": "plymouth", "name": "Plymouth", "county": "Hennepin County", "tags": ["hennepin"],
        "tagline": "Lakes, parks and a wide range of homes northeast of Wayzata.",
        "schools": "Wayzata Public Schools for much of the city, plus Robbinsdale, Hopkins and Osseo",
        "intro": [
            "Plymouth is a large, well-kept suburb just northeast of Wayzata. It's home to Medicine Lake and a long list of parks, pools and trails.",
            "It has a little bit of everything: affordable townhomes and condos, family neighborhoods and executive homes, many in the sought-after Wayzata school district.",
        ],
        "favorites": [
            ("Medicine Lake", "One of the largest lakes in Hennepin County, with French Regional Park on its north shore."),
            ("The Hilde Performance Center", "Outdoor concerts and movies all summer."),
            ("City parks and trails", "More than a hundred miles of trails across the city."),
        ],
        "great_for": "Value, variety and Wayzata schools",
        "nearby": ["wayzata", "minnetonka", "orono"],
        "photo": {"caption": "Medicine Lake from the air", "author": "Bobak Ha'Eri", "license": "CC BY-SA 3.0",
                  "url": "https://commons.wikimedia.org/wiki/File:2009-0722-MedicineLake.jpg"},
    },
]

HUB_PHOTO = {"caption": "Lake Minnetonka from the air", "author": "edkohler", "license": "CC BY 2.0",
             "url": "https://commons.wikimedia.org/wiki/File:Lake_Minnetonka_aerial.jpg"}

BY_SLUG = {a["slug"]: a for a in AREAS}
e = html.escape

ARROW = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M5 12h14M13 6l6 6-6 6"/></svg>'
PIN = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M12 21s-7-6.2-7-11.5a7 7 0 0 1 14 0C19 14.8 12 21 12 21z"/><circle cx="12" cy="9.5" r="2.5"/></svg>'
CAP = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M2 9.5 12 5l10 4.5-10 4.5z"/><path d="M6 11.5V16c1.7 1.5 3.7 2.2 6 2.2s4.3-.7 6-2.2v-4.5"/></svg>'
WAVE = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M2 15c2.5 0 2.5-2 5-2s2.5 2 5 2 2.5-2 5-2 2.5 2 5 2"/><path d="M2 19c2.5 0 2.5-2 5-2s2.5 2 5 2 2.5-2 5-2 2.5 2 5 2"/><path d="M12 3v7M9 7l3 3 3-3"/></svg>'
HEART = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M12 20s-7.5-4.6-9.2-9.3C1.7 7.5 3.9 4.5 7.2 4.5c2 0 3.3 1 4.8 2.8 1.5-1.8 2.8-2.8 4.8-2.8 3.3 0 5.5 3 4.4 6.2C19.5 15.4 12 20 12 20z"/></svg>'
HOUSE = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M3 10.5 12 3l9 7.5"/><path d="M5 9.5V21h14V9.5"/><path d="M10 21v-6h4v6"/></svg>'
STAR = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="m12 3 2.6 5.6 6.1.7-4.5 4.2 1.2 6L12 16.6 6.6 19.5l1.2-6L3.3 9.3l6.1-.7z"/></svg>'

NAV = [("/listings", "Listings"), ("/calculator", "Mortgage Calculator"), ("/buyer", "Buyer Intake"), ("/sell", "Sell Your Home"),
       ("/neighborhoods/", "Neighborhoods"), ("/local-professionals", "Local Pros"), ("/about", "About")]


def nav_links(active, indent):
    out = []
    for href, label in NAV:
        cur = ' class="active" aria-current="page"' if href == active else ""
        out.append(f'{indent}<a href="{href}"{cur}>{label}</a>')
    return "\n".join(out)


def head(title, desc, canonical, og_image):
    return f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>{e(title)}</title>
<meta name="description" content="{e(desc)}">
<meta name="theme-color" content="#0F1F3D">
<link rel="canonical" href="https://isaacnagel.com{canonical}">
<meta property="og:title" content="{e(title)}">
<meta property="og:description" content="{e(desc)}">
<meta property="og:image" content="https://isaacnagel.com/images/brand/nagel-team-share-centered.jpg">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta property="og:image:alt" content="Nagel Team Real Estate, Keller Williams Premier Realty Lake Minnetonka">
<meta property="og:type" content="website">
<meta property="og:site_name" content="The Nagel Team">
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:image" content="https://isaacnagel.com/images/brand/nagel-team-share-centered.jpg">
<link rel="icon" type="image/png" href="/images/brand/nagel-team-icon.png">
<link rel="apple-touch-icon" href="/images/brand/nagel-team-icon.png">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=DM+Sans:ital,wght@0,300;0,400;0,500;0,600;0,700;1,400&family=DM+Serif+Display:ital@0;1&display=swap" rel="stylesheet">
<link rel="stylesheet" href="/neighborhoods/neighborhoods.css">
<script>document.documentElement.classList.add('js');</script>
</head>
<body>
"""


def header(active):
    return f"""<header>
  <div class="header-inner">
    <div class="brand">
      <img src="/images/isaac-avatar.jpg" width="46" height="46" alt="Isaac Nagel">
      <div>
        <div class="header-name">Isaac Nagel</div>
        <a class="logo" href="/">The Nagel Team</a>
        <div class="header-contact">
          <a href="tel:9524666356">(952) 466-6356</a>
          <a href="mailto:IsaacNagel@KW.com">IsaacNagel@KW.com</a>
        </div>
      </div>
    </div>
    <div class="header-right">
      <div class="kw-line">KW Premier Realty <span>· Lake Minnetonka</span></div>
      <nav class="header-nav" aria-label="Main">
{nav_links(active, "        ")}
      </nav>
    </div>
  </div>
</header>
"""


CONTACT = """  <section class="contact-card reveal" id="contact">
    <div>
      <div class="section-label">Get in touch</div>
      <h2>{title}</h2>
      <p>{text}</p>
    </div>
    <div class="contact-btns">
      <a href="tel:9524666356" class="btn btn-gold">📞 Call — (952) 466-6356</a>
      <a href="sms:9524666356" class="btn btn-outline-gold">💬 Text — (952) 466-6356</a>
      <a href="mailto:IsaacNagel@KW.com" class="btn btn-outline-white">✉️ IsaacNagel@KW.com</a>
    </div>
  </section>
"""

FOOTER = f"""<footer>
  <div class="footer-logo">The Nagel Team</div>
  <nav class="footer-nav" aria-label="Footer">
{nav_links(None, "    ")}
  </nav>
  <div class="footer-rule"></div>
  <div class="site-legal">
    <p class="legal-agent"><strong>Isaac Nagel</strong>, REALTOR&reg; · Minnesota Real Estate License #41026683</p>
    <p>Keller Williams Premier Realty Lake Minnetonka · 13100 Wayzata Blvd, Minnetonka, MN 55305 · <a href="tel:9524750111">(952) 475-0111</a></p>
    <p>Each Keller Williams office is independently owned and operated. &nbsp;<span class="eho">⌂ Equal Housing Opportunity</span></p>
    <p class="legal-links"><a href="/about">About Isaac</a><a href="/privacy">Privacy Policy</a></p>
  </div>
  &copy; 2026 Isaac Nagel · The Nagel Team · Keller Williams Premier Realty · Lake Minnetonka
</footer>
<script src="/neighborhoods/neighborhoods.js" defer></script>
</body>
</html>
"""


def credit(p, prefix="Photo"):
    return (f'{prefix}: {e(p["caption"])} by {e(p["author"])}, '
            f'<a href="{p["url"]}" target="_blank" rel="noopener">{e(p["license"])} via Wikimedia Commons</a>')


def listings_link(a):
    place = KW_PLACE_IDS.get(a["slug"])
    if KW_SEARCH_URL and place:
        href = KW_SEARCH_URL.replace("{place}", place)
        return f'<a class="btn btn-gold" href="{e(href)}" target="_blank" rel="noopener">See homes for sale in {e(a["name"])} {ARROW}</a>'
    return f'<a class="btn btn-gold" href="/buyer">Find me a home in {e(a["name"])} {ARROW}</a>'


def tile(a, extra_class="", heading="h3"):
    tags = " ".join(a["tags"])
    lake = '<span class="tile-tag">On the lake</span>' if "lake" in a["tags"] else ""
    return f"""      <a class="tile{extra_class}" href="/neighborhoods/{a['slug']}" data-tags="{tags}">
        <img src="/images/neighborhoods/{a['slug']}-tile.jpg" alt="{e(a['photo']['caption'])}" width="720" height="540" loading="lazy" decoding="async">
        <span class="tile-shade"></span>
        <span class="tile-top"><span class="tile-tag">{e(a['county'])}</span>{lake}</span>
        <span class="tile-body">
          <{heading} class="tile-name">{e(a['name'])}</{heading}>
          <span class="tile-line">{e(a['tagline'])}</span>
          <span class="tile-cta">Explore {e(a['name'])} {ARROW}</span>
        </span>
      </a>"""


def build_hub():
    counts = {k: (len(AREAS) if k == "all" else sum(k in a["tags"] for a in AREAS)) for k, _ in FILTERS}
    chips = "\n".join(
        f'      <button type="button" class="chip{" is-on" if k == "all" else ""}" data-filter="{k}" aria-pressed="{"true" if k == "all" else "false"}">{lbl} <span>{counts[k]}</span></button>'
        for k, lbl in FILTERS)
    tiles = "\n".join(tile(a, " tile-feature" if a.get("feature") else "") for a in AREAS)
    credits = "\n".join(f"      <li><b>{e(a['name'])}:</b> {credit(a['photo'], 'Photo')}</li>" for a in AREAS)
    desc = ("Explore Lake Minnetonka-area neighborhoods with Isaac Nagel of The Nagel Team: Wayzata, Excelsior, "
            "Minnetonka, Orono, Mound, Shorewood, Deephaven, Chanhassen, Victoria, Edina, Eden Prairie and Plymouth.")
    page = head("Lake Minnetonka Neighborhoods & Communities | The Nagel Team", desc, "/neighborhoods/",
                "/images/neighborhoods/lake-aerial.jpg")
    page += header("/neighborhoods/")
    page += f"""
<div class="nb-hero nb-hero-hub" style="--hero:url('/images/neighborhoods/lake-aerial.jpg')">
  <div class="wrap nb-hero-inner">
    <div class="eyebrow fade">Neighborhood guides</div>
    <h1 class="fade">Find your corner of <em>Lake Minnetonka.</em></h1>
    <p class="hero-lede fade">From walkable lake towns to quiet wooded streets, here's a quick look at the communities we know best. Tap any area to explore it.</p>
  </div>
</div>

<main class="wrap nb-main">

  <section aria-labelledby="areas-title">
    <h2 class="sr-only" id="areas-title">Areas we serve</h2>
    <div class="chips" role="toolbar" aria-label="Filter areas">
{chips}
    </div>
    <div class="tiles" id="tiles">
{tiles}
    </div>
    <p class="tiles-empty" hidden>No areas match that filter.</p>
  </section>

  <section class="nb-help reveal">
    <div class="icon">{PIN}</div>
    <div>
      <h2>Not sure which area fits you?</h2>
      <p>Tell me what matters most, like schools, commute, lake access or budget, and I'll suggest a few neighborhoods to tour.</p>
    </div>
    <a class="btn btn-navy" href="/buyer">Tell me what you want {ARROW}</a>
  </section>

{CONTACT.format(title="Let's find your <em>neighborhood.</em>", text="I live and work around Lake Minnetonka. Reach out and I'll help you compare areas, tour homes and make a confident move.")}
  <details class="credits">
    <summary>Photo credits</summary>
    <ul>
      <li><b>Top:</b> {credit(HUB_PHOTO, 'Photo')}</li>
{credits}
    </ul>
  </details>

</main>

"""
    page += FOOTER
    return page


def build_area(a):
    n = a["name"]
    lake_chip = f'<span class="fact-chip">{WAVE}On Lake Minnetonka</span>' if "lake" in a["tags"] else ""
    paras = "\n".join(f"        <p>{e(p)}</p>" for p in a["intro"])
    favs = "\n".join(f"""      <div class="fav reveal">
        <div class="icon">{STAR}</div>
        <h3>{e(t)}</h3>
        <p>{e(d)}</p>
      </div>""" for t, d in a["favorites"])
    near = "\n".join(tile(BY_SLUG[s], " tile-small") for s in a["nearby"])
    desc = f"{n}, MN neighborhood guide: {a['tagline']} Schools, local favorites and homes for sale with Isaac Nagel, The Nagel Team."
    page = head(f"Living in {n}, MN | Neighborhood Guide | The Nagel Team", desc, f"/neighborhoods/{a['slug']}",
                f"/images/neighborhoods/{a['slug']}.jpg")
    page += header("/neighborhoods/")
    page += f"""
<div class="nb-hero nb-hero-area" style="--hero:url('/images/neighborhoods/{a['slug']}.jpg')">
  <div class="wrap nb-hero-inner">
    <nav class="crumbs fade" aria-label="Breadcrumb"><a href="/neighborhoods/">Neighborhoods</a><span aria-hidden="true">/</span>{e(a['county'])}</nav>
    <h1 class="fade">{e(n)}</h1>
    <p class="hero-lede fade">{e(a['tagline'])}</p>
    <div class="fact-chips fade">
      <span class="fact-chip">{PIN}{e(a['county'])}</span>
      {lake_chip}
    </div>
  </div>
</div>

<main class="wrap nb-main">

  <section class="cta-bar reveal" aria-label="Homes in {e(n)}">
    <div>
      <b>Looking in {e(n)}?</b>
      <span>I'll set up a search and send you new listings as they hit the market.</span>
    </div>
    <div class="cta-btns">
      {listings_link(a)}
      <a class="btn btn-outline-navy" href="/sell">What's my home worth?</a>
    </div>
  </section>

  <section class="area-grid" aria-labelledby="life-title">
    <div class="area-story reveal">
      <div class="section-label">Life in {e(n)}</div>
      <h2 class="section-title" id="life-title">What it's like to live here.</h2>
{paras}
    </div>
    <aside class="facts reveal" aria-label="Good to know">
      <h3>Good to know</h3>
      <dl>
        <div><dt>{PIN}County</dt><dd>{e(a['county'])}</dd></div>
        <div><dt>{CAP}Schools</dt><dd>{e(a['schools'])}</dd></div>
        <div><dt>{HEART}Great for</dt><dd>{e(a['great_for'])}</dd></div>
        <div><dt>{HOUSE}Homes for sale</dt><dd><a href="#contact">Ask me what's available</a></dd></div>
      </dl>
      <p class="facts-note">School boundaries don't always follow city lines, so always confirm the district for a specific address.</p>
    </aside>
  </section>

  <section aria-labelledby="fav-title">
    <div class="section-head reveal">
      <div>
        <div class="section-label">Local favorites</div>
        <h2 class="section-title" id="fav-title">A few reasons people love {e(n)}.</h2>
      </div>
    </div>
    <div class="favs">
{favs}
    </div>
  </section>

  <section aria-labelledby="near-title">
    <div class="section-head reveal">
      <div>
        <div class="section-label">Keep exploring</div>
        <h2 class="section-title" id="near-title">Nearby areas.</h2>
      </div>
      <a class="arrow" href="/neighborhoods/">See all neighborhoods {ARROW}</a>
    </div>
    <div class="tiles tiles-near">
{near}
    </div>
  </section>

{CONTACT.format(title=f"Thinking about <em>{e(n)}?</em>", text=f"Whether you're buying or selling in {e(n)}, I can help you understand the market, tour homes and find the right fit.")}
  <p class="credits credits-line">{credit(a['photo'])}</p>

</main>

"""
    page += FOOTER
    return page


def main():
    os.makedirs(OUT, exist_ok=True)
    with open(os.path.join(OUT, "index.html"), "w") as f:
        f.write(build_hub())
    for a in AREAS:
        with open(os.path.join(OUT, a["slug"] + ".html"), "w") as f:
            f.write(build_area(a))
    print(f"Built hub + {len(AREAS)} area pages in {OUT}")


if __name__ == "__main__":
    main()
