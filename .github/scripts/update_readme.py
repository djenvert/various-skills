#!/usr/bin/env python3
"""Regenerate the skills list in README.md from each SKILL.md frontmatter.

Only the text between the markers below is replaced; the rest of the README
is preserved. Standard library only (no PyYAML), no shell interpolation.

Usage:
    python .github/scripts/update_readme.py          # rewrite README if needed
    python .github/scripts/update_readme.py --check  # exit 1 if README is stale
"""

from __future__ import annotations

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
README = ROOT / "README.md"
START = "<!-- skills:start -->"
END = "<!-- skills:end -->"
SKIP_DIRS = {".git", ".github", "node_modules"}


def read_frontmatter(path: Path) -> dict[str, str]:
    """Return top-level scalar keys of a YAML frontmatter block."""
    lines = path.read_text(encoding="utf-8").splitlines()
    if not lines or lines[0].strip() != "---":
        return {}
    data: dict[str, str] = {}
    for line in lines[1:]:
        if line.strip() == "---":
            break
        if not line or line[0] in " \t#" or ":" not in line:
            continue  # nested keys, comments, list items
        key, _, value = line.partition(":")
        data[key.strip()] = unquote(value.strip())
    return data


def unquote(value: str) -> str:
    if len(value) >= 2 and value[0] == value[-1] and value[0] in "\"'":
        inner = value[1:-1]
        if value[0] == '"':
            inner = inner.replace('\\"', '"').replace("\\\\", "\\")
        else:
            inner = inner.replace("''", "'")
        return inner
    return value


def collect_skills() -> dict[str, list[tuple[str, str, str]]]:
    by_category: dict[str, list[tuple[str, str, str]]] = {}
    for skill_md in ROOT.rglob("SKILL.md"):
        rel = skill_md.relative_to(ROOT)
        if any(part in SKIP_DIRS for part in rel.parts):
            continue
        meta = read_frontmatter(skill_md)
        skill_dir = rel.parent
        name = meta.get("name") or skill_dir.name
        description = " ".join(meta.get("description", "").split())
        category = skill_dir.parts[0] if len(skill_dir.parts) >= 2 else "autres"
        link = skill_dir.as_posix() + "/"
        by_category.setdefault(category, []).append((name, link, description))
    return by_category


def render(by_category: dict[str, list[tuple[str, str, str]]]) -> str:
    out = [START, "## Skills", ""]
    if not by_category:
        out += ["_Aucun skill pour le moment._", ""]
    for category in sorted(by_category):
        out += [f"### {category}", ""]
        for name, link, description in sorted(by_category[category]):
            line = f"- [{name}]({link})"
            if description:
                line += f" : {description}"
            out.append(line)
        out.append("")
    out.append(END)
    return "\n".join(out)


def main() -> int:
    check_only = "--check" in sys.argv[1:]
    text = README.read_text(encoding="utf-8")
    if text.count(START) != 1 or text.count(END) != 1:
        print(f"README.md must contain exactly one {START} and one {END}.", file=sys.stderr)
        return 2
    start = text.index(START)
    end = text.index(END)
    if end < start:
        print("README.md markers are in the wrong order.", file=sys.stderr)
        return 2
    new_text = text[:start] + render(collect_skills()) + text[end + len(END):]
    if new_text == text:
        print("README.md already up to date.")
        return 0
    if check_only:
        print("README.md is out of date.", file=sys.stderr)
        return 1
    README.write_text(new_text, encoding="utf-8")
    print("README.md updated.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
