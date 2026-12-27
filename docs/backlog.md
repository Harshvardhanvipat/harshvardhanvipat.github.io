# Backlog (proposed tickets)

The seed list for GitHub Issues. Once the issues are created on GitHub, the board becomes the
source of truth and this file is kept only as the initial plan.

**Seeded 2026-12-27.** GitHub issue number = ticket number + 1 (PR #1 came first). Board:
https://github.com/users/Harshvardhanvipat/projects/3

## M0 Foundations

| # | Ticket | Acceptance criteria |
|---|---|---|
| 1 | docs: foundations (vision, PRD, roadmap, architecture, SDLC, content guide, ADRs 0001–0005) | Files exist in `docs/`, the owner has reviewed them, PR merged |
| 2 | chore: install Node and pin its version | Node LTS installed with a version manager. `.nvmrc` or `.node-version` committed. |
| 3 | feat(site): Astro skeleton with strict TypeScript | `npm run dev`/`build` work. `astro check` passes. Base layout, placeholder home page. |
| 4 | ci: PR checks workflow | Types, lint, format, unit tests and build run on every PR. Always runs (no path-filter deadlock). |
| 5 | ci: deploy to GitHub Pages | Merge to `main` deploys. Pages source switched to GitHub Actions. The legacy build is gone. |
| 6 | chore: protect `main` | Ruleset: PR required, CI required and up to date, no force push or deletion |
| 7 | chore: issue labels, milestones M0–M4, Project board | Created with `gh`. Commands recorded in `docs/04-sdlc.md`. |

## M1 Launch

| # | Ticket | Acceptance criteria |
|---|---|---|
| 8 | feat(site): design tokens and self-hosted fonts | Colours, type scale, spacing as CSS variables. Fonts subset and self-hosted. AA contrast verified. |
| 9 | feat(content): typed data files from the resume | profile, impact, career and projects in `src/data/`, typed. No phone number. Drafted lines marked. |
| 10 | feat(site): home hero and impact section | `whoami` hero, status pill, resume and contact buttons, four impact stats. Works without JS. |
| 11 | feat(site): career status board (F3) | Rows per role. Expandable with keyboard. Earlier roles grouped. Stacks on mobile. |
| 12 | feat(site): projects section and Agent Factory page | Layer checklist, links. Lightweight redrawn diagram. |
| 13 | feat(site): terminal (F2) | Commands per the PRD, history, tab completion, Esc closes, `aria-live`, mobile chips. Parser unit-tested. |
| 14 | feat(site): 404 as `command not found` | Styled 404 with links home |
| 15 | feat(site): how-this-was-built page (F1, static) | Vision/PRD summary, roadmap, ADR list, board link, process diagram |
| 16 | feat(site): contact and footer | Email, LinkedIn, GitHub, off-duty cricket line |
| 17 | content: phone-free resume PDF | `public/resume.pdf` added. Download button shown. |
| 18 | ci: accessibility, links and Lighthouse gates | axe, link check and Lighthouse CI with budgets fail the build when breached |
| 19 | chore: SEO and sharing | Meta tags, Open Graph image, sitemap, robots, favicon |

## M2 Live status

| # | Ticket | Acceptance criteria |
|---|---|---|
| 20 | feat(worker): GitHub status proxy | Endpoints per architecture doc. Repo allow-list. CORS allow-list. Cache ~5 min, stale-if-error. Unit tests. |
| 21 | ci(worker): test and deploy with Wrangler | Tests on PR. Deploy on merge when `worker/` changes. Token in Actions secrets. |
| 22 | feat(site): site status strip (F4) | CI, last deploy, Lighthouse scores from the build JSON. Falls back to a snapshot with "as of". |
| 23 | feat(site): live commits and PRs widgets | Used on the Agent Factory and how-this-was-built pages. Falls back to a snapshot. |
| 24 | feat(site): terminal `status` command | Reads the same Worker data |

## M3 Custom domain + Cloudflare edge

| # | Ticket | Acceptance criteria |
|---|---|---|
| 25 | infra: buy domain and set up Cloudflare DNS with Terraform | Domain live over HTTPS. `github.io` redirects to it. |
| 26 | infra: proxy, security headers, Web Analytics | Headers verified. Analytics collecting. All as Terraform. |
| 27 | chore: update site URL and Worker CORS | Config-only change. No broken links. |

## M4 Ask my resume

| # | Ticket | Acceptance criteria |
|---|---|---|
| 28 | docs: PRD and ADR for "ask my resume" | Scope, risks, cost cap, eval plan agreed |
| 29 | feat(worker): chat endpoint via Cloudflare AI Gateway → Claude | Key in secrets. Logging, caching and a spend cap in AI Gateway. |
| 30 | feat(worker): Turnstile and rate limiting | Abuse tests pass |
| 31 | test: eval set for answer quality | 30+ questions, scored, run in CI |
| 32 | feat(site): chat UI and terminal `ask` command | Accessible. Clear "AI answer" labelling. |
