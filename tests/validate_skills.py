#!/usr/bin/env python3
"""Check every skill against the Agent Skills format and for personal data.

Usage: python3 tests/validate_skills.py
Exit status 0 when everything passes.
"""
import re
import sys
from pathlib import Path

REPO = Path(__file__).resolve().parent.parent
NAME = re.compile(r"^[a-z0-9]+(-[a-z0-9]+)*$")
ALLOWED_KEYS = {"name", "description", "license", "compatibility",
                "metadata", "allowed-tools", "disable-model-invocation"}
# Tool-specific syntax that would tie the skills to one assistant
# (checked in skills/ and policy/ only; the README may name these paths).
TOOL_SPECIFIC = [r"~/\.claude/CLAUDE\.md", r"\$ARGUMENTS", r"argument-hint",
                 r"scratchpad"]
FORBIDDEN = []
# Your own login, email, campus, ... one per line, kept OUTSIDE the repository
# so the list itself is never published.
PRIVATE = Path.home() / ".42-learning" / "private-words.txt"
if PRIVATE.is_file():
    FORBIDDEN += [re.escape(w.strip()) for w in
                  PRIVATE.read_text(encoding="utf-8").splitlines()
                  if w.strip() and not w.startswith("#")]
# Files that may mention forbidden words on purpose.
EXEMPT = {"tests/validate_skills.py"}


def frontmatter(text):
    m = re.match(r"---\n(.*?)\n---\n", text, re.S)
    if not m:
        return None
    keys = {}
    for line in m.group(1).splitlines():
        km = re.match(r"([A-Za-z-]+):\s*(.*)", line)
        if km:
            keys[km.group(1)] = km.group(2)
    return keys


def main():
    errors = []
    skills = sorted(p for p in (REPO / "skills").iterdir() if p.is_dir())
    for d in skills:
        f = d / "SKILL.md"
        if not f.is_file():
            errors.append(f"{d.name}: missing SKILL.md")
            continue
        fm = frontmatter(f.read_text(encoding="utf-8"))
        if fm is None:
            errors.append(f"{d.name}: no YAML frontmatter")
            continue
        name, desc = fm.get("name", ""), fm.get("description", "")
        if name != d.name:
            errors.append(f"{d.name}: name '{name}' != folder name")
        if not NAME.match(name) or len(name) > 64:
            errors.append(f"{d.name}: invalid name '{name}'")
        if not desc or len(desc) > 1024:
            errors.append(f"{d.name}: description empty or > 1024 chars")
        for k in fm:
            if k not in ALLOWED_KEYS:
                errors.append(f"{d.name}: unexpected frontmatter key '{k}'")
    for p in REPO.rglob("*"):
        rel = p.relative_to(REPO).as_posix()
        if not p.is_file() or rel.startswith(".git/") or rel in EXEMPT:
            continue
        try:
            text = p.read_text(encoding="utf-8")
        except UnicodeDecodeError:
            continue
        pats = list(FORBIDDEN)
        if rel.startswith(("skills/", "policy/")):
            pats += TOOL_SPECIFIC
        for pat in pats:
            for m in re.finditer(pat, text, re.I):
                line = text.count("\n", 0, m.start()) + 1
                errors.append(f"{rel}:{line}: forbidden '{m.group(0)}'")
    for e in errors:
        print("FAIL", e)
    print(f"{len(skills)} skills checked, {len(errors)} problem(s)")
    return 1 if errors else 0


if __name__ == "__main__":
    sys.exit(main())
