# linieno.com

Static site served by a Cloudflare Worker.

| Path | What |
|---|---|
| `public/index.html` | Holding page |
| `public/privacy.html` | Privacy page |
| `public/404.html` | Shown for unknown addresses (status 404) |
| `public/assets/site.css` | All styles, including the animation timing |
| `public/assets/fonts/` | Inter (OFL), served from linieno.com |
| `public/assets/brand/` | Logo masters (all rights reserved) |
| `public/_headers` | Security headers |
| `src/worker.js` | Redirect from www to linieno.com |
| `wrangler.jsonc` | Cloudflare configuration |

## Rules
- No inline `style=""` and no `<script>`: the Content-Security-Policy forbids them. Animation delays live in `site.css`.
- Nothing loaded from other websites.
- The tagline width matches the logo at 20 px Inter Medium; change both together.

## Run locally
```sh
cd website/public && python3 -m http.server 8000
```
Then open http://localhost:8000 (the 404 page and the www redirect only work on Cloudflare).

## Deploy
Cloudflare Workers Builds is connected to this repository (root directory `website`):

- every branch other than `main` gets a preview version (`npx wrangler versions upload`; the `previews` block in `wrangler.jsonc` is only needed if Cloudflare's beta `wrangler preview` command is used instead), with its link shown on the pull request;
- merging to `main` deploys to linieno.com (`npx wrangler deploy`).

`main` accepts only pull requests approved by the owner, so going live always needs that approval.
