# Production release checklist

**Current decision: NO-GO for public launch.** The current local build passes route and functional checks, but performance is below target and the public preview is stale. Client/legal approvals and production-host configuration are also outstanding. No production deployment or DNS cutover is approved.

## Engineering and QA

- [x] Build and package generated without errors.
- [x] Static verifier passes all 68 generated HTML documents and all 18 catalogue mappings.
- [x] Before the logo integration, directly opened all 68 generated pages; browser checks recorded HTTP 200, no local failed assets and no JavaScript runtime errors.
- [x] Before the logo integration, tested all 18 product routes and images; each route has one non-empty H1. Latest source and `dist/` static verification still passes.
- [x] Regressed mobile filter open/close, search, category, clear, sort, sticky-header stacking, mobile menu, favorites, cart quantity/removal/clear, quote handoff, service prefills and form validation.
- [x] Lighthouse 13.7.0 baseline recorded on all six routes at mobile and desktop sizes before the logo integration. Accessibility and Best Practices scored 100; SEO scored 100 except the intentionally `noindex` cart page (69).
- [ ] Rerun Lighthouse on the current logo-integrated build and a fresh Vercel preview; the prior run is not final-code evidence.
- [ ] Improve performance and repeat Lighthouse on a fresh Vercel preview: local uncompressed-server Performance scores were 55–56 with LCP 11.1–11.7 s; public stale-preview scores were 59–80 with LCP 3.4–5.1 s. Neither provides field Core Web Vitals.
- [ ] Verify on real iOS/Android devices, assistive technology, keyboard-only navigation and reduced-motion behavior.
- [ ] Confirm image rights and approved product data; remove/revise unapproved catalogue entries.
- [ ] Decide whether email-draft handoff is sufficient. If server submission is required, implement and test the approved endpoint/provider, spam/duplicate controls, delivery failures and success feedback.
- [ ] Complete privacy/security review before server-side personal-data collection.

## Client and legal approvals

- [ ] Complete [CLIENT_CONFIRMATION_REQUIRED.md](./CLIENT_CONFIRMATION_REQUIRED.md).
- [x] Integrate the supplied logo with a transparent background for the website and favicon; preserve its original source.
- [ ] Approve the final logo treatment and photography; provide clean, approved originals for photographs with embedded black logo panels.
- [ ] Approve product names/descriptions/specifications, availability and price display.
- [ ] Confirm WhatsApp Business number, phone/email, address, opening hours and social accounts.
- [ ] Approve delivery, warranty, returns/refunds, custom-order and payment terms.
- [ ] Approve customer/project references and written testimonial/media permissions.
- [ ] Have [LEGAL_POLICY_DRAFTS.md](./LEGAL_POLICY_DRAFTS.md) reviewed and replace the drafts with approved policies before publication.
- [ ] Confirm privacy, local-storage/cookie, data-retention and enquiry handling disclosures.

## Hosting and launch

- [ ] Verify authorized Vercel project, Git integration, production branch, build command and `dist/` output directory.
- [ ] Verify environment variable names/presence without exposing secret values; set only those required by approved integrations.
- [ ] Deploy a fresh protected preview, confirm it contains the release commit, and test every canonical and product URL.
- [ ] Configure branded not-found behavior, 301 redirects from useful legacy WordPress URLs, and security headers.
- [ ] Confirm canonical URL host, robots/sitemap and preview noindex/protection.
- [ ] Confirm HTTPS certificate, all intended apex/`www` domain aliases and rollback plan.
- [ ] Obtain explicit approval before DNS change or replacement of the currently serving WordPress site.
- [ ] Post-cutover: run HTTP, browser, form, redirect, SEO and security-header smoke tests; monitor and retain the prior-site rollback option.

Screenshots and test details are in [FINAL_QA_REPORT.md](./FINAL_QA_REPORT.md) and [qa/](./qa/). The reported 100 Accessibility Lighthouse score belongs to the pre-logo local build; the latest logo integration has not been rerun through Lighthouse. The public Vercel preview predates these fixes and must be retested after an approved preview deployment.

## Enquiry server recommendation (if approved)

The current form opens a prefilled `mailto:` draft. That is a transparent handoff, but it does not submit within the website, cannot confirm delivery, and depends on a configured mail app. If the business requires an in-site submission, use a same-origin Vercel serverless endpoint such as `POST /api/contact`, with server-side schema validation and length limits, output-safe email formatting, rate limiting, a honeypot and/or approved CAPTCHA, and an idempotency key with durable duplicate protection. Return explicit success or actionable failure states; do not report success until the email provider accepts the message.

Choose and configure an email delivery provider only with client approval. A possible Resend-based configuration would require:

- `RESEND_API_KEY` — secret provider credential.
- `NEST_ENQUIRY_TO` — confirmed destination mailbox.
- `NEST_ENQUIRY_FROM` — sender address on a verified domain.
- `TURNSTILE_SECRET_KEY` — secret, only if Cloudflare Turnstile is selected.
- `NEXT_PUBLIC_TURNSTILE_SITE_KEY` — public widget key, only if Turnstile is selected.
- `UPSTASH_REDIS_REST_URL` and `UPSTASH_REDIS_REST_TOKEN` — rate-limit/idempotency store, only if that store is selected.

These are proposed names, not existing project variables. Do not put secret values in frontend code or repository files. A separate account/provider setup and privacy notice are required. No account or paid service has been activated.
