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

## Consequences
- Node must be installed locally (version pinned in the repo).
- Content lives in typed data files shared by pages and the terminal.
- Performance stays high by default. JS is an explicit, reviewable choice per component.
