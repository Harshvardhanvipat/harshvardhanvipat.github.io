# Vision

> Draft by Claude, for the owner to edit until it's his.

## Problem

Recruiters hiring for AI platform and AI product roles skim dozens of candidates. A resume says
*what* someone did. It can't show *how* they build or *how* they run a product. Most engineer
portfolios are either a static resume copy or a flashy page with nothing behind it.

## Idea

A portfolio that proves its own claims:

1. **The message:** I build the platforms that let enterprise teams ship AI safely, and I already do it
   in production (the Bunnings AI gateway, AKS disaster recovery with zero downtime, FinOps
   savings).
2. **The craft:** a fast, accessible, "systems terminal" site, with a working terminal, a career shown
   as a service status board, and live status of its own CI and deploys.
3. **The process:** the site is built like a product, through a vision, PRD, roadmap, tickets, PRs,
   CI gates and decision records, all public and linked from a "how this site was built" page.

## Users

| User | What they need in under 2 minutes |
|---|---|
| Recruiter | Role, headline impact numbers, contact, resume |
| Engineering interviewer | Real code, CI, tests, decisions they can probe |
| PM interviewer | Evidence of scoping, prioritising, measuring and shipping |

## What success looks like

- A recruiter finds who I am and how to reach me within 10 seconds.
- An interviewer opens the repo and finds a story worth asking about.
- The site scores ≥ 95 on Lighthouse in every category, with zero accessibility violations.
- Every change traces to an issue and a PR.

## Layers this project covers

1. Product: vision, PRD, metrics, roadmap
2. Front end: Astro, accessible interactive components, performance budgets
3. Platform: CI/CD, branch protection, GitHub Pages deploys
4. Edge: Cloudflare Workers, caching; later DNS, proxy, headers and Terraform
5. AI (M4): "ask my resume" through Cloudflare AI Gateway, with evals and cost controls
