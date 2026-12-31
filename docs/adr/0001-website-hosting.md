# ADR 0001 – Website on Cloudflare Workers with static assets

Date: 2026-12-31 · Status: accepted

## Context
linieno.com needs a fast, secure static site now, and the backend will run on Cloudflare later (architecture decision of 2026-11-21). The domain's DNS is already on Cloudflare.

## Decision
Serve `website/public/` as static assets of a Cloudflare Worker (`website/wrangler.jsonc`). The Worker's only code redirects `www.linieno.com` to `linieno.com`. Security headers come from `website/public/_headers`. Deploys run through Cloudflare Workers Builds, connected to this repository: branches get preview versions, `main` deploys to production. `main` only accepts pull requests approved by the owner (GitHub ruleset).

## Consequences
- No servers to patch; free plan is enough.
- One platform for website and backend.
- No Cloudflare access key is stored in GitHub; Cloudflare manages the build credentials itself.
- Previews appear automatically for every branch.
- The approval gate is the ruleset on `main`, not a deploy button: it must stay in place.
- Considered and dropped: deploying from GitHub Actions with a stored Cloudflare key and approval environments (2026-12-31), because the key can't be limited to previews.
- Cloudflare Pages was not used: Cloudflare now directs new projects to Workers with static assets.
