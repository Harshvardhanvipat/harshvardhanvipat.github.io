# How work gets done (SDLC)

This repo is run like a small product team of one. The process is deliberately visible, because
it's part of what the site shows.

## Flow

```
idea → issue (template, acceptance criteria) → board: Backlog → Ready → In progress
     → branch feat/<n>-slug → PR (template, linked issue) → CI green → merge → auto deploy
     → board: Done → learning-log entry if something was learned
```

## Issues

- Templates: **feature**, **bug**, **chore** (`.github/ISSUE_TEMPLATE/`).
- Every issue has acceptance criteria that the PR is checked against.
- Labels: `area:site`, `area:worker`, `area:docs`, `area:ci`, `area:content`, `area:infra`, plus
  `type:feature`, `type:bug`, `type:chore`.
- Each issue belongs to a milestone (M0–M4).

## Branches and commits

- Short-lived branches: `feat/<issue>-slug`, `fix/<issue>-slug`, `docs/<slug>`, `chore/<slug>`.
- [Conventional Commits](https://www.conventionalcommits.org): `feat(site): …`, `fix(worker): …`.

## Pull requests

- Use the PR template: linked issue, what and why, screenshots for UI changes, checklist.
- One PR per issue where practical. Keep them small.
- **Merge rule:** passing CI is required. A human approval is not required, because the owner is
  the only maintainer and GitHub doesn't allow self-approval. The owner merges every PR.

## CI gates (every PR)

| Gate | Tool (builder's call) |
|---|---|
| Types | `astro check`, `tsc` |
| Lint and format | ESLint + Prettier (or Biome) |
| Unit tests | Vitest |
| Build | `astro build` |
| Accessibility | axe on built pages |
| Links | broken-link check on built pages |
| Performance | Lighthouse CI with budgets: ≥ 95 all categories |
| Worker | Worker unit tests when `worker/` changes |

## Branch protection

A ruleset on `main` requires a PR, requires the CI checks to pass and be up to date, and blocks
force pushes and deletion.

## Releases

- Merge to `main` → Actions builds and deploys to GitHub Pages.
- Milestone completion is noted in the roadmap and the learning log.

## Definition of done

Acceptance criteria met · CI green · docs updated if behaviour changed · works without JS and
with reduced motion · checked on mobile.
