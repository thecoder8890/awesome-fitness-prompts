#!/usr/bin/env python3
"""Validate prompt markdown files and README links for awesome-fitness-prompts."""

from __future__ import annotations

import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
PROMPTS_DIR = ROOT / "prompts"
README = ROOT / "README.md"

PROMPT_BLOCK_RE = re.compile(
    r"^###\s+(?P<title>.+?)\n"
    r"\*\*Best for:\*\*\s*(?P<best_for>.+?)\n\n"
    r"```(?:text)?\n(?P<body>.+?)\n```",
    re.MULTILINE | re.DOTALL,
)
PLACEHOLDER_RE = re.compile(r"\[[^\[\]\n]{2,}\]")
README_LINK_RE = re.compile(r"\((prompts/[^)]+\.md)\)")


def main() -> int:
    errors: list[str] = []
    seen_titles: dict[str, str] = {}
    total_prompts = 0

    if not PROMPTS_DIR.is_dir():
        print("ERROR: prompts/ directory not found.", file=sys.stderr)
        return 1

    prompt_files = sorted(PROMPTS_DIR.glob("*.md"))
    if not prompt_files:
        print("ERROR: No markdown files found in prompts/.", file=sys.stderr)
        return 1

    for md_file in prompt_files:
        text = md_file.read_text(encoding="utf-8")
        headings = re.findall(r"^###\s+(.+)$", text, flags=re.MULTILINE)
        matches = list(PROMPT_BLOCK_RE.finditer(text))

        if len(headings) != len(matches):
            errors.append(
                f"{md_file.name}: found {len(headings)} '###' headings but only "
                f"{len(matches)} properly formatted prompt blocks "
                "(requires '**Best for:**' followed by a fenced code block)."
            )

        for match in matches:
            total_prompts += 1
            title = match.group("title").strip()
            body = match.group("body").strip()
            title_key = title.lower()

            if title_key in seen_titles:
                errors.append(
                    f"{md_file.name}: duplicate prompt title '{title}' "
                    f"(already in {seen_titles[title_key]})."
                )
            else:
                seen_titles[title_key] = md_file.name

            if not PLACEHOLDER_RE.search(body):
                errors.append(
                    f"{md_file.name} -> '{title}': prompt body must include at least one "
                    "[bracketed placeholder]."
                )

            if len(body) < 120:
                errors.append(
                    f"{md_file.name} -> '{title}': prompt body is too short ({len(body)} chars); "
                    "add concrete coaching constraints."
                )

    readme_text = README.read_text(encoding="utf-8")
    linked_files = set(README_LINK_RE.findall(readme_text))
    actual_files = {f"prompts/{p.name}" for p in prompt_files}

    for missing in sorted(linked_files - actual_files):
        errors.append(f"README.md links to missing file: {missing}")

    for unlinked in sorted(actual_files - linked_files):
        errors.append(f"Prompt file not linked in README.md: {unlinked}")

    if errors:
        print("Validation failed:", file=sys.stderr)
        for err in errors:
            print(f"  - {err}", file=sys.stderr)
        return 1

    print(
        f"OK: {total_prompts} prompts validated across {len(prompt_files)} category files."
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
