#!/usr/bin/env python3
"""Check that every skill loads and that references between skills resolve."""
import pathlib
import re
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent / "skills"
NAMES = {p.name for p in ROOT.iterdir() if p.is_dir()}
REMOVED = {
    "poteto-mode", "poteto-help", "setup-pstack", "no-comments", "make-bot-ui", "automate-me",
    "sol-loop", "interrogate", "full-send", "full-stop", "reflect", "principle-type-system-discipline",
    "type-system-discipline", "codebase-design",
}
errors = []

for name in sorted(NAMES):
    skill = ROOT / name / "SKILL.md"
    if not skill.exists():
        errors.append(f"{name}: no SKILL.md")
        continue
    front = re.match(r"---\n(.*?)\n---\n", skill.read_text(), re.S)
    if not front:
        errors.append(f"{name}: no frontmatter")
        continue
    declared = re.search(r"^name: *(\S+)", front[1], re.M)
    if not declared or declared[1] != name:
        errors.append(f"{name}: name does not match the folder")
    if not re.search(r"^description: *\S", front[1], re.M):
        errors.append(f"{name}: no description")

for path in ROOT.rglob("*.md"):
    if "node_modules" in path.parts:
        continue
    where, text = path.relative_to(ROOT), path.read_text()
    prose = re.sub(r"```.*?```", "", text, flags=re.S)
    for link in re.findall(r"\]\((?!https?:|#|mailto:)([^)#\s]+)", prose):
        if "<" not in link and not (path.parent / link).exists():
            errors.append(f"{where}: broken link {link}")
    for ref in re.findall(r"\*\*(principle-[a-z-]+)\*\*", prose):
        if ref not in NAMES:
            errors.append(f"{where}: unknown principle {ref}")
    for ref in re.findall(r"(?:\*\*|`)/?([a-z]+(?:-[a-z]+)*)(?:\*\*|`)", prose):
        if ref in REMOVED:
            errors.append(f"{where}: refers to removed skill {ref}")
    for ref in re.findall(r"`(playbooks/[a-z-]+\.md)`", prose):
        if not (ROOT / "gl-mode" / ref).exists():
            errors.append(f"{where}: missing {ref}")

print("\n".join(errors) or f"{len(NAMES)} skills OK")
sys.exit(bool(errors))
