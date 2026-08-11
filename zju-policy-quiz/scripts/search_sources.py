#!/usr/bin/env python
"""Search bundled ZJU policy source texts.

Examples:
  python scripts/search_sources.py "休学" "最长修业年限"
  python scripts/search_sources.py --source status "保留入学资格"
  python scripts/search_sources.py --source discipline --context 3 "严重警告以上处分"
"""

from __future__ import annotations

import argparse
import re
from pathlib import Path


SOURCE_ALIASES = {
    "academic": [
        "01-medicine-pharmacy-academic-norms.txt",
        "04-agriculture-academic-norms.txt",
        "05-engineering-academic-norms.txt",
        "06-science-academic-norms.txt",
        "07-social-sciences-academic-norms.txt",
        "08-humanities-academic-norms.txt",
    ],
    "status": ["02-graduate-student-status-management.txt"],
    "discipline": ["03-student-disciplinary-measures.txt"],
}


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description="Search ZJU policy quiz sources.")
    parser.add_argument("terms", nargs="+", help="Literal search terms, or regex patterns with --regex.")
    parser.add_argument(
        "--source",
        choices=["all", "academic", "status", "discipline"],
        default="all",
        help="Limit search to a source group.",
    )
    parser.add_argument("--context", type=int, default=2, help="Context lines before/after each match.")
    parser.add_argument("--any", action="store_true", help="Match any term instead of all terms.")
    parser.add_argument("--regex", action="store_true", help="Treat terms as regular expressions.")
    return parser.parse_args()


def source_files(root: Path, group: str) -> list[Path]:
    source_dir = root / "references" / "sources"
    if group == "all":
        return sorted(source_dir.glob("*.txt"))
    return [source_dir / name for name in SOURCE_ALIASES[group]]


def line_matches(line: str, terms: list[str], any_mode: bool, regex: bool) -> bool:
    if regex:
        checks = [re.search(term, line) is not None for term in terms]
    else:
        checks = [term in line for term in terms]
    return any(checks) if any_mode else all(checks)


def title_for(lines: list[str]) -> str:
    for line in lines:
        stripped = line.strip()
        if stripped and not stripped.startswith("--- PAGE"):
            return stripped
    return "(untitled)"


def main() -> int:
    args = parse_args()
    root = Path(__file__).resolve().parents[1]
    files = source_files(root, args.source)
    hits = 0

    for path in files:
        if not path.exists():
            continue
        lines = path.read_text(encoding="utf-8").splitlines()
        title = title_for(lines)
        matched_indexes = [
            idx for idx, line in enumerate(lines) if line_matches(line, args.terms, args.any, args.regex)
        ]
        if not matched_indexes:
            continue
        print(f"\n=== {path.name} | {title} ===")
        for idx in matched_indexes:
            hits += 1
            start = max(0, idx - args.context)
            end = min(len(lines), idx + args.context + 1)
            print(f"\n-- line {idx + 1} --")
            for line_no in range(start, end):
                prefix = ">" if line_no == idx else " "
                print(f"{prefix}{line_no + 1}: {lines[line_no]}")

    if hits == 0:
        print("No matches.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
