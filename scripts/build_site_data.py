#!/usr/bin/env python3
"""Build docs/prompts.json from prompts/*.md for the GitHub Pages interactive finder."""

from __future__ import annotations

import argparse
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
PROMPTS_DIR = ROOT / "prompts"
OUTPUT_FILE = ROOT / "docs" / "prompts.json"

PROMPT_BLOCK_RE = re.compile(
    r"^###\s+(?P<title>.+?)\n"
    r"\*\*Best for:\*\*\s*(?P<best_for>.+?)\n\n"
    r"```(?:text)?\n(?P<body>.+?)\n```",
    re.MULTILINE | re.DOTALL,
)
PLACEHOLDER_RE = re.compile(r"\[([^\[\]\n]{2,})\]")


def parse_prompts() -> list[dict[str, object]]:
    items: list[dict[str, object]] = []

    for md_file in sorted(PROMPTS_DIR.glob("*.md")):
        text = md_file.read_text(encoding="utf-8")
        h1_match = re.search(r"^#\s+(.+)$", text, flags=re.MULTILINE)
        category = (
            h1_match.group(1).replace(" Prompts", "").strip()
            if h1_match
            else md_file.stem.replace("-", " ").title()
        )

        for match in PROMPT_BLOCK_RE.finditer(text):
            title = match.group("title").strip()
            best_for = match.group("best_for").strip()
            body = match.group("body").strip()
            variables = list(dict.fromkeys(PLACEHOLDER_RE.findall(body)))
            slug = re.sub(r"[^a-z0-9]+", "-", f"{md_file.stem}-{title}".lower()).strip("-")

            items.append(
                {
                    "id": slug,
                    "category": category,
                    "source": f"prompts/{md_file.name}",
                    "title": title,
                    "best_for": best_for,
                    "prompt": body,
                    "variables": variables,
                }
            )

    return items


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument(
        "--check",
        action="store_true",
        help="Verify docs/prompts.json is up to date without modifying it.",
    )
    args = parser.parse_args()

    payload = json.dumps(parse_prompts(), indent=2, ensure_ascii=False) + "\n"

    if args.check:
        if not OUTPUT_FILE.exists() or OUTPUT_FILE.read_text(encoding="utf-8") != payload:
            print(
                "ERROR: docs/prompts.json is out of date. Run: python3 scripts/build_site_data.py",
                file=sys.stderr,
            )
            return 1
        print("OK: docs/prompts.json is up to date.")
        return 0

    OUTPUT_FILE.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_FILE.write_text(payload, encoding="utf-8")
    print(f"Wrote {OUTPUT_FILE.relative_to(ROOT)} ({len(parse_prompts())} prompts).")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
