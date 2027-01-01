# harshvardhanvipat.github.io

Personal portfolio of Harshvardhan Vipat, Gen AI Senior Platform Engineer.

**Live:** https://harshvardhanvipat.github.io (not launched yet)
**Status:** M0 Foundations: docs and repo structure. See [the roadmap](docs/02-roadmap.md).

## Why this repo exists

It does two jobs:

1. **The site.** It shows recruiters and hiring managers what I build: AI platforms that let
   enterprise teams ship AI safely.
2. **The process.** Every feature goes from issue to PR to CI to release, with the vision, PRD,
   roadmap and decision records in `docs/`. The repo is itself a product-management work sample.

## Repo map

| Path | What lives there |
|---|---|
| `docs/` | Vision, PRD, roadmap, architecture, SDLC, content guide, ADRs (decision records), learning log |
| `src/` | The Astro site: `pages/`, `layouts/`, `components/`, `content/` and `data/` (career, projects, impact), `styles/`, `lib/` (terminal parser and helpers) |
| `public/` | Static files served as-is: self-hosted fonts, resume PDF, favicon |
| `tests/` | `unit/` (helpers, terminal parser) and `e2e/` (built-page checks: accessibility, links) |
| `worker/` | Cloudflare Worker that proxies and caches GitHub status data for the live widgets |
| `infra/cloudflare/` | Terraform for Cloudflare DNS, proxy and headers (milestone M3) |
| `.github/` | Issue and PR templates, CI and deploy workflows |

## Working rules

- Every change starts from an issue and lands through a PR with green CI.
- Every significant choice gets an ADR in `docs/adr/`.
- Public information and my own work only. Nothing confidential about any employer.
- No phone number and no secrets in the repo, ever.

## Stack

Astro + TypeScript, deployed to GitHub Pages by GitHub Actions. A Cloudflare Worker serves live
status data. See [docs/03-architecture.md](docs/03-architecture.md).

## Run it locally

```sh
fnm use            # Node version from .node-version
npm install
npm run dev        # http://localhost:4321
npm run check      # type check
npm run build      # static output in dist/
```

## Licence

Code is [MIT](LICENSE). Written content and resume material © Harshvardhan Vipat.
