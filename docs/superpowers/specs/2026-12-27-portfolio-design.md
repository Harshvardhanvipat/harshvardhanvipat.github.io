# Portfolio site — design

**Date:** 2026-12-27 · **Owner:** Harshvardhan Vipat · **Status:** approved to start 2026-12-27; open items in `docs/open-questions.md`

## 1. Intent and why

A personal portfolio site that does two jobs at once:

1. **Gets recruiters to contact Harshvardhan** for AI platform engineering or AI product
   management roles.
2. **Is itself the evidence.** The site's polish proves web craft. Its repo, built through a
   full SDLC (vision → PRD → tickets → PRs → CI → release), is a product-management work
   sample.

**Narrative:** not "moving into AI". He already runs AI platforms in production: as Gen AI
Senior Platform Engineer at Bunnings he built the enterprise AI gateway (Azure OpenAI via
Microsoft Foundry, Google Vertex AI, Claude via Azure API Management with Entra ID). The
message is: *"I build the platforms that let enterprise teams ship AI safely, and here is what
I'm building next."* Agent Factory is one project among several, **not the centrepiece**.

Source of truth for content: the current resume (kept outside the repo, because it contains the phone number) and the `agent-factory` repo (`github.com/Harshvardhanvipat/agent-factory`).

## 2. Audience

- **Recruiters / hiring managers** (primary): skim in under 2 minutes, need role, impact
  numbers, and contact fast. Must never be forced to type in the terminal.
- **Engineering interviewers**: will open the repo, read PRs, CI, decision records.
- **PM interviewers**: will look at the "how this site was built" page, PRD, roadmap, board.

## 3. Goals, non-goals, anti-goals

**Goals (v1 launch)**
- Home page in visual direction **A, "systems terminal"** (see §6) with: hero, impact numbers,
  career status board, projects, "how this site was built" teaser, contact.
- Stand-out features 1–4 (§7).
- A Cloudflare Worker that serves live GitHub status data (§8).
- The whole build run as a visible SDLC (§9).
- Lighthouse ≥ 95 in every category on mobile (target 100 for performance); zero axe
  accessibility violations; WCAG 2.1 AA.

**Non-goals (v1)**
- Custom domain and Cloudflare in front of the site: next milestone (§10).
- "Ask my resume" AI chat: the milestone after that (§10).
- Blog / CMS. Content lives in data files in the repo.
- Contact form. Use mailto + LinkedIn.

**Anti-goals (a failure even if it works)**
- A recruiter can't find who he is and how to contact him within ~10 seconds.
- The terminal gimmick gets in the way: content only reachable by typing, or broken on mobile.
- Slow, janky or inaccessible. A portfolio about platform quality that scores badly on
  Lighthouse undermines the whole pitch.
- Publishing anything confidential about an employer, or the phone number.
- "Under construction" energy: in-progress work must look intentional (status, log), not
  unfinished.

## 4. Constraints

- **Hosting:** GitHub Pages, user site. Repo **`Harshvardhanvipat/Harshvardhanvipat.github.io`**,
  served at `https://harshvardhanvipat.github.io`. Static output only.
- **Existing repo (builder's call, recorded):** `Harshvardhanvipat/harshvardhanvipat.github.io`
  already exists. It holds only a LICENSE, a README and one "Initial commit" from 2025-08-13,
  with a legacy Pages build from `main` at `/`. **Reuse it.** Clone it into the local folder,
  and switch the Pages source to GitHub Actions in M0. Don't delete or recreate it.
- **Local folder:** `~/Documents/github/my-portfolio` (the folder name can stay; the GitHub
  repo name is what matters).
- **Privacy:** no phone number anywhere on the site or in the repo. Contact = email
  (vipat.harshvardhan@gmail.com), LinkedIn (linkedin.com/in/hvipat), GitHub.
- **Employer content:** only what's already on the public resume, described at the level of
  scale, responsibility and outcome. No internal names, diagrams or code. Same rule as
  agent-factory: public data and his own work only.
- **Secrets:** none in the repo. A GitHub token, if the Worker needs one, is a Worker secret.
- **Tooling:** Node is not installed on the machine yet. It must be installed (a version
  manager is the builder's call), with the version pinned in the repo.
- **Domain migration readiness:** the site URL lives in exactly one config value (Astro
  `site`). The Worker's allowed origins are configuration. All internal links are relative.
  Switching to a custom domain must need no code changes.
- **Motion:** respect `prefers-reduced-motion`. Animations are small (cursor blink, typing,
  status pulses).
- **Works without JavaScript:** all content is in the HTML. The terminal and live widgets are
  progressive enhancements.

## 5. Approaches considered

| Approach | Trade-off | Decision |
|---|---|---|
| **Astro + TypeScript, built and deployed by GitHub Actions** | Ships plain HTML by default and adds JS only for the "islands" (terminal, live widgets), so near-perfect Lighthouse is achievable. Content as typed data files. Needs Node and a build step. | **Chosen** |
| Plain HTML/CSS/JS, no build | Nothing to install, but the terminal, status board and shared layouts get messy without components, and it sends a weaker engineering signal. | Rejected |
| Next.js static export | Recognisable name, but sends far more JS than needed, makes Lighthouse 100 harder, and none of its server features work on Pages. | Rejected |
| Jekyll (GitHub native) | Dated, and poor at interactive pieces. | Rejected |

Hosting alternative considered: Cloudflare Pages/Workers static assets. Rejected for v1
because the user wants GitHub Pages. Cloudflare comes in as Workers now and as edge/DNS later.

## 6. Visual direction: A, "systems terminal"

Reference mockup: `.superpowers/mockups/visual-directions.html` (section A).

- Dark background (~`#0b0f0c`) with a faint green grid. Accent green (~`#5dff9a`), amber for
  "in progress", dim green-grey for "planned".
- Monospace (JetBrains Mono or similar) for chrome, prompts, labels and data; a clean sans
  (Inter or similar) for large headlines and body copy, so it stays readable.
- Fonts self-hosted (no third-party font requests), subset, `font-display: swap`.
- The nav looks like paths (`./work`, `./projects`, `./log`, `./contact`) but behaves as normal
  links.
- Contrast must pass AA, including the dim "planned" colour.
- Fully responsive. On phones the status-board rows stack cleanly.

## 7. Content and features

### Home page (top to bottom)

```
$ whoami
Gen AI Senior Platform Engineer.
I build the platforms that let enterprise teams ship AI safely.
[ status: building agent-factory ● ]            [ resume ] [ contact ]

── impact ──────────────────────────────────────────────
 0 downtime     AKS disaster recovery, Melbourne ↔ Sydney
 ~30%           Log Analytics cost cut (PointsBet)
 20%            faster feature releases via GitOps
 minutes        not hours: AI-assisted incident response

── career ─────────── shown like a service status board
 ● bunnings           ai-gateway · aks-dr          2026–now
 ● chemist-warehouse  dbt + snowflake as code      2025–26
 ● pointsbet          aks · gitops · finops        2022–25
 ○ pwc · platformer · 4pi                          2018–22

── projects ────────────────────────────────────────────
 agent-factory · pipeline-triage agent · runbook Q&A agent

── how this site was built ──── PRD · tickets · PRs · CI
── contact ─────────────── email · linkedin · github
   off-duty: club cricket at Sunbury CC, birthplace of the Ashes
```

User accepted this layout implicitly (no corrections). Confirm during the plan review.

### Feature 1: "How this site was built" page (`/how-this-was-built`)

The PM work sample, made visible:
- The site's own vision, PRD summary and success metrics, linking to the full docs in the repo.
- Roadmap by milestone, with status.
- Decision records (ADRs) listed with one-line summaries.
- A link to the GitHub Project board.
- Recently merged PRs and the current CI and Lighthouse status (from the Worker, §8).
- A short "process" diagram: issue → branch → PR → CI checks → review → merge → deploy.

### Feature 2: working terminal

- Opens via a visible "terminal" button and a keyboard shortcut (`` ` `` or `/`, builder's
  call; must not clash with browser or screen-reader shortcuts).
- Commands (minimum): `help`, `whoami`, `ls` / `ls projects`, `cat resume`, `open <section>`,
  `contact`, `status` (live site status from §8), `clear`, `exit`. Unknown commands give a
  friendly `command not found, try 'help'`. Tab completion and command history (↑/↓).
- All terminal output comes from the same content data as the pages, so nothing is
  duplicated.
- Accessibility: focus trapped while open, Esc closes, output announced via `aria-live`, usable
  on mobile (on-screen suggestions as tappable chips).
- The 404 page is styled as `command not found` with links home.

### Feature 3: career as a status board

- Each role is a "service" row: status dot (current = live green, past = completed), company,
  2–3 tags, dates.
- Expanding a row (button, keyboard-accessible) shows the role summary, 3–4 achievement
  bullets from the resume, and a "lessons learned" line styled as a resolved incident (for
  example PointsBet: "major outage → centralised ingress logging in one week").
- Earlier roles (PwC, Platformer, 4Pi) are grouped and collapsed.
- A separate `/work` page isn't needed in v1 if the expanded rows carry the detail. Builder's
  call.

### Feature 4: the site shows its own status

- A compact "site status" strip (footer or `/how-this-was-built`): latest CI run on `main`
  (pass/fail, time), last deploy (commit SHA linked, time ago), Lighthouse scores of the
  current build.
- CI and deploy status come live from the Worker (§8).
- Lighthouse scores come from Lighthouse CI in the pipeline, written to a JSON file in the
  build, so they always describe the deployed build.
- If the Worker is unreachable, show the build-time snapshot with "as of <build time>". Never a
  spinner forever or a broken widget.

### Projects section

- **Agent Factory**: one-line pitch, status ("in progress, week N"), layer checklist from its
  vision doc (product, application, evals, platform, security, observability, enablement, each
  marked shipped / in progress / planned), latest commits (Worker), link to the repo. A
  detail page with a redrawn, lightweight version of its architecture diagram.
- **Pipeline-failure triage agent** and **Runbook Q&A agent**: listed from the resume. Each
  has a link only if a public repo exists. Otherwise a short description and a status.
- Project data is a typed data file, so adding a project means adding an entry.

### Resume download

- `/resume.pdf`, a phone-free version of the current resume. The user supplies the file, or it
  stays a ticket until he does. The button is hidden until the file exists.

## 8. Cloudflare Worker: GitHub status proxy

- **Why:** the browser calling the GitHub API directly hits the 60-requests-an-hour limit per
  visitor IP, and can't hold a token. The Worker caches and shapes the data.
- **Endpoints (read-only, JSON):** `/status/site` (latest workflow run on `main` and latest
  Pages deploy for the portfolio repo); `/status/repo/:name/commits` (latest N commits); and
  `/status/repo/:name/pulls` (recently merged PRs). `:name` is restricted to an allow-list
  (the portfolio repo and agent-factory).
- **Caching:** cache responses at the edge for ~5 minutes (Cache API), with a
  stale-if-error fallback.
- **Security:** CORS allow-list from config (`https://harshvardhanvipat.github.io` and
  localhost for dev; the custom domain is added later). GET only. Optional fine-grained,
  read-only, public-repo GitHub token as a Worker secret.
- **Hosted on** the free `*.workers.dev` subdomain. The URL is in site config.
- **Code location:** `worker/` in the same repo, TypeScript, with unit tests. Deployed with
  Wrangler from GitHub Actions on merge when `worker/` changes. The Cloudflare API token is a
  GitHub Actions secret.
- **Cloudflare account:** the user creates or uses his own account and the API token. This is a
  manual setup step to document in the plan.

## 9. SDLC: how the work is run

Mirrors the agent-factory discipline, and is shown publicly as part of the PM sample.

- **Docs in the repo (`docs/`):** `00-vision.md`, `01-prd.md` (problem, users, goals,
  non-goals, success metrics, risks), `02-roadmap.md`, `adr/` (decision records: Astro,
  hosting, Cloudflare Worker, visual direction, and so on), `learning-log.md`.
- **GitHub Issues:** templates for feature, bug, chore. Every change starts from an issue with
  acceptance criteria.
- **GitHub Project board:** Backlog → Ready → In progress → In review → Done. Labels by area
  (site, worker, docs, ci, content).
- **Milestones:** see §10.
- **Branching:** short-lived branches `feat/<issue>-slug`, `fix/…`, `docs/…`. Conventional
  Commits.
- **PRs:** template with linked issue, what and why, screenshots for UI, a checklist (tests,
  docs updated, accessibility checked). One PR per issue where practical.
- **CI on every PR:** install with a lockfile; type check (`astro check`); lint and format;
  unit tests (site utilities, terminal command parser, Worker); build; accessibility checks
  (axe on built pages); broken-link check; Lighthouse CI with budgets that fail the build
  below the thresholds in §3. Worker tests run on Worker changes.
- **Branch protection:** ruleset on `main`, with PR required, CI required and up to date, no
  force push.
- **Deploy:** GitHub Actions builds and deploys to Pages on merge to `main` (Pages source =
  GitHub Actions).
- **The GitHub repo, board and labels are created with `gh`** where possible, and the steps
  are recorded so they can be repeated.

## 10. Roadmap

| Milestone | Scope |
|---|---|
| **M0 Foundations** | Repo, Astro skeleton, CI, deploy pipeline, branch protection, docs (vision, PRD, roadmap, first ADRs), issue templates, board |
| **M1 Launch (v1)** | Visual system, home page sections, career status board, projects (Agent Factory detail page), terminal, 404, resume download, how-this-was-built page with static content |
| **M2 Live status** | Cloudflare Worker, live CI/deploy/commit/PR widgets, Lighthouse JSON, fallbacks |
| **M3 Custom domain + Cloudflare edge** | Buy domain, DNS on Cloudflare, proxy, security headers, Web Analytics, Cloudflare config as Terraform, Worker CORS update |
| **M4 Ask my resume** | Chat Worker using Claude through Cloudflare AI Gateway (logging, caching, cost caps), Turnstile and rate limiting, eval set for answer quality |

M1 and M2 together make the "v1 public launch". The builder may ship M1 publicly first if M2
slips; widgets then show static snapshots.

## 11. Success metrics

- Lighthouse (mobile) ≥ 95 in all four categories, enforced in CI.
- Zero axe violations on all pages, enforced in CI.
- Home page under ~150 KB transferred on first load, excluding the resume PDF (builder sets
  the exact budget).
- Every merged change traces to an issue and a PR (checked by eye at launch).
- Later, with analytics (M3): resume downloads and contact clicks per visit.

## 12. Left to the builder

- Astro version, integrations, CSS approach (plain CSS / CSS modules / Tailwind), test runner,
  lint tools, Node version manager.
- Exact colours, type scale, spacing, animation details within §6.
- Terminal shortcut key and extra easter-egg commands.
- Whether `/work` exists as a separate page.
- Exact copy wording (based on the resume, reviewed by the user in PRs).
- Exact performance budget numbers beyond §11.
