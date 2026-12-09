# Nest Furniture Ghana — Kave template adaptation

This is the purchased Kave HTML template with its layout and component styling retained. The public pages use Nest Furniture's logo, public gallery photographs, business details and catalogue copy. The original source is preserved in `docs/source-archive/kave-html-source.zip`.

## Run and verify

```sh
python3 scripts/build.py
python3 scripts/package.py
python3 scripts/verify.py dist
python3 -m http.server 8765 --directory dist
```

Open `http://localhost:8765/`. Only `dist/` is the publishable output. It contains the template CSS, Nest override CSS, Nest interaction JS, and curated public images. Do not upload the repository root or source archive.

## What works

The template's header, mega menus, split hero carousel, category deck, shop sidebar/grid, product detail layout, favorites, account entry, cart drawer and cart page are present. Search, category filters, sorting, grid toggle, favorites and cart quantities work in the browser. Favorites and cart are stored on the current device. The cart prepares a request for the showroom to quote; it does not take payment. The enquiry form validates input and opens an email draft for the visitor to send.

## Edit content

- Product labels, categories and photo mapping: `data/catalogue.json`.
- Business copy, contact links, page structure and metadata: `scripts/build.py`.
- Template adaptation styles: `assets/css/nest-template.css`. The purchased stylesheet is `assets/css/style7218.css`.
- Interactions: `assets/js/nest-template.js`.
- Public images and logo: `assets/nest/`.

Run the build, package and verify commands after changes. Descriptive catalogue labels are based on visible photos. Current GHS prices, stock, exact materials and dimensions have not been confirmed, so the site says “Request current price.” See `docs/CLIENT_CONFIRMATION_REQUIRED.md` before a public launch.
