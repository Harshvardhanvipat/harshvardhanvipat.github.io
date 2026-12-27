# 0005: Visual direction "systems terminal"

- **Status:** accepted
- **Date:** 2026-12-27

## Context
Three directions were mocked up and compared: A "systems terminal", B "editorial" and C "aurora".

## Options considered
1. **A: systems terminal.** Dark, monospace chrome, status-board metaphors. On-brand for a
   platform engineer, and it makes in-progress work look intentional. Risk: a familiar developer
   look, so the execution has to be excellent.
2. **B: editorial.** Light, serif, calm. Strongest for PM, but shows less front-end flair.
3. **C: aurora.** Dark gradients, heavy motion. A big first impression, but harder to keep fast and
   accessible, and close to common startup styles.

## Decision
A, chosen by the owner. It stands out through the working terminal, the career status board and
the site showing its own live status.

## Consequences
- Body copy uses a readable sans. Monospace is for chrome and data only.
- The dim "planned" colour must still meet AA contrast.
- Motion is minimal and disabled under `prefers-reduced-motion`.
