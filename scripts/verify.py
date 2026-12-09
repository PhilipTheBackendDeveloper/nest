"""Static integrity checks for the generated Nest showroom site."""

from __future__ import annotations

import json
import re
import sys
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import unquote, urlsplit

ROOT = Path(__file__).resolve().parents[1]
SITE_ROOT = (ROOT / sys.argv[1]).resolve() if len(sys.argv) > 1 else ROOT
if not SITE_ROOT.is_relative_to(ROOT) or not SITE_ROOT.is_dir():
    raise SystemExit("Site root must be an existing directory within the project")
CATALOGUE = json.loads((ROOT / "data/catalogue.json").read_text())
CANONICAL_ROOT = {"index.html", "shop.html", "about.html", "services.html", "contact.html", "favorites.html", "account.html", "cart.html"}
PAGES = [SITE_ROOT / name for name in (*sorted(CANONICAL_ROOT), "404.html")]
PAGES += sorted((SITE_ROOT / "pieces").glob("*.html"))
PAGES += sorted(path for path in SITE_ROOT.glob("*.html") if path not in PAGES)
ISSUES: list[str] = []


class PageParser(HTMLParser):
    def __init__(self) -> None:
        super().__init__()
        self.refs: list[tuple[str, str]] = []
        self.ids: set[str] = set()
        self.title = False
        self.description = False
        self.canonical = False
        self.main = False
        self.h1 = 0
        self.noindex = False

    def handle_starttag(self, tag: str, attrs: list[tuple[str, str | None]]) -> None:
        attr = dict(attrs)
        if attr.get("id"):
            self.ids.add(attr["id"] or "")
        if tag == "title":
            self.title = True
        if tag == "main":
            self.main = True
        if tag == "h1":
            self.h1 += 1
        if tag == "meta" and attr.get("name") == "description" and attr.get("content"):
            self.description = True
        if tag == "meta" and attr.get("name") == "robots" and "noindex" in (attr.get("content") or ""):
            self.noindex = True
        if tag == "link" and attr.get("rel") == "canonical" and attr.get("href"):
            self.canonical = True
        for key in ("href", "src"):
            if attr.get(key):
                self.refs.append((key, attr[key] or ""))


parsed: dict[Path, PageParser] = {}
for page in PAGES:
    source = page.read_text()
    parser = PageParser()
    parser.feed(source)
    parsed[page] = parser
    is_alias = page.parent == SITE_ROOT and page.name not in CANONICAL_ROOT | {"404.html"}
    if not is_alias and not all((parser.title, parser.description, parser.canonical, parser.main)):
        ISSUES.append(f"{page.relative_to(SITE_ROOT)}: missing title, description, canonical, or main")
    if not is_alias and parser.h1 != 1:
        ISSUES.append(f"{page.relative_to(SITE_ROOT)}: expected one h1, got {parser.h1}")
    if any(re.search(pattern, source, re.I) for pattern in (r"\bKave\b", r"Faton", r"TFT_Products", r"\bSuitUp\b", r"href=[\"']#[\"']", r"\$\s?\d+")):
        ISSUES.append(f"{page.relative_to(SITE_ROOT)}: demo identity, dummy link, or USD price found")
    if page.name == "404.html" or is_alias or page.name in {"favorites.html", "account.html", "cart.html"}:
        if not parser.noindex:
            ISSUES.append(f"{page.relative_to(SITE_ROOT)}: alias/404 lacks noindex")
    for kind, ref in parser.refs:
        parsed_url = urlsplit(ref)
        if parsed_url.scheme or parsed_url.netloc or ref.startswith("//"):
            continue
        target = (page.parent / unquote(parsed_url.path)).resolve() if parsed_url.path else page
        if not target.is_relative_to(SITE_ROOT) or not target.exists():
            ISSUES.append(f"{page.relative_to(SITE_ROOT)}: broken {kind} {ref}")
        elif parsed_url.fragment and target.suffix == ".html":
            # Anchors within another page are checked in the second pass.
            pass

for page, parser in parsed.items():
    for _, ref in parser.refs:
        parsed_url = urlsplit(ref)
        if parsed_url.scheme or parsed_url.netloc or not parsed_url.fragment:
            continue
        target = (page.parent / unquote(parsed_url.path)).resolve() if parsed_url.path else page
        if target in parsed and unquote(parsed_url.fragment) not in parsed[target].ids:
            ISSUES.append(f"{page.relative_to(SITE_ROOT)}: missing anchor {ref}")

piece_pages = set((SITE_ROOT / "pieces").glob("*.html"))
expected_piece_pages = {SITE_ROOT / "pieces" / f"{item['id']}.html" for item in CATALOGUE}
if piece_pages != expected_piece_pages:
    ISSUES.append("Product detail pages differ from catalogue IDs")
if len({item["id"] for item in CATALOGUE}) != len(CATALOGUE):
    ISSUES.append("Duplicate catalogue IDs")
for item in CATALOGUE:
    if item["price"] is not None or item["priceStatus"] != "Request current price":
        ISSUES.append(f"{item['id']}: price was introduced without verified source")
    if not (SITE_ROOT / item["imageUrl"]).is_file() or not item["sourceUrl"].startswith("https://nestfurnituregh.com/"):
        ISSUES.append(f"{item['id']}: missing image or first-party source URL")

if SITE_ROOT != ROOT:
    for asset in [SITE_ROOT / "assets/css/nest-template.css", SITE_ROOT / "assets/js/nest-template.js", SITE_ROOT / "assets/js/nest-data.js"]:
        if re.search(r"\bKave\b|Faton|TFT_Products|\bSuitUp\b", asset.read_text(), re.I):
            ISSUES.append(f"{asset.relative_to(SITE_ROOT)}: template identity in deployable asset")

if ISSUES:
    print("FAIL — static integrity audit")
    for issue in ISSUES:
        print(" -", issue)
    raise SystemExit(1)

print(f"PASS — {len(PAGES)} HTML pages, {len(CATALOGUE)} catalogue items, all local links/assets/anchors present, no public demo identity or invented prices")
