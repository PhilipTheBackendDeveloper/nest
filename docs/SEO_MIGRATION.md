# SEO and URL migration

The build emits unique titles and descriptions, canonical URLs, Open Graph metadata, semantic headings, `sitemap.xml`, and `robots.txt`. The homepage has `FurnitureStore` JSON-LD with public contact details. Detail pages use `WebPage` metadata rather than Product offers because actual prices and item identities are unconfirmed. `404.html` and 41 exported template aliases are `noindex`.

Canonical host is set to `https://nestfurnituregh.com/` in `scripts/build.py`. This is the official existing domain, **not** a deployed claim. Change `SITE` before launch if this redesigned site will live on another host. Publish only `dist/`; its robots rules exclude the repository source archive because the archive is not packaged at all.

Legacy HTML exports use a branded meta-refresh fallback: homepage variants to Home; shop and room variants to Shop; checkout to the quote cart; consultation/material to Services; blog/documentation to About. On the actual host, configure 301 redirects for legacy URLs that exist in search indexes. Check the current site's WordPress URLs and choose whether they need dedicated redirects; that mapping cannot be safely inferred from this purchased template alone. Revalidate canonical URLs, sitemap host, structured data and Search Console after domain deployment.
