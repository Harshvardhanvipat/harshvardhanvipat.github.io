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

- Merge to `main` → `.github/workflows/deploy.yml` builds and deploys to GitHub Pages.
- The Pages source is **GitHub Actions**. It was switched from the legacy branch build on
  2026-12-28 with `gh api -X PUT repos/Harshvardhanvipat/harshvardhanvipat.github.io/pages -f build_type=workflow`.
- Deploys run one at a time and are never cancelled mid-publish. It can also be run by hand
  (`workflow_dispatch`).
- Milestone completion is noted in the roadmap and the learning log.

## Definition of done

Acceptance criteria met · CI green · docs updated if behaviour changed · works without JS and
with reduced motion · checked on mobile.

## Tracker setup (done 2026-12-27, issue #8)

- **Labels and milestones:** `area:*`, `type:*` and milestones M0–M4, created by
  `scripts/seed_tracker.py`.
- **Issues:** seeded from `docs/backlog.md` with
  `python3 scripts/seed_tracker.py docs/backlog.md` (`--dry` previews them). GitHub issue number =
  backlog ticket number + 1, because PR #1 came first.
- **Board:** [Portfolio site](https://github.com/users/Harshvardhanvipat/projects/3), linked to the
  repo:
  - `gh project create --owner Harshvardhanvipat --title "Portfolio site"`
  - `gh project link 3 --owner Harshvardhanvipat --repo Harshvardhanvipat/harshvardhanvipat.github.io`
  - Status options set to Backlog / Ready / In progress / In review / Done with the GraphQL
    `updateProjectV2Field` mutation.
  - Items added with `gh project item-add`.

### Applying the `main` ruleset

The ruleset lives in `.github/rulesets/protect-main.json`, so it's reviewed like code. Apply it
or update it with:

```sh
# create (first time)
gh api -X POST repos/Harshvardhanvipat/harshvardhanvipat.github.io/rulesets \
  --input .github/rulesets/protect-main.json
# update (later): find the id, then PUT
gh api repos/Harshvardhanvipat/harshvardhanvipat.github.io/rulesets --jq '.[] | "\(.id) \(.name)"'
gh api -X PUT repos/Harshvardhanvipat/harshvardhanvipat.github.io/rulesets/<id> \
  --input .github/rulesets/protect-main.json
# delete merged branches automatically
gh repo edit Harshvardhanvipat/harshvardhanvipat.github.io --delete-branch-on-merge
```

What it enforces: a PR is required, with 0 approvals (solo owner, and GitHub blocks
self-approval). Review conversations must be resolved. The `check` job from GitHub Actions
(app id 15368) must pass and the branch must be up to date. No force pushes, no deletion of
`main`, and no bypass, including for the owner.

**Order matters:** apply it only after PRs that predate `ci.yml` are merged. Otherwise their
required `check` never reports and they can't merge.
