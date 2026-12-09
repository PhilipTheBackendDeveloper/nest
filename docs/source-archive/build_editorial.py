"""Generate Nest's static HTML pages from verified copy and data/catalogue.json.

Run from the repository root: python3 scripts/build.py
The purchased Kave source is preserved in docs/source-archive/kave-html-source.zip.
"""

from __future__ import annotations

import html
import json
from pathlib import Path
from urllib.parse import quote

ROOT = Path(__file__).resolve().parents[1]
CATALOGUE = json.loads((ROOT / "data/catalogue.json").read_text())
SITE = "https://nestfurnituregh.com"
PHONE = "+233244650468"
EMAIL = "info@nestfurnituregh.com"
ADDRESS = "Seraphim Surgicals Building, No. 33 Dadeban Road, North Industrial Area, Accra, Ghana"
INSTAGRAM = "https://www.instagram.com/nestfurniture.gh/"


def esc(value: object) -> str:
    return html.escape(str(value), quote=True)


def card(item: dict, prefix: str = "") -> str:
    url = f"{prefix}pieces/{item['id']}.html"
    return f'''<article class="piece-card" data-category="{esc(item['category'])}" data-search="{esc((item['title'] + ' ' + item['category'] + ' ' + item['description']).lower())}" data-title="{esc(item['title'].lower())}">
      <a class="piece-card__image" href="{url}" aria-label="View {esc(item['title'])}"><img src="{prefix}{esc(item['imageUrl'])}" alt="{esc(item['description'])}" loading="lazy" width="720" height="780"></a>
      <div class="piece-card__meta"><span>{esc(item['category'])}</span><span>Gallery piece</span></div>
      <h3><a href="{url}">{esc(item['title'])}</a></h3>
      <div class="piece-card__bottom"><span>Request current price</span><a href="{url}" aria-label="Explore {esc(item['title'])}">Explore piece <span aria-hidden="true">↗</span></a></div>
    </article>'''


def nav(prefix: str, active: str) -> str:
    items = [("Home", "index.html"), ("Collections", "collections.html"), ("About Nest", "about.html"), ("Our services", "services.html"), ("Visit & contact", "contact.html")]
    links = "".join(f'<a href="{prefix}{file}"' + (' aria-current="page"' if active == file else '') + f'>{label}</a>' for label, file in items)
    return f'''<a class="skip-link" href="#main">Skip to content</a>
    <div class="announcement"><span>Accra showroom · No. 33 Dadeban Road, North Industrial Area</span><a href="tel:{PHONE}">Call 024 465 0468 <span aria-hidden="true">↗</span></a></div>
    <header class="site-header" id="top">
      <div class="site-header__inner wrap">
        <a class="brand" href="{prefix}index.html" aria-label="Nest Furniture — home"><img src="{prefix}assets/nest/nest-logo.png" alt="Nest Furniture" width="160" height="92"></a>
        <nav class="desktop-nav" aria-label="Main navigation">{links}</nav>
        <div class="header-actions"><a class="header-search" href="{prefix}collections.html" aria-label="Search the collection"><svg viewBox="0 0 24 24" aria-hidden="true"><circle cx="10.8" cy="10.8" r="7.2"/><path d="m16 16 5 5"/></svg></a><a class="button button--gold header-enquire" href="{prefix}contact.html#enquire">Make an enquiry <span aria-hidden="true">↗</span></a><button class="menu-toggle" type="button" aria-controls="mobile-nav" aria-expanded="false" aria-label="Open menu"><span></span><span></span></button></div>
      </div>
      <nav class="mobile-nav" id="mobile-nav" aria-label="Mobile navigation" hidden>{links}<a href="{INSTAGRAM}" target="_blank" rel="noopener noreferrer">Instagram ↗</a></nav>
    </header>'''


def footer(prefix: str) -> str:
    return f'''<footer class="site-footer"><div class="wrap footer-grid">
      <div><img class="footer-logo" src="{prefix}assets/nest/nest-logo.png" alt="Nest Furniture" width="175" height="102"><p>Furniture made to leave an impression. Discover classic and antique-inspired pieces at our Accra showroom.</p></div>
      <div><h2>Explore</h2><a href="{prefix}collections.html">Collections</a><a href="{prefix}services.html">Custom furniture</a><a href="{prefix}services.html#restoration">Furniture upgrading</a><a href="{prefix}about.html">Our story</a></div>
      <div><h2>Visit</h2><address>{ADDRESS}</address><a href="https://www.google.com/maps/search/?api=1&amp;query={quote(ADDRESS)}" target="_blank" rel="noopener noreferrer">Get directions ↗</a><p>Monday–Saturday · 8:00 am–5:30 pm<br><small>Hours shown on Nest's current website; please confirm before travel.</small></p></div>
      <div><h2>Connect</h2><a href="tel:{PHONE}">024 465 0468</a><a href="mailto:{EMAIL}">{EMAIL}</a><a href="{INSTAGRAM}" target="_blank" rel="noopener noreferrer">Instagram ↗</a></div>
    </div><div class="footer-bottom wrap"><span>© 2026 Nest Furniture Company Ltd.</span><span>Designed for the pieces that make a room.</span><a href="#top">Back to top ↑</a></div></footer>'''


def page(filename: str, title: str, description: str, body: str, *, image: str = "assets/nest/nest-ornate-sofa-showroom.webp", prefix: str = "", noindex: bool = False, page_type: str = "WebPage") -> str:
    canonical = f"{SITE}/{filename}" if filename != "index.html" else SITE + "/"
    schema = {"@context": "https://schema.org", "@type": page_type, "name": title, "url": canonical, "description": description, "isPartOf": {"@type": "WebSite", "name": "Nest Furniture Ghana", "url": SITE}}
    if filename == "index.html":
        schema = {"@context": "https://schema.org", "@type": "FurnitureStore", "name": "Nest Furniture Company Ltd", "url": SITE, "image": SITE + "/" + image, "telephone": PHONE, "email": EMAIL, "address": {"@type": "PostalAddress", "streetAddress": "Seraphim Surgicals Building, No. 33 Dadeban Road, North Industrial Area", "addressLocality": "Accra", "addressCountry": "GH"}, "sameAs": [INSTAGRAM]}
    return f'''<!doctype html>
<html lang="en-GH"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{esc(title)}</title><meta name="description" content="{esc(description)}">
<link rel="canonical" href="{esc(canonical)}">{'<meta name="robots" content="noindex,follow">' if noindex else ''}
<meta property="og:type" content="website"><meta property="og:site_name" content="Nest Furniture Ghana"><meta property="og:title" content="{esc(title)}"><meta property="og:description" content="{esc(description)}"><meta property="og:url" content="{esc(canonical)}"><meta property="og:image" content="{SITE}/{esc(image)}">
<meta name="theme-color" content="#16120f"><link rel="icon" href="{prefix}assets/nest/nest-logo.png" type="image/png">
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin><link href="https://fonts.googleapis.com/css2?family=Cormorant+Garamond:wght@400;500;600;700&amp;family=DM+Sans:wght@400;500;600;700&amp;display=swap" rel="stylesheet">
<link rel="stylesheet" href="{prefix}assets/css/nest.css"><script type="application/ld+json">{json.dumps(schema, ensure_ascii=False)}</script></head>
<body data-page="{esc(filename)}">{nav(prefix, filename)}<main id="main">{body}</main>{footer(prefix)}<script defer src="{prefix}assets/js/nest.js"></script></body></html>
'''


def write(name: str, content: str) -> None:
    path = ROOT / name
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(content)


categories = [
    ("Living room", "piece-07.webp", "Sofas and carved suites"),
    ("Accent chairs", "piece-08.webp", "Chairs with presence"),
    ("Bedroom", "piece-18.webp", "Statement bedroom furniture"),
    ("Consoles & mirrors", "nest-gold-console-mirror.webp", "Decorative focal points"),
]
category_tiles = "".join(f'''<a class="category-tile" href="collections.html?category={quote(name)}"><img src="assets/nest/{img}" alt="{esc(sub)} from the Nest Furniture gallery" loading="lazy" width="600" height="760"><span class="category-tile__shade"></span><span class="category-tile__content"><small>Explore collection</small><strong>{esc(name)}</strong><em>{esc(sub)} ↗</em></span></a>''' for name, img, sub in categories)
featured = "".join(card(item) for item in [CATALOGUE[i] for i in (0, 1, 3, 4, 12, 16)])

home = f'''<section class="hero"><img class="hero__image" src="assets/nest/nest-ornate-sofa-showroom.webp" alt="Green carved sofa suite in the Nest Furniture showroom" width="1600" height="1200" fetchpriority="high"><div class="hero__veil"></div><div class="wrap hero__content"><p class="eyebrow eyebrow--light">Nest Furniture Ghana · Accra</p><h1>The home of<br><em>antique furniture.</em></h1><p>Classic character. Exquisite detail. Furniture that transforms the feeling of a room.</p><div class="hero__actions"><a class="button button--gold" href="collections.html">Explore the collection <span aria-hidden="true">↗</span></a><a class="text-link text-link--light" href="contact.html">Visit our showroom <span aria-hidden="true">↗</span></a></div></div><div class="hero__index">01 / The Nest collection</div></section>
<div class="trust-strip"><div class="wrap"><span>Made for remarkable interiors</span><span>Custom designs</span><span>Accra showroom</span><span>Furniture upgrading</span></div></div>
<section class="section wrap intro-grid"><div><p class="eyebrow">A different kind of statement</p><h2>Rooms with <em>character.</em><br>Pieces with purpose.</h2></div><div><p>Nest Furniture brings classical form and intricate detail to contemporary Ghanaian homes. Discover carved seating, bedroom pieces, dining furniture and decorative focal points through a collection shaped by the showroom itself.</p><a class="text-link" href="about.html">Discover Nest <span aria-hidden="true">↗</span></a></div></section>
<section class="section section--cream"><div class="wrap"><div class="section-head"><div><p class="eyebrow">The collection</p><h2>Find your <em>statement piece.</em></h2></div><a class="text-link" href="collections.html">View all pieces ↗</a></div><div class="category-grid">{category_tiles}</div></div></section>
<section class="section wrap"><div class="section-head"><div><p class="eyebrow">From our gallery</p><h2>A closer <em>look.</em></h2></div><a class="text-link" href="collections.html">Explore the full gallery ↗</a></div><div class="piece-grid featured-grid">{featured}</div></section>
<section class="story-band"><div class="story-band__image"><img src="assets/nest/nest-gold-console-mirror.webp" alt="Ornate gold carved console and mirror from the Nest gallery" loading="lazy" width="933" height="1071"></div><div class="story-band__copy"><p class="eyebrow eyebrow--light">The Nest point of view</p><h2>Every detail<br><em>matters.</em></h2><p>“It is our trademark at Nest Furniture to pay critical attention to detailing, no matter the size of the job.”</p><span>Habib Chammass · Nest Furniture</span><a class="button button--outline" href="services.html">Explore our services ↗</a></div></section>
<section class="section wrap service-preview"><div><p class="eyebrow">Made around you</p><h2>Your vision,<br><em>beautifully considered.</em></h2></div><div><p>Nest says it designs furniture to suit customers’ needs and can help adapt a selection. Share the piece, room or idea you have in mind and start a conversation with the showroom.</p><a class="button button--dark" href="contact.html#enquire">Request a custom piece ↗</a></div></section>
<section class="visit-banner"><div class="wrap"><p class="eyebrow eyebrow--light">Come see it in person</p><h2>The details deserve<br>to be <em>experienced.</em></h2><p>Visit Nest Furniture in North Industrial Area, Accra.</p><a class="button button--gold" href="contact.html">Plan your visit ↗</a></div></section>'''
write("index.html", page("index.html", "Nest Furniture Ghana | The Home of Antique Furniture", "Discover classical, antique-inspired furniture and custom designs at Nest Furniture's Accra showroom. Explore the gallery and enquire about a piece.", home))

filter_options = "".join(f'<label><input type="checkbox" value="{esc(cat)}" name="category"><span>{esc(cat)}</span><span class="filter-count">{sum(x["category"] == cat for x in CATALOGUE)}</span></label>' for cat in sorted({x["category"] for x in CATALOGUE}))
collection = f'''<section class="page-hero page-hero--compact"><div class="wrap"><p class="eyebrow eyebrow--light">The Nest gallery</p><h1>Furniture with <em>presence.</em></h1><p>Explore photographed pieces from Nest's public gallery. Descriptive labels help you browse; exact specifications, availability and prices are confirmed by the showroom.</p></div></section>
<section class="collection-shell wrap" id="catalogue"><aside class="filter-panel" id="filter-panel"><div class="filter-panel__top"><h2>Refine collection</h2><button type="button" class="filter-close" aria-label="Close filters">×</button></div><fieldset><legend>Category</legend>{filter_options}</fieldset><button class="clear-filters" type="button">Clear filters</button></aside>
<div class="collection-main"><form class="catalogue-search" role="search" action="collections.html" method="get"><label for="catalogue-query">Search the collection</label><div><input id="catalogue-query" name="q" type="search" placeholder="Try sofa, chair, bedroom…" autocomplete="off"><button type="submit" aria-label="Search">Search ↗</button></div></form><div class="collection-toolbar"><button class="filter-open" type="button" aria-controls="filter-panel" aria-expanded="false">Filters <span aria-hidden="true">☷</span></button><p id="result-count" aria-live="polite">Showing {len(CATALOGUE)} pieces</p><label>Sort <select id="sort-pieces"><option value="featured">Featured</option><option value="name-asc">Name A–Z</option><option value="name-desc">Name Z–A</option><option value="category">Category</option></select></label></div><div class="active-filters" id="active-filters" aria-live="polite"></div><div class="piece-grid" id="piece-grid">{''.join(card(item) for item in CATALOGUE)}</div><div class="empty-state" id="empty-state" hidden><h2>No pieces found</h2><p>Try a different term or clear the selected categories.</p><button type="button" class="button button--dark clear-filters">Clear filters</button></div><nav class="pagination" id="pagination" aria-label="Catalogue pages"></nav><p class="catalogue-note">All images come from Nest Furniture's public gallery. Descriptive names are for browsing; please enquire for official item details and current prices.</p></div></section>'''
write("collections.html", page("collections.html", "Furniture Collections | Nest Furniture Ghana", "Browse Nest Furniture Ghana's classical furniture gallery, including ornate sofas, accent chairs, bedroom pieces, dining chairs and consoles.", collection))

about = '''<section class="page-hero"><div class="wrap"><p class="eyebrow eyebrow--light">About Nest Furniture</p><h1>Furniture that<br><em>holds a room.</em></h1><p>A story of classical design, carved detail and pieces made for a lasting impression.</p></div></section>
<section class="section wrap editorial-grid"><div><p class="eyebrow">The Nest story</p><h2>A home for<br><em>timeless character.</em></h2></div><div><p>Nest Furniture Company Ltd describes itself as “the home of antique furniture”. Based in Accra, the company presents classical and antique-inspired settees, dining sets, lounge chairs and beds.</p><p>Its public story centres on attention to detail, design flexibility and helping customers shape furniture around their interiors. The showroom gallery reveals the aesthetic: carved forms, rich upholstery, gold-toned accents and coordinated room settings.</p><a class="text-link" href="collections.html">View the gallery ↗</a></div></section>
<section class="about-photo"><img src="assets/nest/piece-11.webp" alt="Carved sofa and chairs photographed at Nest Furniture" loading="lazy" width="1070" height="769"></section>
<section class="section wrap value-grid"><div><span>01</span><h3>Statement design</h3><p>Furniture whose form and finish become part of the room's identity.</p></div><div><span>02</span><h3>Personal choice</h3><p>Nest says it can design to suit customers' needs and adapt selections.</p></div><div><span>03</span><h3>Considered detail</h3><p>The business places detailing at the centre of its public promise.</p></div></section>
<section class="callout wrap"><p class="eyebrow">Experience Nest</p><h2>Come closer to the details.</h2><a class="button button--dark" href="contact.html">Visit the Accra showroom ↗</a></section>'''
write("about.html", page("about.html", "About Nest Furniture | Classic Furniture in Accra", "Learn about Nest Furniture Company Ltd, its classical furniture style, custom design approach and Accra showroom.", about, image="assets/nest/piece-11.webp"))

services = '''<section class="page-hero"><div class="wrap"><p class="eyebrow eyebrow--light">How Nest can help</p><h1>Made for the way<br><em>you live.</em></h1><p>Explore furniture selections, design adaptation and the showroom's service approach.</p></div></section>
<section class="section wrap editorial-grid" id="custom"><div><p class="eyebrow">Custom furniture</p><h2>A piece made<br><em>more personal.</em></h2></div><div><p>Nest's public About page says it designs to suit customers' needs and helps make or modify selections. Bring a photograph, measurements, preferred finish or room idea to begin a conversation.</p><p>Materials, dimensions, production timing and final price are confirmed with the team for each request.</p><a class="button button--dark" href="contact.html#enquire">Start an enquiry ↗</a></div></section>
<section class="service-image"><img src="assets/nest/piece-20.webp" alt="Decorative cabinet photographed at Nest Furniture" loading="lazy" width="789" height="1080"></section>
<section class="section wrap editorial-grid" id="restoration"><div><p class="eyebrow">Furniture upgrading</p><h2>A new chapter for<br><em>a cherished piece.</em></h2></div><div><p>Nest's official website says it upgrades older furniture. If you have a piece you would like assessed, send the showroom clear photographs and a short description of the work you have in mind.</p><p>The scope, suitability and quotation are assessed individually. No restoration method or turnaround is assumed here.</p><a class="text-link" href="contact.html#enquire">Ask about upgrading ↗</a></div></section>
<section class="section section--cream"><div class="wrap section-head"><div><p class="eyebrow">Visiting the showroom</p><h2>See the scale.<br><em>Feel the detail.</em></h2></div><div><p>The best way to understand a carved finish or upholstered silhouette is in person.</p><a class="button button--dark" href="contact.html">Plan your visit ↗</a></div></div></section>'''
write("services.html", page("services.html", "Custom Furniture & Services | Nest Furniture Ghana", "Ask Nest Furniture about custom designs, adapting a selection, upgrading older furniture and visiting its Accra showroom.", services, image="assets/nest/piece-20.webp"))

contact = f'''<section class="page-hero page-hero--compact"><div class="wrap"><p class="eyebrow eyebrow--light">Visit & contact</p><h1>Let's make room for<br><em>something remarkable.</em></h1><p>Speak with the showroom about a piece, a custom idea or your visit.</p></div></section>
<section class="section wrap contact-grid"><div class="contact-details"><p class="eyebrow">The Accra showroom</p><h2>Experience Nest<br><em>in person.</em></h2><address>{ADDRESS}</address><a class="text-link" href="https://www.google.com/maps/search/?api=1&amp;query={quote(ADDRESS)}" target="_blank" rel="noopener noreferrer">Get directions ↗</a><div class="contact-rule"></div><h3>Call</h3><a class="contact-large" href="tel:{PHONE}">024 465 0468</a><p>Also listed: <a href="tel:+233242111256">+233 242 111 256</a> · <a href="tel:+233242112150">+233 242 112 150</a></p><h3>Email</h3><a href="mailto:{EMAIL}">{EMAIL}</a><h3>Showroom hours</h3><p>Monday–Saturday, 8:00 am–5:30 pm<br><small>As listed on Nest's current website. Please call to confirm before travel.</small></p><a class="text-link" href="{INSTAGRAM}" target="_blank" rel="noopener noreferrer">See Nest on Instagram ↗</a></div>
<div class="enquiry-panel" id="enquire"><p class="eyebrow">Make an enquiry</p><h2>Tell us what<br><em>you have in mind.</em></h2><p>This form prepares an email in your email app. Review and send it there; this website does not submit it automatically.</p><form id="enquiry-form" novalidate><label for="enquiry-name">Your name <span aria-hidden="true">*</span></label><input id="enquiry-name" name="name" autocomplete="name" required><label for="enquiry-email">Email address <span aria-hidden="true">*</span></label><input id="enquiry-email" name="email" type="email" autocomplete="email" required><label for="enquiry-phone">Phone number</label><input id="enquiry-phone" name="phone" type="tel" autocomplete="tel"><label for="enquiry-type">What can we help with?</label><select id="enquiry-type" name="type"><option>Furniture enquiry</option><option>Custom furniture</option><option>Furniture upgrading</option><option>Showroom visit</option><option>Other enquiry</option></select><label for="enquiry-message">Your message <span aria-hidden="true">*</span></label><textarea id="enquiry-message" name="message" rows="5" required placeholder="Tell us about the piece, style or room…"></textarea><p class="form-error" role="alert" hidden></p><button class="button button--gold" type="submit">Open email draft ↗</button><p class="form-fallback">Email app unavailable? Write directly to <a href="mailto:{EMAIL}">{EMAIL}</a> or call <a href="tel:{PHONE}">024 465 0468</a>.</p></form></div></section>'''
write("contact.html", page("contact.html", "Visit & Contact Nest Furniture | Accra Showroom", "Find Nest Furniture at No. 33 Dadeban Road, North Industrial Area, Accra. Call, email or prepare an enquiry about furniture and custom designs.", contact))

for item in CATALOGUE:
    related = [x for x in CATALOGUE if x["category"] == item["category"] and x["id"] != item["id"]][:3]
    if len(related) < 3:
        related += [x for x in CATALOGUE if x["id"] != item["id"] and x not in related][:3-len(related)]
    product = f'''<div class="wrap breadcrumb"><a href="../index.html">Home</a><span>/</span><a href="../collections.html">Collections</a><span>/</span><span>{esc(item['title'])}</span></div>
    <section class="product-layout wrap"><div class="product-image"><img src="../{esc(item['imageUrl'])}" alt="{esc(item['description'])}" width="1000" height="1100" fetchpriority="high"><button class="image-zoom" type="button" aria-label="Expand image">View larger ↗</button></div><div class="product-info"><p class="eyebrow">Nest Furniture gallery · {esc(item['category'])}</p><h1>{esc(item['title'])}</h1><p class="product-intro">{esc(item['description'])}</p><div class="product-price">Request current price</div><p class="product-disclaimer">This is a descriptive gallery label. Exact item name, dimensions, materials, availability and pricing are confirmed by the Nest showroom.</p><a class="button button--gold" href="../contact.html?piece={quote(item['title'])}#enquire">Enquire about this piece ↗</a><a class="text-link" href="tel:{PHONE}">Call the showroom <span aria-hidden="true">↗</span></a><div class="product-details"><div><strong>Category</strong><span>{esc(item['category'])}</span></div><div><strong>Availability</strong><span>Confirm with showroom</span></div><div><strong>Photography</strong><span>Nest Furniture public gallery</span></div></div><button class="share-button" type="button">Share this piece ↗</button></div></section>
    <dialog class="image-dialog" aria-label="Expanded photograph"><button type="button" class="dialog-close" aria-label="Close image">×</button><img src="../{esc(item['imageUrl'])}" alt="{esc(item['description'])}"></dialog>
    <section class="section wrap related-section"><div class="section-head"><div><p class="eyebrow">Keep exploring</p><h2>More from <em>Nest.</em></h2></div><a class="text-link" href="../collections.html">All pieces ↗</a></div><div class="piece-grid">{''.join(card(x, '../') for x in related)}</div></section>'''
    write(f"pieces/{item['id']}.html", page(f"pieces/{item['id']}.html", f"{item['title']} | Nest Furniture Ghana", f"View {item['title'].lower()} in the Nest Furniture Ghana gallery. Enquire with the Accra showroom for current price, dimensions, materials and availability.", product, image=item["imageUrl"], prefix="../"))

missing = '''<section class="page-hero page-hero--compact"><div class="wrap"><p class="eyebrow eyebrow--light">Page not found</p><h1>Let's find your way<br><em>back to Nest.</em></h1><p>The page you requested is unavailable.</p><a class="button button--gold" href="index.html">Return home ↗</a></div></section>'''
write("404.html", page("404.html", "Page Not Found | Nest Furniture Ghana", "Find your way back to Nest Furniture Ghana's showroom and collections.", missing, noindex=True))

# Old template exports remain accessible as clean, noindex routes. Preserve originals in the ZIP archive.
redirects = {
    "shop.html": "collections.html", "product-single.html": "collections.html", "consultation.html": "services.html",
    "rooms.html": "collections.html", "material-lab.html": "services.html", "shop-home.html": "collections.html",
    "shop-split.html": "collections.html", "shop-editorial.html": "collections.html", "shop-complete-room.html": "collections.html",
    "shop-materials.html": "collections.html", "shop-rooms.html": "collections.html", "checkout.html": "collections.html",
    "documentation.html": "about.html", "blog.html": "about.html", "blog-post.html": "about.html",
}
for old in ROOT.glob("*.html"):
    if old.name.startswith("index-"):
        redirects[old.name] = "index.html"
    elif old.name.startswith("shop") and old.name not in ("collections.html",):
        redirects[old.name] = "collections.html"
    elif old.name.startswith("blog"):
        redirects[old.name] = "about.html"
for old, target in redirects.items():
    if old in {"index.html", "collections.html", "about.html", "services.html", "contact.html", "404.html"}:
        continue
    title = "Nest Furniture Ghana — page moved"
    body = f'<section class="page-hero page-hero--compact"><div class="wrap"><p class="eyebrow eyebrow--light">Page moved</p><h1>Discover Nest Furniture.</h1><p>This page has moved to our current website.</p><a class="button button--gold" href="{target}">Continue ↗</a></div></section>'
    output = page(old, title, "Continue to Nest Furniture Ghana's current website.", body, noindex=True)
    output = output.replace("</head>", f'<meta http-equiv="refresh" content="0;url={target}"></head>')
    write(old, output)

write("assets/js/catalogue.js", "/* Generated by scripts/build.py from data/catalogue.json. */\nwindow.NEST_CATALOGUE = " + json.dumps(CATALOGUE, ensure_ascii=False, separators=(",", ":")) + ";\n")
write("robots.txt", "User-agent: *\nAllow: /\nDisallow: /docs/\nDisallow: /assets/img/\nSitemap: https://nestfurnituregh.com/sitemap.xml\n")
urls = ["", "collections.html", "about.html", "services.html", "contact.html"] + [f"pieces/{x['id']}.html" for x in CATALOGUE]
write("sitemap.xml", '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' + "".join(f"<url><loc>{SITE}/{x}</loc></url>\n" for x in urls) + "</urlset>\n")
print(f"Generated {len(urls)} canonical pages, {len(redirects)} template aliases, catalogue JS, robots.txt and sitemap.xml")
