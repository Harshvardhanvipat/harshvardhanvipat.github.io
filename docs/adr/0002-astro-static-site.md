# 0002: Build the site with Astro and TypeScript

- **Status:** accepted
- **Date:** 2026-12-27

## Context
The site must score ≥ 95 on Lighthouse, work without JavaScript, and still have rich interactive
pieces (a terminal, expandable status rows, live widgets). It's hosted as static files on GitHub
Pages.

## Options considered
1. **Astro + TypeScript.** Ships HTML by default and hydrates only interactive "islands". Typed
   content collections and data files. Needs Node and a build step.
2. **Plain HTML/CSS/JS.** No tooling, but shared layouts and components get messy, and it sends a
   weaker engineering signal.
3. **Next.js static export.** Well known, but ships far more JS than needed, and none of its server
   features work on Pages.
4. **Jekyll.** GitHub's built-in option. Dated, and poor for interactive components.

## Decision
Astro with strict TypeScript, built and deployed by GitHub Actions.

## Why not Next.js, in one line
For a logged-in, server-driven product I'd choose Next.js (or similar). This site is content plus
three small interactive pieces on a static host, and that's the case Astro is built for. Astro
can still use React inside an island if a component ever needs it.

## Ecosystem note
Cloudflare took over the Astro team in January 2026. Astro stays open source and MIT-licensed,
and Cloudflare uses it for its own developer docs. That fits this project's Cloudflare
direction (Workers in M2, edge in M3, AI Gateway in M4) without tying the site to Cloudflare
hosting. Source: https://www.cloudflare.com/press/press-releases/2026/cloudflare-acquires-astro-to-accelerate-the-future-of-high-performance-web-development/

## Consequences
- Node must be installed locally (pinned in `.node-version`, managed with fnm).
- Started on Astro 7.5 with the `strictest` TypeScript preset.
- Content lives in typed data files shared by pages and the terminal.
- Performance stays high by default. JS is an explicit, reviewable choice per component.
