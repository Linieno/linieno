# ADR 0001 – Website on Cloudflare Workers with static assets

Date: 2026-12-31 · Status: accepted

## Context
linieno.com needs a fast, secure static site now, and the backend will run on Cloudflare later (architecture decision of 2026-11-21). The domain's DNS is already on Cloudflare.

## Decision
Serve `website/public/` as static assets of a Cloudflare Worker (`website/wrangler.jsonc`). The Worker's only code redirects `www.linieno.com` to `linieno.com`. Security headers come from `website/public/_headers`. Deploys run from GitHub Actions; the `preview` and `production` environments each require the owner's approval, so the Cloudflare key is never used without it.

## Consequences
- No servers to patch; free plan is enough.
- One platform for website and backend.
- Pull-request previews need the owner's approval because the Cloudflare key could otherwise deploy anything.
- Cloudflare Pages was not used: Cloudflare now directs new projects to Workers with static assets.
