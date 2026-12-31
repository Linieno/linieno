# Changelog

One section per part. Versions follow `major.minor.patch`.

## website

### 0.1.0 – unreleased (in review)
- Holding page for linieno.com: wordmark with "coded with love in vienna", headline, one-line description, contact address and § 25 MedienG disclosure.
- Animated schematic network (Vienna U-Bahn as inspiration) in brand colours: lines draw, stops appear in random order, hold, disappear; 16 s loop. Static when the visitor's device asks for reduced motion.
- Text fades up on load, element by element.
- Privacy page and "page not found" page.
- Inter served from linieno.com (no Google Fonts); no cookies, analytics or outside requests.
- Security headers: Content-Security-Policy without inline styles or scripts, HSTS, no framing.
- `www.linieno.com` redirects to `linieno.com`.
- Hosting on Cloudflare Workers, deployed by Cloudflare Workers Builds (previews for branches, production from `main`).
