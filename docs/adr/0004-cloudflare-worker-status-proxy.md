# 0004: Serve live GitHub status through a Cloudflare Worker

- **Status:** accepted
- **Date:** 2026-12-27

## Context
The site shows its own CI status, last deploy, and recent commits and PRs (F4, F1). Calling the
GitHub API from the browser hits the unauthenticated limit of 60 requests an hour per visitor IP,
and a token can't be kept secret in a static site. The owner also wants hands-on Cloudflare
experience.

## Options considered
1. **Browser → GitHub API directly.** Simplest, but rate-limited and fragile.
2. **Build-time only.** Fetch at build and rebuild on a schedule. No runtime dependency, but the
   data is stale between builds and there's nothing live.
3. **Cloudflare Worker proxy.** It caches at the edge, can hold a read-only token as a secret, and
   shapes the responses. Free tier, `workers.dev` subdomain.

## Decision
A small TypeScript Worker with read-only endpoints and a repo allow-list. It caches for ~5 minutes
with stale-if-error. A build-time snapshot (option 2) serves as the fallback when the Worker is
unreachable.

## Consequences
- A second deployable unit, with its own tests and deploy job (Wrangler from Actions).
- Needs a Cloudflare account and an API token stored as a GitHub Actions secret.
- It lays the foundation for M4, where a Worker fronts the Claude API through Cloudflare AI Gateway.
