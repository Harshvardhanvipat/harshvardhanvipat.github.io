# PRD v1: portfolio launch

> Draft by Claude, for the owner to edit until it's his. Full design:
> `docs/superpowers/specs/2026-12-27-portfolio-design.md`.

## Problem statement

Hiring teams for AI platform and AI product roles can't tell from a resume whether a candidate
builds and ships with discipline. I need a site that gets the right recruiters to contact me and
lets interviewers verify my claims by looking at real work and a real process.

## Users and jobs-to-be-done

| User | Job to be done | Today they... |
|---|---|---|
| Recruiter | Decide in under 2 minutes whether to reach out | Skim a PDF and LinkedIn |
| Engineering interviewer | Find concrete things to probe | Ask generic questions |
| PM interviewer | See how I scope, prioritise and measure | Rely on my telling them |

## Goals

- Home page in the "systems terminal" style: hero, impact, career status board, projects,
  how-this-was-built teaser, contact.
- **F1** "How this site was built" page: vision, PRD, roadmap, ADRs, board, merged PRs.
- **F2** A working terminal (`help`, `whoami`, `ls`, `cat resume`, `open`, `contact`, `status`),
  with normal navigation always available.
- **F3** Career as a service status board with expandable roles.
- **F4** The site shows its own status: CI, last deploy, Lighthouse scores.
- A Cloudflare Worker that serves live GitHub data with caching and fallbacks.

## Non-goals (v1)

- Custom domain and Cloudflare in front of the site (M3).
- "Ask my resume" AI chat (M4).
- Blog, CMS, contact form.

## Anti-goals

- Content reachable only by typing in the terminal.
- Slow, janky or inaccessible pages.
- Anything confidential about an employer, or the phone number, on the site.
- In-progress work that looks abandoned rather than intentional.

## Success metrics

| Metric | Target | How measured |
|---|---|---|
| Lighthouse (mobile), all four categories | ≥ 95 (performance target 100) | Lighthouse CI, fails the build |
| Accessibility violations | 0 | axe on built pages in CI |
| Home page weight, first load | < 150 KB transferred | Lighthouse budget |
| Changes traced to issue + PR | 100% | Board and PR history |
| Contact clicks and resume downloads per visit | Baseline after M3 | Cloudflare Web Analytics (M3) |

## Risks and open questions

| Risk | Mitigation |
|---|---|
| The terminal hurts usability for recruiters | Terminal is optional. All content is in normal pages. Tested on mobile. |
| GitHub API limits or Worker outage break widgets | Edge cache, plus a build-time snapshot as fallback |
| Overclaiming or leaking employer detail | Content guide (`05-content-guide.md`). Every claim traces to the resume or owner. |
| The process becomes theatre and slows delivery | Lightweight templates. One PR per issue. CI does the gatekeeping. |

Open questions are tracked in [open-questions.md](open-questions.md).

## Roadmap

See [02-roadmap.md](02-roadmap.md).
