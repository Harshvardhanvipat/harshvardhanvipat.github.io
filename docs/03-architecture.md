# Architecture

```
                 ┌────────────────────── GitHub ──────────────────────┐
  issue → PR ──▶ │ Actions CI: check · lint · test · build · axe ·    │
                 │ links · Lighthouse CI ──▶ deploy to GitHub Pages   │
                 └──────────────┬─────────────────────────────────────┘
                                │ static HTML/CSS (+ small JS islands)
  visitor ──────────────────────▼
  browser ── harshvardhanvipat.github.io
        │
        └── fetch /status/* ──▶ Cloudflare Worker (workers.dev)
                                 · edge cache ~5 min, stale-if-error
                                 · CORS allow-list, GET only
                                 └──▶ GitHub REST API (read-only, public data)
```

## Site (Astro)

- **Pages:** `/` (home), `/projects/agent-factory`, `/how-this-was-built`, `/404`. `/work` is
  optional.
- **Content as data:** `src/data/` holds typed files for profile, impact, career, projects and
  roadmap. Pages and the terminal both read from them, so nothing is duplicated.
- **Islands:** the terminal (F2), the expanding status-board rows (F3) and the live status widgets
  (F4). Everything else ships as zero-JS HTML.
- **Config:** the site URL lives only in Astro `site`. The Worker URL is in one config value.
  Links are relative.
- **Build-time data:** Lighthouse CI writes a scores JSON into the build. A build-time snapshot of
  GitHub status serves as the widget fallback.

## Worker (`worker/`)

- Endpoints: `/status/site`, `/status/repo/:name/commits` and `/status/repo/:name/pulls`.
  `:name` must be on an allow-list.
- Cloudflare Cache API, ~5 min TTL, stale-if-error.
- Optional read-only GitHub token as a Worker secret.
- Deployed with Wrangler from Actions when `worker/` changes.

## Later

- **M3:** domain DNS on Cloudflare, proxied to GitHub Pages, with headers, Web Analytics and
  Terraform in `infra/cloudflare/`.
- **M4:** chat Worker → Cloudflare AI Gateway → Claude API, with Turnstile and rate limits.

Decisions: see `adr/`.
