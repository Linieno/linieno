# QA checklist

Extend this list whenever a bug is found (policy: `claude/dev-release-policy.md` §6).

## Website – before going live
- [ ] Automated checks green (links, outside requests, inline styles/scripts, HTML validation).
- [ ] Cloudflare preview link (on the pull request) opened on a phone and a computer.
- [ ] Logo, tagline, headline, text, email and disclosure fade in once, element by element.
- [ ] Network draws, stops appear, holds ~3 s, disappears, repeats.
- [ ] With "reduce motion" on (macOS: Accessibility → Display; iPhone: Accessibility → Motion): everything visible and still.
- [ ] Tagline as wide as the logo.
- [ ] `/privacy` loads; `/does-not-exist` shows the "page not found" page with status 404.
- [ ] `https://www.linieno.com` redirects to `https://linieno.com`.
- [ ] Response headers include Content-Security-Policy and Strict-Transport-Security; the browser console shows no errors.
- [ ] hello@linieno.com link opens a new email.
