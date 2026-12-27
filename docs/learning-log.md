# Learning log

One entry per week: what I built, what failed, what I measured, what I'd change.

## Week 1 (from 2026-12-27)

- Chose the stack (Astro, ADR 0002), hosting (GitHub Pages, reusing the existing user-site repo,
  ADR 0003), a Cloudflare Worker for live status (ADR 0004) and the "systems terminal" visual
  direction (ADR 0005).
- Wrote the vision, PRD, roadmap, architecture, SDLC and content guide before any code.
- Learned: Cloudflare can't proxy a `github.io` address. Edge features need my own domain, so
  that became milestone M3. The site is built so the switch is configuration only.
