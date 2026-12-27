# Project instructions for Claude

**Goal:** build Harshvardhan's portfolio site (Astro on GitHub Pages) through a visible SDLC, so
the repo doubles as a product-management work sample.
**Owner:** Gen AI Senior Platform Engineer, targeting AI platform engineering and AI product
management roles.

## Read first
- Design: `docs/superpowers/specs/2026-12-27-portfolio-design.md`
- Product docs: `docs/00-vision.md`, `docs/01-prd.md`, `docs/02-roadmap.md`
- What may be published: `docs/05-content-guide.md`

## Stack
- Astro + TypeScript (strict). JavaScript only in islands (terminal, live widgets).
- Cloudflare Worker (TypeScript, Wrangler) in `worker/`.
- GitHub Actions for CI and deploy to Pages. Terraform for Cloudflare from M3.

## Rules
- Work from an issue. One branch and one PR per issue: `feat/<n>-slug`, `fix/…`, `docs/…`.
  Conventional Commits.
- Propose the design first, then implement after the owner agrees.
- Explain what you change and why. The owner must be able to defend every file in an interview.
- Never put the phone number, secrets or confidential employer details in the repo.
- Content claims come from the resume or the owner. Never invent achievements or metrics.
- All content must be readable without JavaScript. Respect `prefers-reduced-motion`.
- Keep Lighthouse ≥ 95 and zero axe violations. CI enforces both.
- Every significant choice gets an ADR.
