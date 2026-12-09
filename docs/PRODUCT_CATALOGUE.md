# Catalogue model

The 18 published records in `data/catalogue.json` form a **curated gallery**, not a verified stock list. They cover Living room (7), Accent chairs (7), Dining (1), Bedroom (1), Cabinets (1), and Consoles & mirrors (1). Every record includes a stable ID, website descriptive label, category, image path, image source URL, visible-description alt text, null price, and “Confirm with showroom” availability.

The labels describe the photo for browsing. They are not asserted to be Nest's official model names, SKUs, dimensions or materials. “Request current price” appears on every card and detail page because the supplied dossier and official site did not provide attributable current product prices. The client can replace records with approved product data. Do not turn `price` into a visible number until currency, validity date, variants, delivery/installation inclusion, and item mapping have been confirmed.

Maintenance sequence: update JSON and local assets, run `python3 scripts/build.py`, `python3 scripts/package.py`, `python3 scripts/verify.py dist`, then inspect the rendered detail page and enquiry URL. See source URLs in the JSON for photo provenance.
