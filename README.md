# Linieno

**The network, in view.** A public transport data platform for real-time departure boards and passenger information displays. In development.

## What's here

| Folder | Contents | Status |
|---|---|---|
| `website/` | linieno.com: holding page, privacy page | 0.1.0 – in review |
| `docs/` | Release notes, decision records (ADRs), QA checklist | |
| `tools/` | Checks used by the automated tests | |
| `.github/workflows/` | Checks, website preview and deploy | |

Coming next (specs in progress): the transit backend, the setup portal and the software for Linieno boards.

## How changes are made

Every change goes through a pull request: automated checks run, a preview is uploaded (after approval), the change is reviewed and merged, and going live needs a second approval in GitHub. Nothing reaches linieno.com without the owner's approval. See `docs/qa-checklist.md`.

## Website

See [`website/README.md`](website/README.md).

## Licences

- Code: MIT, see [`LICENSE`](LICENSE).
- The Linieno name, logos and brand assets are **not** covered by the MIT licence: all rights reserved. See [`NOTICE.md`](NOTICE.md).
- Inter font: SIL Open Font License 1.1, see `website/public/assets/fonts/OFL.txt`.

Linieno is an independent project and is not affiliated with any transport operator.
