# 0003: Host on GitHub Pages as a user site, ready for a custom domain

- **Status:** accepted
- **Date:** 2026-12-27

## Context
The owner wants GitHub Pages. A repo named `harshvardhanvipat.github.io` already exists (LICENSE,
README, one commit from 2025-08-13, legacy Pages build from `main`). A custom domain on Cloudflare
is planned later (M3).

## Options considered
1. **Reuse the existing user-site repo** and switch the Pages source to GitHub Actions.
2. Delete and recreate the repo: a clean slate, but it loses history for no gain.
3. Host on Cloudflare Pages: strong edge features, but it isn't what the owner asked for.

## Decision
Reuse `Harshvardhanvipat/harshvardhanvipat.github.io`, served at
`https://harshvardhanvipat.github.io`. Deploy with GitHub Actions (Pages source = Actions).

## Consequences
- Moving to a custom domain later is configuration only:
  1. Set Astro `site`.
  2. Set the custom domain in Pages settings.
  3. Add DNS records on Cloudflare (DNS-only until GitHub issues the certificate, then proxied).
  4. Add the domain to the Worker CORS allow-list.
- `github.io` redirects to the custom domain automatically, so shared links keep working.
