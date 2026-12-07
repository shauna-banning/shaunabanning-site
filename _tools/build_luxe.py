#!/usr/bin/env python3
"""Luxury waterfront pages (luxe.css). Builds /waterfront/ and /dana-shores/.
Usage: python3 _tools/build_luxe.py
Content lives in this file. Photos in assets/img/luxe/ are AI mood images
(Higgsfield, Dec 2026): swap in Shauna's own photos when she has them."""
import json, os, re, html
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
E = html.escape
GA = re.search(r'GA = """(.*?)"""', open(os.path.join(ROOT, "_tools", "build_communities.py")).read(), re.S).group(1)
PHONE, PHONE_T, EMAIL = "(813) 798-9610", "+18137989610", "shaunasellstampa@gmail.com"

def head(title, desc, url, img, ld):
    return f"""<!doctype html>
<html lang="en">
<head>
{GA}<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{E(title)}</title>
<meta name="description" content="{E(desc)}">
<link rel="canonical" href="{url}">
<meta property="og:type" content="article">
<meta property="og:title" content="{E(title)}">
<meta property="og:description" content="{E(desc)}">
<meta property="og:url" content="{url}">
<meta property="og:image" content="https://shaunabanning.com/assets/img/luxe/{img}">
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Cormorant+Garamond:ital,wght@0,300;0,400;1,300;1,400&family=DM+Sans:wght@300;400;500&display=swap" rel="stylesheet">
<link rel="stylesheet" href="../assets/css/luxe.css?v=1">
<script type="application/ld+json">
{json.dumps({"@context": "https://schema.org", "@graph": ld}, ensure_ascii=False)}
</script>
</head>
<body>
"""

def nav(slug, links):
    items = "\n".join(f'    <li class="hide-sm"><a href="{h}">{E(t)}</a></li>' for t, h in links)
    return f"""<nav class="lx-nav"><div class="lx-wrap">
  <a class="lx-mark" href="../"><strong>Shauna Banning</strong><span>Tampa Bay Real Estate · Coldwell Banker Realty</span></a>
  <ul>
{items}
    <li><a class="lx-btn lx-btn-light" href="../home-value/?source={slug}">Home Value</a></li>
  </ul>
</div></nav>
"""

def hero(img, alt, label, h1, p, btns):
    b = "\n".join(f'      <a class="lx-btn {c}" href="{h}">{E(t)}</a>' for t, h, c in btns)
    return f"""<header class="lx-hero">
  <img src="../assets/img/luxe/{img}" alt="{E(alt)}">
  <div class="lx-inner">
    <span class="lx-label">{label}</span>
    <h1>{h1}</h1>
    <hr class="lx-rule" style="margin:34px auto">
    <p>{p}</p>
    <div class="lx-btns">
{b}
    </div>
  </div>
  <span class="lx-scroll">Scroll</span>
</header>
"""

def numlist(items):
    return '<ol class="lx-list">\n' + "\n".join(f'      <li><div><h3>{E(h)}</h3><p>{p}</p></div></li>' for h, p in items) + "\n    </ol>"

def faq_html(faq):
    return "\n".join(f"      <details><summary>{E(q)}</summary><p>{a}</p></details>" for q, a in faq)

def faq_ld(faq):
    return {"@type": "FAQPage", "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": re.sub("<[^>]+>", "", a)}} for q, a in faq]}

def crumbs_ld(name, url):
    return {"@type": "BreadcrumbList", "itemListElement": [{"@type": "ListItem", "position": 1, "name": "Home", "item": "https://shaunabanning.com/"}, {"@type": "ListItem", "position": 2, "name": name, "item": url}]}

def about(slug, text):
    return f"""<section class="lx-sec">
  <div class="lx-wrap lx-about">
    <img src="../assets/img/shauna-banning-realtor.jpg" alt="Shauna Banning, Realtor with Coldwell Banker Realty" loading="lazy">
    <div>
      <span class="lx-label">Your Agent on the Water</span>
      <h2>Hi, I'm Shauna.</h2>
      <hr class="lx-rule">
      <p class="lx-lead">{text}</p>
      <ul class="lx-contact">
        <li><span>Call or text</span><a href="tel:{PHONE_T}">{PHONE}</a></li>
        <li><span>Email</span><a href="mailto:{EMAIL}">{EMAIL}</a></li>
        <li><span>Brokerage</span>Coldwell Banker Realty</li>
      </ul>
      <div class="lx-btns">
        <a class="lx-btn lx-btn-solid" href="sms:{PHONE_T}">Text Me</a>
        <a class="lx-btn lx-btn-dark" href="../home-value/?source={slug}">Value My Home</a>
      </div>
    </div>
  </div>
</section>
"""

# Two-row footer: row 1 = brand + contact + CTA, row 2 = the site directory (room to grow).
FOOT_DIR = [
 ("Tampa Suburbs", [("Brandon", "brandon"), ("Valrico", "valrico"), ("Riverview", "riverview"), ("FishHawk", "fishhawk-ranch")]),
 ("Neighborhoods", [("South Fork", "south-fork"), ("Triple Creek", "triple-creek"), ("River Hills", "river-hills"), ("Waterset", "waterset")]),
 ("Waterfront", [("Tampa Bay Waterfront", "waterfront"), ("Dana Shores", "dana-shores"), ("MiraBay", "mirabay")]),
 ("Military", [("Where to Live Near MacDill", "where-to-live-near-macdill"), ("MacDill BAH Calculator", "macdill-bah-calculator")]),
 ("Resources", [("Home Value Report", "home-value"), ("Privacy Policy", "privacy")]),
]
def footer(slug):
    cols = "\n".join(f'    <div><h4>{E(h)}</h4><ul>' + "".join(f'<li><a href="../{s}/">{E(t)}</a></li>' for t, s in links) + '</ul></div>' for h, links in FOOT_DIR)
    return f"""<footer class="lx-foot">
  <div class="lx-wrap">
    <div class="lx-foot-top">
      <div>
        <a class="lx-mark" href="../"><strong>Shauna Banning</strong><span>Tampa Bay Real Estate</span></a>
        <p>REALTOR® with Coldwell Banker Realty, 213 W Bloomingdale Ave, Brandon, FL 33511.</p>
      </div>
      <div><a href="tel:{PHONE_T}">{PHONE}</a><br><a href="mailto:{EMAIL}">{EMAIL}</a></div>
      <a class="lx-btn lx-btn-light" href="sms:{PHONE_T}">Text Shauna</a>
    </div>
    <div class="lx-foot-dir">
{cols}
    </div>
    <div class="lx-legal">© 2026 Shauna Banning. Coldwell Banker Realty. Equal Housing Opportunity. Information is deemed reliable but not guaranteed. Flood zones, insurance costs, dock rules, boundaries and bridge clearances change, so verify them for your specific address. Nothing here is legal, tax or insurance advice. Photos are illustrative.</div>
  </div>
</footer>
</body>
</html>
"""

def band(img, alt, label, h2, p, btn, href):
    return f"""<section class="lx-band">
  <img src="../assets/img/luxe/{img}" alt="{E(alt)}" loading="lazy">
  <div class="lx-narrow">
    <span class="lx-label" style="color:var(--caramel-lt)">{label}</span>
    <h2>{h2}</h2>
    <p>{p}</p>
    <a class="lx-btn lx-btn-light" href="{href}">{E(btn)}</a>
  </div>
</section>
"""

BUY_CHECKS = [
 ("Get the elevation certificate", "Flood insurance is priced on how high the home sits, not just the zone. Two homes side by side can carry very different premiums."),
 ("Ask about Helene and Milton", "Both storms hit Tampa Bay in 2024. Ask for the flood claims history (Florida sellers must disclose it) and what was repaired."),
 ("Inspect the seawall", "Ask its age, its last repair and whether it's cracked or leaning. Hire a marine contractor for a separate inspection."),
 ("Check bridges and depth", "Measure fixed-bridge clearance and water depth at low tide against your boat before you fall for the house."),
 ("Know the 50% rule", "In a flood zone, remodeling or repairing an older home for more than half its value can require bringing it up to current flood code. Ask the city or county first."),
 ("Get insurance quotes first", "Flood, wind and homeowners quotes can change your whole monthly budget. Get them before you write an offer."),
]

DOCK_DINE = [
 ("Hula Bay Club & Duke's", "On Old Tampa Bay at W Tyson Ave, by the Gandy Bridge. Floating docks for diners, with the Port 32 marina next door."),
 ("Salt Shack on the Bay", "A few doors down on W Tyson Ave, reachable by land or by boat."),
 ("Ulele & Armature Works", "On the Hillsborough River, a short walk from the city's Heights public docks (hourly, first come, first served)."),
 ("Columbia Cafe", "At the Tampa Convention Center's public docks on the Garrison Channel. Pay by the hour at the dock."),
 ("Rick's on the River", "On the Hillsborough River with large docks, free while you dine."),
 ("Rocky Point: coming soon", "The former Bahama Breeze at Rocky Point is being converted to a Yard House. The old restaurant had free diner docks, so watch whether they reopen."),
]

# ======================= /waterfront/ =======================
def waterfront():
    slug, url = "waterfront", "https://shaunabanning.com/waterfront/"
    types = [
     ("Bayfront", "Open water and the biggest sunsets. These lots usually cost the most, and they take the most wind and wave in a storm."),
     ("Canal", "Calm water, a private dock out back and a short run to the bay. Width, depth at low tide and fixed bridges decide what boat you can keep."),
     ("Riverfront", "The Hillsborough and Alafia Rivers: shady, tree-lined water for kayaks and smaller boats."),
     ("Lakefront", "Freshwater lakes in Carrollwood, Lutz and Odessa. No salt, no tides and usually lower flood risk, though not every lake allows motors."),
    ]
    groups = [
     ("South Tampa", [
      ("Davis Islands", "1,358", "Bay · boat basin", "Island living minutes from downtown, near the Davis Island Yacht Club.", ""),
      ("Culbreath Isles", "177", "Canals", "Canal homes off Old Tampa Bay, close to Westshore and the airport.", ""),
      ("Sunset Park", "640", "Bay · canals", "Some of the largest bayfront homes in Tampa, plus quiet interior streets.", ""),
      ("Beach Park", "812", "Bay · canals", "Bayfront and canal homes beside Westshore, with dry-lot streets too.", "")]),
     ("Northwest Tampa", [
      ("Dana Shores", "271", "Canals", "Five finger canals into Old Tampa Bay. No HOA, no CDD, one stoplight to the airport.", "dana-shores"),
      ("Bay Crest Park", "892", "Canals · interior", "Established neighborhood near Old Tampa Bay, with water and non-water homes.", ""),
      ("Villages of Bayport", "283", "Canals", "Newer homes on canals off Old Tampa Bay.", "")]),
     ("Apollo Beach & the South Shore", [
      ("Apollo Beach", "1,836", "Canals · bay", "About 55 canals lead to Tampa Bay and the Gulf. The original canal town of the South Shore.", ""),
      ("MiraBay", "1,094", "Canals · bay", "Newer canal community with a resort-style clubhouse. CDD on the tax bill.", "mirabay"),
      ("Symphony Isles", "267", "Deep-water canals", "Guard-gated, with a private beach. Listings note no fixed bridges to the bay.", ""),
      ("Andalucia", "91", "Canals · marina", "Gated canal community with its own marina and yacht club.", ""),
      ("Bimini Bay", "155", "Canals", "Gated community of Key West-style waterfront homes.", "")]),
    ]
    faq = [
     ("What are the best waterfront neighborhoods in Tampa?", "It depends on how you use the water. For boating near downtown, look at Davis Islands, Culbreath Isles, Sunset Park and Beach Park in South Tampa. For canals with no HOA near the airport, look at Dana Shores. For newer homes and gated canal communities, look at Apollo Beach: Symphony Isles, Andalucia, Bimini Bay and MiraBay."),
     ("How do I know if a Tampa waterfront home has boat access to the bay?", "Check three things for the exact address: the canal route to open water, the clearance of any fixed bridges on that route, and the water depth at low tide. Listing photos won't tell you, so ask before you make an offer."),
     ("Where can I boat to dinner in Tampa?", "On Old Tampa Bay, Hula Bay Club, Duke's and Salt Shack on the Bay sit near the Gandy Bridge. On the Hillsborough River and downtown, Ulele, Armature Works, Rick's on the River and Columbia Cafe have docks nearby. Dock rules and fees change, so call ahead."),
     ("Do I need flood insurance for a waterfront home in Tampa?", "If the home is in a FEMA high-risk zone (AE or VE) and you have a mortgage, your lender will require it. Most canal and bayfront homes are in those zones. Even when it isn't required, get a quote."),
     ("What is an elevation certificate?", "A surveyor's form showing how high the home's lowest floor sits compared with the expected flood level. It's one of the biggest factors in your flood premium, so ask the seller for it early."),
     ("Is there waterfront near Riverview, Brandon and Valrico?", "Yes. Apollo Beach is just south of Riverview with saltwater canals to Tampa Bay, and parts of Riverview sit along the Alafia River. Both are a short drive from Brandon, Valrico and FishHawk."),
    ]
    rows = []
    for g, items in groups:
        r = []
        for n, h, w, note, link in items:
            tag, end = (f'<a class="lx-row" href="../{link}/">', '</a>') if link else ('<div class="lx-row">', '</div>')
            guide = '<span class="guide">Read the guide</span>' if link else ""
            r.append(f'{tag}<div><h3>{E(n)}</h3>{guide}</div><div><span class="k">Homes</span><span class="v">{h}</span></div><div><span class="k">Water</span><span class="v">{E(w)}</span></div><p>{E(note)}</p><span class="arr">{"→" if link else ""}</span>{end}')
        rows.append(f'    <div class="lx-group"><span class="lx-label">{E(g)}</span>\n      ' + "\n      ".join(r) + "\n    </div>")
    ld = [crumbs_ld("Tampa Bay Waterfront", url),
          {"@type": "ItemList", "name": "Tampa Bay waterfront neighborhoods", "itemListElement": [{"@type": "ListItem", "position": i + 1, "name": n} for i, n in enumerate(x[0] for _, it in groups for x in it)]},
          faq_ld(faq)]
    quad = "\n".join(f'      <div><span class="lx-label"><b>0{i+1}</b></span><h3>{E(h)}</h3><p>{E(p)}</p></div>' for i, (h, p) in enumerate(types))
    return (head("Tampa Waterfront Homes: Canal, Bay & River Neighborhoods | Shauna Banning",
                 "A local's guide to Tampa Bay waterfront homes: canal, bayfront and river neighborhoods from South Tampa to Apollo Beach, where to boat to dinner, and what to check on flood zones, seawalls and insurance.",
                 url, "dock-and-dine-dusk.jpg", ld)
     + nav(slug, [("Neighborhoods", "#neighborhoods"), ("Dock & Dine", "#dock-and-dine"), ("Before You Buy", "#before-you-buy"), ("FAQ", "#faq")])
     + hero("dock-and-dine-dusk.jpg", "A boat tied at a waterfront restaurant dock on Tampa Bay at dusk", "Tampa Bay · The Waterfront Collection",
            "Life on the <em>Water</em>", "Canals, open bay and rivers, from South Tampa to Apollo Beach. Where the water is, how each neighborhood lives, and what to know before you buy on it.",
            [("Explore Neighborhoods", "#neighborhoods", "lx-btn-light"), ("Value My Waterfront Home", f"../home-value/?source={slug}", "lx-btn-light")])
     + f"""
<section class="lx-sec tight">
  <div class="lx-narrow">
    <p class="lx-statement">On the water, the view is only half the story. The other half is the canal, the bridge, the seawall and the flood line, <em>and that's where I start.</em></p>
  </div>
</section>

<section class="lx-sec lx-sand">
  <div class="lx-wrap">
    <span class="lx-label"><b>01</b>Start Here</span>
    <h2>Four Kinds of Waterfront</h2>
    <p class="lx-lead" style="margin-top:24px">"Waterfront" can mean a dock on the bay or a view of a pond. Decide how you'll use the water, and the list gets short fast.</p>
    <div class="lx-quad">
{quad}
    </div>
  </div>
</section>

<section id="neighborhoods" class="lx-sec">
  <div class="lx-wrap">
    <span class="lx-label"><b>02</b>Where the Water Is</span>
    <h2>The Neighborhoods</h2>
    <p class="lx-lead" style="margin-top:24px">Twelve neighborhoods with saltwater canals or bay frontage, from South Tampa to the South Shore.</p>
{chr(10).join(rows)}
    <p class="lx-fine">Homes = single-family homes in subdivisions with that name in Hillsborough County parcel records (December 2026). Not every home is on the water. Ask me for the waterfront count and recent sales in any neighborhood.</p>
  </div>
</section>

<section id="dock-and-dine" class="lx-split lx-dark">
  <div class="lx-img"><img src="../assets/img/luxe/private-dock-morning.jpg" alt="Two lounge chairs on a private dock over a calm canal" loading="lazy"></div>
  <div class="lx-txt">
    <span class="lx-label"><b>03</b>Dock &amp; Dine</span>
    <h2>Where to Boat to Dinner</h2>
    <hr class="lx-rule">
    {numlist(DOCK_DINE)}
    <p class="lx-fine" style="color:rgba(255,255,255,.55)">Dock rules, fees and hours change. Call ahead, and check bridge clearances and tides for your boat.</p>
  </div>
</section>

<section id="before-you-buy" class="lx-sec lx-sand">
  <div class="lx-wrap">
    <span class="lx-label"><b>04</b>Before You Buy on the Water</span>
    <h2>Six Things to Check First</h2>
    <p class="lx-lead" style="margin:24px 0 50px">On the water, the house is only half the purchase. The other half is flood risk, insurance and the seawall.</p>
    <div class="lx-2col">
      {numlist(BUY_CHECKS[:3])}
      <div style="counter-reset:lx 3">{numlist(BUY_CHECKS[3:]).replace('class="lx-list"', 'class="lx-list" style="counter-reset:lx 3"')}</div>
    </div>
    <p class="lx-fine">Look up any address on the <a href="https://msc.fema.gov/portal/search" rel="noopener">FEMA Flood Map Service Center</a> and find your evacuation zone with <a href="https://www.hillsboroughcounty.org/en/residents/public-safety/emergency-management" rel="noopener">Hillsborough County Emergency Management</a>.</p>
  </div>
</section>
"""
     + band("canal-home-golden-hour.jpg", "A modern waterfront home with a covered boat lift at golden hour", "Selling on the Water",
            "What's Your Waterfront Home Worth?", "Waterfront homes don't price like the house on a dry lot next door. The dock, lift, seawall, canal width and sunset side all count. Get a report built on real waterfront comps.",
            "Get My Free Report", f"../home-value/?source={slug}-band")
     + f"""
<section id="faq" class="lx-sec">
  <div class="lx-narrow">
    <span class="lx-label"><b>05</b>Waterfront FAQ</span>
    <h2 style="margin-bottom:50px">Common Questions</h2>
    <div class="lx-faq">
{faq_html(faq)}
    </div>
  </div>
</section>
"""
     + '<div class="lx-sand">' + about(slug, "I'm a Realtor with Coldwell Banker Realty, and waterfront homes are my favorite to talk about. Before you tour, I'll pull the flood zone, the elevation certificate and the canal route for the home you're looking at, so you know what you're getting before you fall for the view.") + '</div>'
     + footer(slug))

# ======================= /dana-shores/ =======================
def dana():
    slug, url = "dana-shores", "https://shaunabanning.com/dana-shores/"
    life = [
     ("Boat to dinner", "Head out the canals into Old Tampa Bay and down to Hula Bay Club, Duke's and Salt Shack on the Bay by the Gandy Bridge. <a href=\"#dock-and-dine\">See the full list</a>."),
     ("Kayak to Weedon Island", "Paddle out past the mangroves. Dolphins and manatees often swim up the canals."),
     ("The Holiday Boat Parade", "The Rocky Point Holiday Boat Parade is organized by Dana Shores neighbors, with dock and yard decorating contests every December."),
     ("A real civic association", "Voluntary since 1976, with Neighborhood Watch and the monthly <em>Shore Lines</em> newsletter."),
     ("Rocky Point Golf Course", "Established in 1911 and right across the street. Home of the Upper Tampa Bay Golf Tournament."),
     ("One stoplight to everything", "Tampa International Airport, Westshore and the Courtney Campbell Causeway and Trail are minutes away. Rocky Point's waterfront restaurants are a short drive."),
    ]
    costs = [
     ("HOA / CDD", "None", "No HOA and no CDD. The civic association is voluntary, with $100 suggested yearly dues."),
     ("Property tax", "~1.9–2.1% of price / yr", "City of Tampa rate. Your bill resets after you buy, so file for homestead by March 1 to cap future increases."),
     ("Flood insurance", "Required with a mortgage", "Most of the neighborhood is in FEMA zone AE. The premium depends on the home's elevation, so ask for the elevation certificate."),
     ("Homeowners / wind", "Higher near water", "Coastal homes quote higher. A wind mitigation inspection can lower the wind premium."),
     ("Seawall & dock", "Plan for it", "Ask the age of the seawall and dock and when they were last repaired. A seawall is one of the priciest repairs on a waterfront home."),
    ]
    checks = [
     ("Elevation matters more than age", "A rebuilt or raised home can carry a very different flood premium than an original 1960s ranch next door. Ask for the elevation certificate on every home."),
     ("Ask about the 2024 storms", "Helene and Milton hit Tampa Bay in 2024. Ask for the flood claims history (Florida sellers must disclose it) and what was repaired."),
     ("Know the 50% rule", "If an older home in a flood zone is remodeled or repaired for more than half its value, it may have to meet current flood code. Check with the city before a big renovation."),
     ("Not all canals are equal", "Width, depth at low tide and which way the canal faces all matter. The wide, west-facing canals get the sunsets."),
     ("Check the dock and lift", "Ask the lift capacity, the dock's age and whether the permits are on file with the city."),
     ("Get insurance quotes first", "On the water, insurance can change your whole budget. Get flood and homeowners quotes before you write an offer."),
    ]
    faq = [
     ("Does Dana Shores have an HOA?", "No. There is no HOA and no CDD. The Dana Shores Civic Association is voluntary, with $100 suggested yearly dues."),
     ("How many homes are in Dana Shores?", "Hillsborough County parcel records show 271 single-family homes in the Dana Shores subdivision. The first homes were built in 1957."),
     ("Is Dana Shores in a flood zone?", "Yes, most of it. FEMA maps put most of the neighborhood in zone AE, with a base flood elevation of about 12 to 13 feet. Check the exact address and the home's elevation certificate, and get a flood quote before you make an offer."),
     ("Where can you boat to dinner from Dana Shores?", "Out the canals into Old Tampa Bay and south to Hula Bay Club, Duke's and Salt Shack on the Bay near the Gandy Bridge. The former Bahama Breeze at Rocky Point is becoming a Yard House. For a longer day, cruise around to the Hillsborough River for Ulele, Armature Works and Rick's on the River. Call ahead, since dock rules change."),
     ("Where is Dana Shores?", "In the Rocky Point / Town 'n' Country area of Tampa (ZIP 33634), between Old Tampa Bay and Rocky Point Golf Course, minutes from Tampa International Airport and Westshore."),
     ("What other waterfront neighborhoods are near Dana Shores?", "Bay Crest Park and the Villages of Bayport are nearby, and South Tampa has Culbreath Isles, Sunset Park and Beach Park. See my <a href=\"../waterfront/\">Tampa Bay Waterfront guide</a> for the full list."),
    ]
    ld = [crumbs_ld("Dana Shores", url),
          {"@type": "Place", "name": "Dana Shores", "address": {"@type": "PostalAddress", "addressLocality": "Tampa", "addressRegion": "FL", "postalCode": "33634"}, "geo": {"@type": "GeoCoordinates", "latitude": 27.9713, "longitude": -82.5544}},
          faq_ld(faq)]
    cost_rows = "\n".join(f"        <tr><td>{E(a)}</td><td>{E(b)}</td><td>{E(c)}</td></tr>" for a, b, c in costs)
    return (head("Dana Shores Tampa: Waterfront Homes on Old Tampa Bay | Shauna Banning",
                 "A local's guide to Dana Shores in Tampa: 271 homes on five finger canals off Old Tampa Bay, no HOA or CDD, where to boat to dinner, flood zones, seawalls and insurance, and a monthly market report.",
                 url, "canal-home-golden-hour.jpg", ld)
     + nav(slug, [("The Water", "#life"), ("Dock & Dine", "#dock-and-dine"), ("Market", "#market"), ("FAQ", "#faq")])
     + hero("canal-home-golden-hour.jpg", "A waterfront home with a covered boat lift on a calm canal at golden hour", "Dana Shores · Rocky Point · Tampa",
            "Dana <em>Shores</em>", "Five finger canals, private docks and Old Tampa Bay out back. No HOA, no CDD and one stoplight to the airport.",
            [("Explore the Neighborhood", "#life", "lx-btn-light"), ("Value My Dana Shores Home", f"../home-value/?source={slug}", "lx-btn-light")])
     + f"""
<section class="lx-sec tight">
  <div class="lx-narrow">
    <p class="lx-statement">Tucked between Old Tampa Bay and Rocky Point Golf Course, Dana Shores has been one of <em>Tampa's quietest waterfront neighborhoods</em> since 1957.</p>
  </div>
</section>

<section class="lx-sec tight" style="padding-top:0">
  <div class="lx-wrap">
    <div class="lx-stats">
      <div><b>271</b><span>Single-family homes</span></div>
      <div><b>1957</b><span>First homes built</span></div>
      <div><b>5</b><span>Finger canals</span></div>
      <div><b>$0</b><span>HOA or CDD fees</span></div>
    </div>
  </div>
</section>

<section id="life" class="lx-split">
  <div class="lx-img"><img src="../assets/img/luxe/kayak-mangroves.jpg" alt="A kayak in a mangrove tunnel at sunrise" loading="lazy"></div>
  <div class="lx-txt">
    <span class="lx-label"><b>01</b>Living Here</span>
    <h2>Life on the Canals</h2>
    <hr class="lx-rule">
    {numlist(life)}
  </div>
</section>

<section id="dock-and-dine" class="lx-split flip lx-dark">
  <div class="lx-img"><img src="../assets/img/luxe/dock-and-dine-dusk.jpg" alt="A boat tied at a waterfront restaurant dock at dusk" loading="lazy"></div>
  <div class="lx-txt">
    <span class="lx-label"><b>02</b>Dock &amp; Dine</span>
    <h2>Where to Boat to Dinner</h2>
    <hr class="lx-rule">
    {numlist(DOCK_DINE)}
    <p class="lx-fine" style="color:rgba(255,255,255,.55)">Dock rules, fees and hours change. Call ahead, and check bridge clearances and tides for your boat. By car, Rocky Point's waterfront restaurants are minutes away.</p>
  </div>
</section>

<section id="market" class="lx-sec">
  <div class="lx-narrow lx-center">
    <span class="lx-label"><b>03</b>The Dana Shores Report</span>
    <h2>The Market, Every Month</h2>
    <hr class="lx-rule">
    <p class="lx-lead" style="margin:0 auto 40px">What sold, what it sold for and what it means for your home's value, from Stellar MLS. The first edition lands January 15.</p>
    <div class="lx-btns" style="justify-content:center">
      <a class="lx-btn lx-btn-solid" href="sms:{PHONE_T}?&body=Hi%20Shauna!%20Please%20send%20me%20the%20Dana%20Shores%20Report.">Text Me "Report"</a>
      <a class="lx-btn lx-btn-dark" href="../home-value/?source={slug}-market">Value My Home</a>
    </div>
  </div>
</section>

<section class="lx-sec lx-sand">
  <div class="lx-wrap">
    <span class="lx-label"><b>04</b>What It Really Costs</span>
    <h2>Beyond the Mortgage</h2>
    <table class="lx-table">
      <thead><tr><th>Cost</th><th>Rough range</th><th>What to know</th></tr></thead>
      <tbody>
{cost_rows}
      </tbody>
    </table>
    <p class="lx-fine">Dana Shores is in Hillsborough County Public Schools. Zoning depends on the exact address, so confirm with the <a href="https://www.hillsboroughschools.org/" rel="noopener">district</a>. File for homestead with the <a href="https://hcpafl.org/E-Filing/Homestead-E-File" rel="noopener">Hillsborough County Property Appraiser</a>.</p>
  </div>
</section>

<section class="lx-sec">
  <div class="lx-wrap">
    <span class="lx-label"><b>05</b>The Stuff Nobody Tells You</span>
    <h2>Before You Buy in Dana Shores</h2>
    <div class="lx-2col" style="margin-top:50px">
      {numlist(checks[:3])}
      {numlist(checks[3:]).replace('class="lx-list"', 'class="lx-list" style="counter-reset:lx 3"')}
    </div>
  </div>
</section>
"""
     + band("private-dock-morning.jpg", "Lounge chairs on a private dock over calm water", "Selling in Dana Shores",
            "What's Your Dana Shores Home Worth?", "Canal width, the sunset side, the dock and lift, and how high the home sits all change the price. Get a report built on real Dana Shores comps, not a bot estimate.",
            "Get My Free Report", f"../home-value/?source={slug}-band")
     + f"""
<section id="faq" class="lx-sec">
  <div class="lx-narrow">
    <span class="lx-label"><b>06</b>Dana Shores FAQ</span>
    <h2 style="margin-bottom:50px">Common Questions</h2>
    <div class="lx-faq">
{faq_html(faq)}
    </div>
  </div>
</section>
"""
     + '<div class="lx-sand">' + about(slug, "I'm a Realtor with Coldwell Banker Realty, and Dana Shores is one of my favorite neighborhoods in Tampa. Before you tour, I'll pull the flood zone, the elevation certificate and the canal for the home you're looking at, so you know what you're getting before you fall for the view.") + '</div>'
     + footer(slug))

for slug, fn in [("waterfront", waterfront), ("dana-shores", dana)]:
    os.makedirs(os.path.join(ROOT, slug), exist_ok=True)
    open(os.path.join(ROOT, slug, "index.html"), "w").write(fn())
    print("built", slug)
