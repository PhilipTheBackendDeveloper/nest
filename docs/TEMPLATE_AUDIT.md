# Purchased template audit

The source is a static Kave HTML export with 44 root HTML files, multiple homepage and shop variants, shared CSS and JavaScript, and demo commerce data. The untouched source is archived at `docs/source-archive/kave-html-source.zip`.

Following client feedback, the site again uses the purchased template's visual structure and CSS: three-row header, search and quick actions, mega navigation, split hero, category deck, three-card detail section, product cards, shop sidebar and grid, product detail views and footer. `scripts/build.py` emits these layouts with Nest content. `assets/css/nest-template.css` adjusts branding and fills a few component gaps; it loads after `assets/css/style7218.css`.

The published catalogue has 18 photographed pieces, favorites, a quote cart, account entry and working search/filter/sort controls. Old template paths are noindex redirect aliases. Original demo HTML, vendor photographs and template JavaScript are excluded from `dist/`. The template source archive remains available for future layout changes.
