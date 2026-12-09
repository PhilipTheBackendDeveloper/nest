# Deployment readiness — 9 December 2026

**Decision: NO-GO for public launch.**

The current local build passes the generated-site verifier, direct/browser checks for all 68 pages, all 18 product-route checks, and the tested mobile customer journeys. Lighthouse Accessibility and Best Practices each score 100 across the six current local routes in mobile and desktop runs. Performance remains a blocker: local uncompressed-server scores are 55–56 with lab LCP 11.1–11.7 s; the older public Vercel preview scores 59–80 with lab LCP 3.4–5.1 s. The latest local changes have not been deployed to a fresh Vercel preview. INP and field Core Web Vitals are unavailable.

The mobile filter panel was fixed so the sticky header no longer intercepts its close control. Accessibility follow-ups improved cart-control naming, heading structure, contrast and hero-dot targets. See the [final QA report](./FINAL_QA_REPORT.md), [QA screenshots](./qa/), and [production release checklist](./PRODUCTION_RELEASE_CHECKLIST.md).

The test URL responds over HTTPS, but its deployed revision predates the local fixes and authenticated Vercel project settings could not be verified. `nestfurnituregh.com` still serves the existing Apache/PHP/WordPress site, not this redesign. No deployment, DNS or domain changes were made. See [VERCEL_DEPLOYMENT_AUDIT.md](./VERCEL_DEPLOYMENT_AUDIT.md).

Client business/content approvals, legal review, a decision on whether `mailto:` handoff is sufficient, a fresh protected preview, performance remediation, and production hosting/security verification remain release gates. Do not publish or cut over until they are complete and the client explicitly approves.
