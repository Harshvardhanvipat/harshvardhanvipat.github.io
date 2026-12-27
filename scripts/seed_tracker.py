"""Seed labels, milestones, issues and a Project board from docs/backlog.md."""
import json, re, subprocess, sys

REPO = "Harshvardhanvipat/harshvardhanvipat.github.io"
OWNER = "Harshvardhanvipat"
BACKLOG = sys.argv[1]


def gh(*args, input=None):
    r = subprocess.run(["gh", *args], capture_output=True, text=True, input=input)
    if r.returncode != 0:
        raise SystemExit(f"gh {' '.join(args)} failed: {r.stderr}")
    return r.stdout.strip()


LABELS = {
    "area:site": ("1f883d", "The Astro site"),
    "area:worker": ("8250df", "Cloudflare Worker"),
    "area:docs": ("0969da", "Product and engineering docs"),
    "area:ci": ("bf8700", "CI/CD workflows"),
    "area:content": ("d4c5f9", "Copy and data from the resume"),
    "area:infra": ("cf222e", "Cloudflare / Terraform"),
    "type:feature": ("a2eeef", "New capability"),
    "type:bug": ("d73a4a", "Something is broken"),
    "type:chore": ("ededed", "Tooling, docs, housekeeping"),
}
MILESTONES = {
    "M0": ("M0 Foundations", "Repo, docs, Astro skeleton, CI, deploy, branch protection, board"),
    "M1": ("M1 Launch", "Visual system, home page, status board, projects, terminal, how-this-was-built"),
    "M2": ("M2 Live status", "Cloudflare Worker and live CI/deploy/commit widgets with fallbacks"),
    "M3": ("M3 Custom domain + Cloudflare edge", "Domain, DNS, proxy, headers, analytics, Terraform"),
    "M4": ("M4 Ask my resume", "Claude via Cloudflare AI Gateway, Turnstile, rate limits, evals"),
}


def labels_for(title):
    prefix = title.split(":")[0]
    out = set()
    if prefix.startswith("feat"):
        out.add("type:feature")
    else:
        out.add("type:chore")
    for key, label in [("site", "area:site"), ("worker", "area:worker"), ("content", "area:content"),
                       ("docs", "area:docs"), ("ci", "area:ci"), ("infra", "area:infra")]:
        if re.search(rf"\b{key}\b", prefix):
            out.add(label)
    if prefix == "test":
        out.add("area:worker")
    if prefix == "chore" and not (out - {"type:chore"}):
        out.add("area:ci")
    if title.startswith("chore: SEO"):
        out = {"type:chore", "area:site"}
    if title.startswith("chore: update site URL"):
        out = {"type:chore", "area:site", "area:worker"}
    return sorted(out)


# --- parse backlog
tickets, milestone = [], None
for line in open(BACKLOG):
    m = re.match(r"## (M\d)", line)
    if m:
        milestone = m.group(1)
        continue
    m = re.match(r"\| (\d+) \| (.+?) \| (.+?) \|\s*$", line)
    if m and milestone:
        tickets.append((int(m.group(1)), m.group(2).strip(), m.group(3).strip(), milestone))
print(f"parsed {len(tickets)} tickets")
assert len(tickets) == 32
if "--dry" in sys.argv:
    for n,t,ac,ms in tickets: print(n, ms, labels_for(t), t)
    raise SystemExit

# --- labels
existing = {l["name"] for l in json.loads(gh("label", "list", "-R", REPO, "--json", "name", "--limit", "200"))}
for name, (color, desc) in LABELS.items():
    if name not in existing:
        gh("label", "create", name, "-R", REPO, "--color", color, "--description", desc)
print("labels ok")

# --- milestones
ms_existing = {m["title"] for m in json.loads(gh("api", f"repos/{REPO}/milestones?state=all"))}
for key, (title, desc) in MILESTONES.items():
    if title not in ms_existing:
        gh("api", f"repos/{REPO}/milestones", "-f", f"title={title}", "-f", f"description={desc}")
print("milestones ok")

# --- issues
created = {}
for n, title, ac, ms in tickets:
    criteria = "\n".join(f"- [ ] {c.strip()}" for c in re.split(r"\.\s+(?=[A-Z`])", ac.rstrip(".")) if c.strip())
    body = (f"Seeded from `docs/backlog.md` (ticket {n}).\n\n## Acceptance criteria\n{criteria}\n\n"
            f"See the design: `docs/superpowers/specs/2026-12-27-portfolio-design.md`.")
    args = ["issue", "create", "-R", REPO, "--title", title, "--body", body,
            "--milestone", MILESTONES[ms][0]]
    for l in labels_for(title):
        args += ["--label", l]
    url = gh(*args)
    created[n] = url
    print(n, url)
json.dump(created, open(BACKLOG + ".created.json", "w"))
