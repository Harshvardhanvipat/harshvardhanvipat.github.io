# Roadmap

Each milestone matches a GitHub milestone. Tickets live on the GitHub Project board. The
proposed ticket list is in [backlog.md](backlog.md).

| Milestone | Outcome | Status |
|---|---|---|
| **M0 Foundations** | Repo, docs, Astro skeleton, CI, deploy pipeline, branch protection, board | In progress |
| **M1 Launch** | Visual system, home page, career status board, projects, terminal, 404, resume, how-this-was-built page (static data) | Planned |
| **M2 Live status** | Cloudflare Worker, live CI, deploy, commit and PR widgets, Lighthouse JSON, fallbacks | Planned |
| **M3 Custom domain + Cloudflare edge** | Domain on Cloudflare, proxy, security headers, Web Analytics, Terraform | Planned |
| **M4 Ask my resume** | Claude via Cloudflare AI Gateway, Turnstile, rate limits, eval set | Planned |

**Public launch** = M1 + M2. M1 may go public first if M2 slips. The widgets then show build-time
snapshots.

## Sequencing rationale

- **Foundations first** so every later change runs through CI and PRs. The process itself is part
  of the product.
- **Static before live.** M1 delivers all recruiter value without depending on the Worker.
- **Domain after launch.** The site is designed so the move is configuration only (ADR 0003).
- **AI last.** The chat needs a backend, cost controls and evals. It's the riskiest piece, and it builds
  on the M2 Worker and M3 edge setup.
