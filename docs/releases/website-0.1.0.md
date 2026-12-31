### Website 0.1.0 – holding page (released 2026-12-31)

The first version of linieno.com.

**What's on it**
- The Linieno wordmark with "coded with love in vienna", the headline "The network, in view.", one line on what Linieno is, and hello@linieno.com.
- An animated drawing of a transit network inspired by the Vienna U-Bahn, in Linieno's colours. It loops every 16 seconds and stays still for visitors whose device asks for less motion.
- A privacy page and a "page not found" page.
- The legal disclosure under § 25 MedienG.

**Privacy and security**
- No cookies, no analytics, nothing loaded from other websites; fonts are served from linieno.com.
- Strict security headers: no inline code, encrypted connections only, the site can't be embedded elsewhere.

**Checked**
- Automated: links, no outside requests, no inline styles or scripts, HTML validation.
- In Chrome at 1440×900 (desktop) and 390×844 (phone), with motion on and off; privacy page at 1280 wide.
- Live on linieno.com since 2026-12-31: the page, privacy link and the error for missing addresses confirmed.
- Released without a branch preview (Cloudflare's beta Previews did not pick up our configuration). Still to check on the live site: Safari and Firefox, the www redirect, security headers.

**Undo**
Roll back in Cloudflare (Workers & Pages → linieno-website → Deployments), or revert the merge through a pull request.
