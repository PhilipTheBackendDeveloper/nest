# Nest Furniture Ghana — template transformation prompt

## Latest client direction — 8 December 2026

The client explicitly wants the **purchased Kave template UI retained**: its layout, arrangement, light/green styling, split hero, navigation and mega menus, shop grid, product cards, favorites, account entry and cart. Replace Kave's identity, images, copy, contacts and demo product information with Nest Furniture Ghana content. Keep search, filters, favorites and cart working. Treat the cart as a quote list until real prices and payment rules are approved. This direction supersedes the older “Kave styling is the wrong visual default” and “remove cart/checkout/account” passages below. Do not redesign the site into a separate editorial visual system.

You are the lead engineer, designer, content editor, and QA owner for this repository. Transform the purchased HTML template into a distinctive, production-ready website for **Nest Furniture Ghana**. This is an implementation assignment: inspect, build, test, fix, and document the result. Do not stop at a plan or a homepage mockup.

## Read before changing code

1. Read the entire `Nest Furniture Ghana — Public-Business Research & Website Redesign Dossier.pdf`, including its sources and uncertainty notes.
2. Recursively inspect this repository and all client-supplied images, logos, video, copy, and product files added later. Look for project instructions such as `AGENTS.md`.
3. Verify current business details on `https://nestfurnituregh.com/`, especially About, Services, Gallery, and Contact. Inspect the client-supplied Instagram account `https://www.instagram.com/nestfurniture.gh/` if accessible. Use only social profiles that can be tied to the company. If Instagram blocks access, record that limitation and work from client-provided media and verified official sources.
4. Preserve unrelated user work, the purchased template's required license notices, and original source assets. Inspect Git status if Git exists; this folder may be delivered without `.git`.

The target brand is **Nest Furniture Ghana / Nest Furniture Company Ltd**, never SuitUp or the template brand. Treat any mention of SuitUp in the informal request as a naming error unless the client explicitly corrects it.

## Known repository starting points — verify them yourself

- This folder currently contains **44 root HTML files**, including six `index` variants, shop and room variants, `product-single.html`, `contact.html`, `consultation.html`, and `checkout.html`.
- The visible template identity is **Kave**, with HTML, CSS, and vanilla JavaScript. Shared logic is concentrated in `assets/js/main.js`; styles are in `assets/css/style.css` and `assets/css/style7218.css`. Do not assume a framework or build pipeline.
- `main.js` contains a demo `window.TFT_Products` catalogue with invented product names, USD prices, materials, origins, designers, stock and lead times. None of these are Nest product facts.
- Existing search forms point to `https://faton.works/html/kave/kave/shop.html`. The current UI also contains demo shipping claims, account/cart/checkout controls, vendor links, and repeated pages with query-like filenames. Some exported pages appear to be saved vendor 404 or demo content. Audit every public route and referenced asset before deciding what to keep.
- The project currently has template images but no obvious separate package of client product images or videos. Search again recursively, including files added after this prompt was written.

## Truth and source rules

Use this order of authority: (1) client-approved facts and supplied assets; (2) verified current official Nest channels; (3) the dossier and its cited evidence; (4) other reliable public sources; (5) design proposals clearly marked as proposals.

The current official site calls Nest **“The home of antique furniture”** and lists settees, beds, dining sets, lounging chairs, classic and antique furniture, custom design, and upgrading older furniture. It publishes an Accra showroom at **Seraphim Surgicals Building, No. 33 Dadeban Road, North Industrial Area, Accra**, phone **024 465 0468**, mobiles **+233 242 111 256 / +233 242 112 150**, and **info@nestfurnituregh.com**. It states **08:00–17:30 Monday–Saturday** and free delivery within Accra, with qualified wording for larger orders outside Accra. Recheck these before publication and flag conflicting contact or delivery information for client confirmation.

The dossier found **no attributable current Nest product prices**. Never transfer Kave's USD prices or unrelated marketplace prices. Do not make up GHS prices, discounts, SKUs, inventory, materials, dimensions, delivery fees, lead times, reviews, awards, warranties, policy terms, or WhatsApp numbers. Use an honest “Request current price” state for products without approved pricing. Make price and stock fields easy for the client to update later. Verify that a listed mobile number is actually the WhatsApp Business number before using a `wa.me` link. In the meantime, provide working call, email, and general enquiry paths.

Avoid an unqualified founding-year claim: the dossier found conflicting history. Do not automatically publish the old site's Lebanon branch, institutional client names, or palace work as independently verified projects. Client confirmation and permission are needed for those claims. The official logo and product gallery may be used as research references; obtain client approval or original files for production reuse where rights or quality are unclear.

## Brand direction

Nest's first-party photography shows ornate, classical, antique-inspired furniture: carved timber, gold detailing, substantial silhouettes, rich upholstery, mirrors, coordinated room sets, and a ceremonial showroom feel. **Preserve that identity while modernizing usability.** Kave's pale Scandinavian/Japandi styling is the wrong visual default for this client. Build a coherent design system from the real logo and approved assets. An initial direction may use near black, warm ivory, antique gold, deep wood, and restrained burgundy or heritage green, but these are design inferences, not official brand specifications. Use expressive editorial serif headings and a legible interface font; keep the actual logo artwork intact rather than guessing its typeface.

Use genuine Nest photographs and video first. Inspect every supplied media item for subject, dimensions, quality, rights, crop, and page placement. Fit media without stretching or damaging key details. Optimize responsive images, lazy loading, hero priority, alt text, video posters, and reduced-motion behavior. If approved genuine media is unavailable, use image generation only for clearly illustrative backgrounds or mood imagery, with a recorded generation brief and approval status. Never depict generated furniture as an actual Nest product, project, workshop, or showroom. Do not hotlink third-party production imagery.

## Work to complete

### 1. Reconnaissance and information architecture

Map all pages, duplicate exports, styles, scripts, media, forms, links, and interactions. Identify the intended primary homepage and catalogue route. Preserve useful layout and animation code, but remove obsolete or broken public-facing demo paths after checking references. Decide which pages should be retained, redesigned, combined, or hidden. Write `docs/TEMPLATE_AUDIT.md`, `docs/ASSET_INVENTORY.md`, `docs/BRAND_INTELLIGENCE.md`, and `docs/CONTENT_SOURCE_REGISTER.md` from actual findings.

Build an appropriate public structure around Home, Collections, verified furniture categories, product detail or gallery detail, Custom Furniture, Restoration/Upgrading, About, Showroom/Contact, and Request a Quote. Add Projects, Journal, testimonials, legal/policy pages, or e-commerce only when real content and business rules support them. Keep URLs and navigation simple. Prepare old-site redirect mappings for useful legacy URLs.

### 2. Complete visual and content transformation

Replace every public Kave, Faton, TFT, sample company, fake designer, fake origin, USD price, demo offer, dummy account, placeholder testimonial, and unrelated social link. Update logo, favicon, titles, metadata, Open Graph, headings, buttons, empty states, footer, error pages, structured data, and all visible image alt text. Retain legal attribution where the license requires it. Create reusable design tokens and consistent shared elements so fixes propagate across pages.

Make the homepage feel like a premium digital showroom: authentic hero, distinctive brand statement, featured categories and pieces, craft and customization story, showroom invitation, and clear enquiry calls to action. Include first-party detail photography and video where supplied and approved. Write concise copy in Nest's classical luxury voice; do not imply unsupported manufacturing specifics.

### 3. Genuine catalogue and functional interactions

Replace `window.TFT_Products` demo data with a maintainable Nest catalogue sourced from approved records. Every published item must have a source trail for its photo, name, category, price status, and specifications. If the client has not supplied enough verified product data, publish an honest curated gallery and keep incomplete item records out of the public catalogue.

Implement and test real search across published item names, categories, and descriptions. Implement filters only for populated fields; support combined filters, clear/reset, accurate counts, and empty results. Sorting must handle unknown prices correctly. Ensure cards open the correct detail view. Provide accessible image galleries, meaningful product enquiry actions, share links, and related items where real data exists. Deep links and browser back/forward must work.

Audit **every visible click target**: desktop/mobile navigation, menus, buttons, links, cards, filter controls, sliders, modals, cart/wishlist/account affordances, phone/email/map/social links, newsletter, and forms. A control must perform its labeled action or be removed. Do not leave `href="#"`, fake success states, dead dropdowns, or links to the vendor's live demo. If Nest has no approved online payment workflow, remove public cart/checkout/account claims and provide a polished catalogue-and-enquiry flow. A saved-items feature is optional only if it genuinely works and is useful.

For quote/contact/custom-order forms, validate fields, explain errors, and integrate a real supported submission destination. Keep API secrets server-side. If delivery credentials or a backend are unavailable, expose a reliable call/email alternative, clearly label the unconfigured form state, and document the exact configuration needed. Never claim a message was submitted without an end-to-end test. If the client confirms a WhatsApp Business number, use encoded context-aware messages containing the selected item and its page URL; test desktop and mobile behavior.

### 4. Engineering, SEO, and verification

Keep the existing HTML/CSS/JS architecture unless a specific requirement justifies more. Remove vendor demo dependencies and external host references that are not needed. Check image and script paths, including the duplicate exported files. Avoid XSS and unsafe HTML rendering, exposed secrets, insecure third-party scripts, and fake payment UI.

Implement responsive layouts at 320, 375, 390, 430, 768, 1024, 1440, and 1920 px. Target WCAG 2.2 AA: semantic landmarks, heading order, keyboard/focus support, accessible mobile menus and dialogs, sufficient contrast, useful alt text, and reduced motion. Add unique SEO titles/descriptions, canonical URLs, sitemap, robots rules, and only truthful LocalBusiness/Product/Breadcrumb schema. Measure performance and fix major image, font, script, and layout-shift problems.

Run the website locally and use browser automation where available. Test all reachable pages and the full search → filter → sort → detail → enquiry journey, including negative cases, direct URLs, mobile controls, broken links, console/network errors, form submission, and external contact links. Save screenshots and a feature coverage matrix under `docs/qa/`. Record measured accessibility and performance results; never invent scores.

## Handover and finish criteria

Update `README.md` with local run/deploy instructions and instructions for changing products, prices, images, and business contacts. Maintain `docs/IMPLEMENTATION_PLAN.md`, `docs/PRODUCT_CATALOGUE.md`, `docs/FUNCTIONALITY_AUDIT.md`, `docs/SEO_MIGRATION.md`, `docs/TEST_REPORT.md`, `docs/CLIENT_CONFIRMATION_REQUIRED.md`, and `docs/DEPLOYMENT_READINESS.md` as needed. Keep documents proportional to the actual implementation, with source links and dates for claims.

Continue until all work possible without missing client data or external credentials is implemented and verified. The public site must contain no visible demo identity, fabricated product facts, broken internal links, or nonfunctional controls. State remaining blockers precisely. Finish with a concise report of pages and features completed, assets used, verified facts and price status, tests with evidence, known limitations, files changed, and an evidence-based **GO / CONDITIONAL GO / NO-GO** deployment decision. Do not commit, push, purchase services, or deploy to production unless explicitly authorized.
