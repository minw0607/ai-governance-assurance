#!/usr/bin/env python3
"""Fail if staged content contains a term from a private, git-ignored denylist.

The library is public and generic. Client, employer, platform, product, and
people names must not appear in it, including in work-in-progress branches.
Keep those terms in `.denylist.local` (one per line, `#` for comments). That
file is git-ignored and must never be committed.

Usage:
    python3 scripts/check_denylist.py            # scan staged files
    python3 scripts/check_denylist.py --all      # scan every tracked file
    python3 scripts/check_denylist.py --require  # fail if no denylist exists

Install as a pre-commit hook:
    printf '#!/bin/sh\\npython3 scripts/check_denylist.py --require\\n' \\
        > .git/hooks/pre-commit && chmod +x .git/hooks/pre-commit

Matching is case-insensitive and on whole words, so short terms do not fire
inside unrelated words.
"""

from __future__ import annotations

import argparse
import re
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
DENYLIST = ROOT / ".denylist.local"
TEXT_SUFFIXES = {".md", ".py", ".json", ".yml", ".yaml", ".txt", ".toml", ".cfg"}


def load_terms() -> list[str]:
    if not DENYLIST.exists():
        return []
    terms = []
    for line in DENYLIST.read_text(encoding="utf-8").splitlines():
        line = line.strip()
        if line and not line.startswith("#"):
            terms.append(line)
    return terms


def git_files(all_files: bool) -> list[Path]:
    cmd = ["git", "ls-files"] if all_files else ["git", "diff", "--cached", "--name-only", "--diff-filter=ACMR"]
    out = subprocess.run(cmd, cwd=ROOT, capture_output=True, text=True, check=True).stdout
    return [ROOT / line for line in out.splitlines() if line]


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--all", action="store_true", help="scan every tracked file, not only staged ones")
    parser.add_argument("--require", action="store_true", help="fail when no denylist file exists")
    args = parser.parse_args()

    terms = load_terms()
    if not terms:
        message = "check_denylist: no terms loaded; create .denylist.local (git-ignored) to enable this check."
        print(message, file=sys.stderr)
        return 1 if args.require else 0

    patterns = [(t, re.compile(r"(?<![\w])" + re.escape(t) + r"(?![\w])", re.IGNORECASE)) for t in terms]
    hits = []
    for path in git_files(args.all):
        if path.suffix.lower() not in TEXT_SUFFIXES or not path.is_file():
            continue
        try:
            lines = path.read_text(encoding="utf-8").splitlines()
        except UnicodeDecodeError:
            continue
        for number, line in enumerate(lines, 1):
            for term, pattern in patterns:
                if pattern.search(line):
                    # Report the term's position, never echo the line: the
                    # output may be pasted into a ticket or a chat.
                    hits.append(f"{path.relative_to(ROOT)}:{number}: matches a denylist term (#{terms.index(term) + 1})")

    if hits:
        print("Denylist check failed:", file=sys.stderr)
        for hit in hits:
            print(f"- {hit}", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
