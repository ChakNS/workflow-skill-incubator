#!/usr/bin/env python3
"""Read-only local Agent Skill overlap scanner."""

from __future__ import annotations

import argparse
import re
from dataclasses import dataclass
from pathlib import Path


DEFAULT_ROOTS = [
    Path.home() / "AISkills",
    Path.home() / ".codex" / "skills",
    Path.home() / ".agents" / "skills",
    Path.home() / ".claude" / "skills",
]


@dataclass
class SkillHit:
    score: int
    name: str
    path: Path
    description: str
    matches: list[str]


def tokenize(text: str) -> set[str]:
    return {
        token.lower()
        for token in re.findall(r"[\w-]+", text, flags=re.UNICODE)
        if len(token) >= 2
    }


def frontmatter_field(text: str, field: str) -> str:
    match = re.search(rf"^{re.escape(field)}:\s*(.+)$", text, flags=re.MULTILINE)
    if not match:
        return ""
    value = match.group(1).strip()
    if (value.startswith('"') and value.endswith('"')) or (
        value.startswith("'") and value.endswith("'")
    ):
        value = value[1:-1]
    return value


def find_skill_files(roots: list[Path]) -> list[Path]:
    files: list[Path] = []
    for root in roots:
        if not root.exists():
            continue
        files.extend(path for path in root.rglob("SKILL.md") if path.is_file())
    return sorted(set(files))


def score_skill(path: Path, query_tokens: set[str]) -> SkillHit | None:
    try:
        text = path.read_text(encoding="utf-8", errors="replace")
    except OSError:
        return None

    name = frontmatter_field(text, "name") or path.parent.name
    description = frontmatter_field(text, "description")
    haystack = tokenize(f"{name} {description} {text[:8000]}")
    matches = sorted(query_tokens & haystack)
    if not matches:
        return None

    weighted = 0
    name_tokens = tokenize(name)
    description_tokens = tokenize(description)
    for token in matches:
        weighted += 3 if token in name_tokens else 0
        weighted += 2 if token in description_tokens else 0
        weighted += 1

    return SkillHit(
        score=weighted,
        name=name,
        path=path.parent,
        description=description,
        matches=matches,
    )


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("query", help="Rough workflow or skill idea to compare")
    parser.add_argument(
        "--roots",
        nargs="*",
        type=Path,
        default=DEFAULT_ROOTS,
        help="Skill roots to scan. Defaults to common local skill directories.",
    )
    parser.add_argument("--limit", type=int, default=12, help="Maximum hits to print")
    args = parser.parse_args()

    query_tokens = tokenize(args.query)
    if not query_tokens:
        parser.error("query must contain at least one searchable token")

    hits = [
        hit
        for path in find_skill_files(args.roots)
        if (hit := score_skill(path, query_tokens)) is not None
    ]
    hits.sort(key=lambda hit: (-hit.score, hit.name))

    print(f"Query tokens: {', '.join(sorted(query_tokens))}")
    print(f"Scanned roots: {', '.join(str(root) for root in args.roots)}")
    print(f"Hits: {len(hits)}")
    print()

    for hit in hits[: args.limit]:
        print(f"[{hit.score}] {hit.name}")
        print(f"Path: {hit.path}")
        if hit.description:
            print(f"Description: {hit.description}")
        print(f"Matches: {', '.join(hit.matches)}")
        print()

    return 0


if __name__ == "__main__":
    raise SystemExit(main())
