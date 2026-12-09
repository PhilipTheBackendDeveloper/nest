# Nest Furniture Ghana — Final QA and Release Assessment

**Assessment date:** 9 December 2026
**Decision: NO-GO for public launch.** Do not deploy to production, change DNS, or replace the existing WordPress site. The current local build passes broad functional checks, but performance needs work and current-code hosting has not been verified on a fresh Vercel preview. Business/legal approvals are also outstanding.

## Scope and build evidence

The existing work was preserved on `main`; no reset, revert, production deployment, DNS change or external service/account activation was performed.

Latest static validation after the transparent logo integration:

```text
python3 scripts/build.py        PASS — 23 canonical pages, 41 aliases
python3 scripts/package.py      PASS — 99 files in dist/
python3 scripts/verify.py       PASS — 68 HTML pages, 18 catalogue items, local links/assets/anchors valid
python3 scripts/verify.py dist  PASS — 68 HTML pages, 18 catalogue items, local links/assets/anchors valid
node --check assets/js/nest-template.js PASS
git diff --check                PASS
```

The earlier full browser sweep directly opened all 68 generated HTML URLs before the logo integration: all returned HTTP 200, with no local 4xx responses, failed local assets, or JavaScript runtime errors. All 18 product detail pages were checked for direct access, one non-empty H1, and loadable local images. After the logo integration, the static verifier passed on the source and packaged outputs; the representative route/viewport browser recheck is recorded below.

## Functional regression

| Journey / control | Result |
|---|---|
| Mobile filter opens as a modal; search control is visible | PASS |
| Close button, backdrop, Escape, focus trap and focus return | PASS |
| Close control still works after scrolling; header no longer intercepts it | PASS |
| Search `cabinet` | PASS — 1 item |
| Add Living room category to that search | PASS — 0 items |
| Clear filters | PASS — restores 18 items |
| Name A–Z sort | PASS — starts with “Blue carved lounge suite” |
| Two-/four-column layout buttons | PASS |
| Mobile menu opens, closes on Escape and closes on link navigation | PASS |
| Mobile menu search forwards `cabinet` to the shop | PASS — 1 item |
| Favorites add/remove and badge | PASS |
| Cart add, quantity change, remove, clear and close | PASS |
| Cart accessible name | PASS — announces “Cart, 1 item” for one item |
| Cart quote handoff to contact | PASS — selected piece and quantity prefill the message |
| Custom furniture / upgrading links | PASS — each opens contact with distinct prefilled text |
| Empty contact form submission | PASS — inline validation error appears; no success is claimed |
| Mobile layouts at 320 px and 390 px | PASS — no document-level horizontal page overflow on home, shop, product, contact, services, cart or favorites |

The email form remains a `mailto:` handoff. No message was sent and delivery to the business was not tested. Opening a valid draft depends on the visitor's email application.

### Defect fixed

The purchased template gave its sticky header a higher stacking level than the mobile filter panel; the header could intercept the filter close-button click. The local fix lowers the header while the filter modal is open and places the backdrop/panel at appropriate levels. Close, backdrop and Escape interactions now pass at the top and after scrolling. The cart label also now uses correct singular/plural count copy.

## Brand and visual follow-up

- Integrated the user-supplied Nest logo using a transparent derivative for the header/footer and a separate transparent favicon. The original source was preserved. The logo was visually checked on light backgrounds; it no longer has a black background or the old monochrome filter.
- Rechecked 10 representative routes at 320 px, 390 px and 1365 px (30 route/viewport combinations). No page-level horizontal overflow, failed image loads or JavaScript page errors were observed. The 18 product URLs remain covered by the direct-access checks above.
- Saved mobile viewport screenshots at 390 × 844 CSS pixels in [`qa/`](../qa/): homepage, shop, product detail and contact. A wide desktop homepage was also visually reviewed in the live browser; that browser capture is attached to the session rather than archived in `qa/`.
- Some source product photographs still contain black logo panels embedded in their pixels (including `piece-18.webp` and `piece-22.webp`). The user chose to provide approved clean originals; no photo retouching was done. Replacing/approving these images remains a launch dependency.

## Lighthouse and Core Web Vitals

Lighthouse **13.7.0** ran on all six requested routes in both mobile and desktop modes against the local build before the transparent logo integration. Category scores are shown as Performance / Accessibility / Best Practices / SEO:

| Route | Mobile scores | Mobile LCP / CLS | Desktop scores | Desktop LCP / CLS |
|---|---|---|---|---|
| Home | 56 / 100 / 100 / 100 | 11.7 s / 0 | 55 / 100 / 100 / 100 | 11.1 s / 0.002 |
| Shop | 56 / 100 / 100 / 100 | 11.7 s / 0 | 55 / 100 / 100 / 100 | 11.6 s / 0.001 |
| Product detail | 56 / 100 / 100 / 100 | 11.5 s / 0 | 55 / 100 / 100 / 100 | 11.5 s / 0.001 |
| Contact | 56 / 100 / 100 / 100 | 11.3 s / 0 | 55 / 100 / 100 / 100 | 11.5 s / 0.001 |
| Services | 56 / 100 / 100 / 100 | 11.4 s / 0 | 55 / 100 / 100 / 100 | 11.5 s / 0.001 |
| Cart | 56 / 100 / 100 / 69 | 11.4 s / 0 | 55 / 100 / 100 / 69 | 11.5 s / 0.001 |

These are **local, uncompressed static-server lab results**, not expected production CDN scores. The template CSS is 1,923,105 bytes uncompressed; the local server does not reproduce Vercel's Brotli delivery. The cart SEO score is expected: the page explicitly has `noindex,follow`. INP was not reported. The Lighthouse matrix has not been rerun after the logo integration. There is no available real-user monitoring or CrUX data, so field LCP/INP/CLS and Core Web Vitals status are **unknown**, not passed.

The public Vercel preview was also audited on the same six routes at mobile and desktop sizes; its detailed score matrix is in [VERCEL_DEPLOYMENT_AUDIT.md](./VERCEL_DEPLOYMENT_AUDIT.md). Its Performance scores were 59–80 and lab LCP 3.4–5.1 s. That deployment predates the local fixes: its Lighthouse home findings included contrast and touch-target issues, and shop had a heading-order issue. The pre-logo local build scored 100 Accessibility on all six pages. A fresh approved preview must be tested before treating the accessibility fixes or performance as production-verified.

No full WCAG certification, assistive-technology test, real-device test, or user-field performance measurement was performed.

## Hosting, forms, business content and legal

- `https://nest-gilt-omega.vercel.app/` responds over HTTPS; the sampled response has HSTS. A direct nested product URL responds, and an unknown route returns HTTP 404. The public deployment is stale relative to this local build.
- `nestfurnituregh.com` still serves the existing Apache/PHP/WordPress site. Vercel Git integration, production branch, build/output settings, environment variables, preview policy, project domains and final 404 body could not be authenticated/verified. Sampled Vercel responses lacked CSP, `X-Content-Type-Options`, `X-Frame-Options`, Referrer-Policy and Permissions-Policy.
- No Vercel API endpoint or server-side form submission exists in this build. Whether the email-draft handoff is sufficient is a client decision. If not, use the reviewed server-side design and proposed environment-variable names in [PRODUCTION_RELEASE_CHECKLIST.md](./PRODUCTION_RELEASE_CHECKLIST.md); credentials/accounts have not been created.
- The client must confirm the official WhatsApp Business number, logo, photography/media permissions, product names/specifications/availability, pricing model, contact and showroom details, business hours, delivery, warranty, returns/refunds and testimonial permissions. See [CLIENT_CONFIRMATION_REQUIRED.md](./CLIENT_CONFIRMATION_REQUIRED.md). No missing facts were invented.
- The site has no approved published privacy, terms, delivery or returns/refund policies. Drafts require business confirmation and legal review before publication: [LEGAL_POLICY_DRAFTS.md](./LEGAL_POLICY_DRAFTS.md). Favorites/cart use browser `localStorage`; Google Fonts load from Google.

## Screenshots

Mobile viewport captures from the final local build:

![Final mobile homepage](qa/phase2-home-mobile.png)

![Final mobile shop](qa/phase2-shop-mobile.png)

![Final mobile product detail](qa/phase2-product-mobile.png)

![Final mobile contact page](qa/phase2-contact-mobile.png)

## Release blockers and decision

1. Improve performance, then rerun the six-route mobile/desktop Lighthouse matrix on a fresh protected Vercel preview; measure field Core Web Vitals when data becomes available.
2. Verify Vercel project/build/security/domain settings and the preview's current source revision. Establish redirects, security headers, custom 404 behavior and rollback plan.
3. Complete client content/media and operating-policy approvals.
4. Decide whether `mailto:` is acceptable; if not, approve and implement secure server-side submission and privacy disclosures.
5. Obtain legal review and publish approved legal/privacy information.
6. Complete real-device, keyboard-only and assistive-technology testing.
7. Obtain explicit production cutover approval; the current domain must not be changed before that approval.

**Final decision: NO-GO — important performance, deployment-verification, business/legal and production-cutover gates remain.**
