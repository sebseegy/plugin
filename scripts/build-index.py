#!/usr/bin/env python3
"""Rebuild docs/SKILL-INDEX.md from every SKILL.md frontmatter. Run from the repo root:
   python3 scripts/build-index.py   (add --check to fail if a skill is malformed)"""
import os, re, sys
PLUGINS = ["monday-build", "client-delivery", "internal-pm"]
bad, out = [], ["# Skill index (generated - do not edit; run scripts/build-index.py)\n"]
total = 0
for p in PLUGINS:
    root = os.path.join(p, "skills")
    names = sorted(d for d in os.listdir(root) if os.path.isfile(os.path.join(root, d, "SKILL.md")))
    out.append(f"\n## {p} ({len(names)} skills)\n\n| Skill | What it does |\n|---|---|")
    for n in names:
        t = open(os.path.join(root, n, "SKILL.md"), encoding="utf8").read()
        m = re.match(r"---\n(.*?)\n---\n", t, re.S)
        fm = m.group(1) if m else ""
        nm = re.search(r"^name:\s*(.+)$", fm, re.M)
        d = re.search(r"^description:\s*(.*?)(?=^\w[\w-]*:|\Z)", fm, re.S | re.M)
        if not m or not nm or nm.group(1).strip().strip('"') != n or not d:
            bad.append(n)
        desc = re.sub(r"\s+", " ", d.group(1)).strip().lstrip(">|-").strip().strip('"') if d else ""
        first = re.split(r"(?<=[.!?])\s", desc, 1)[0]
        if len(first) > 170: first = first[:167].rsplit(" ", 1)[0] + "..."
        out.append(f"| `{p}:{n}` | {first.replace('|', '/')} |")
        total += 1
out.insert(1, f"\n{total} skills across {len(PLUGINS)} plugins.")
os.makedirs("docs", exist_ok=True)
open("docs/SKILL-INDEX.md", "w", encoding="utf8").write("\n".join(out) + "\n")
print(f"{total} skills indexed; malformed: {bad or 'none'}")
if "--check" in sys.argv and bad: sys.exit(1)
