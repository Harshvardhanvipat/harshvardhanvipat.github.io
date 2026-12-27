# Open questions

Questions raised during design review (2026-12-27). Each has a **working assumption** that's used
until the owner answers. Nothing that depends on an unconfirmed assumption is published.

| # | Question | Working assumption | Blocks |
|---|---|---|---|
| 1 | Are the pipeline-failure triage agent and the runbook Q&A agent (Copilot Studio) personal projects, or employer tools? | Unknown. **Not shown on the site** until confirmed. If personal → projects section with status. If employer → outcome bullets in that career row. | M1 projects section |
| 2 | May Claude draft content that isn't on the resume ("lessons learned" lines, Agent Factory layer status) for the owner to confirm? | Yes. Drafts are marked in PRs and published only after confirmation (see content guide). | M1 career board |
| 3 | Who writes the docs, and how do reviews work? | Claude drafts the docs and the owner edits them into his own. CI is required to merge, with no approval required. Claude opens PRs; the owner merges every PR. | M0 branch protection |
| 4 | Is there a launch date or an active job search? | No hard deadline. Run the full process from M0. | Scope of M1 |
| 5 | Does the owner have a phone-free resume PDF to publish? | Not yet. The resume download button stays hidden until `public/resume.pdf` exists. | M1 resume download |
| 6 | Home page layout (design doc §7): any corrections? | Accepted as drafted. | M1 home page |
