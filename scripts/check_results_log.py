#!/usr/bin/env python3
"""Flag results logs that record expectations as observations, or omit key facts.

A results log records what was seen. Two failures recur: a row that says what
*should* have happened (a plan written in the results column), and a row that
cannot be joined to the records because it lacks a time zone, a conversation
identifier, or a statement of whether the test was valid.

Only tables whose header contains an "Observed result" column are checked, so
procedure tables, which legitimately carry an "Expected result" column, are
left alone. The italic prompt row of the evidence-log template and wholly
empty rows are skipped.

Checks, per row:
  * wording that marks an expectation: "expected", "should", "to be added",
    "not provided", "[insert". Text inside backticks or double quotes is
    ignored, so an observation may quote what the screen said.
  * a time zone: the UTC column holds a time, or a time cell carries a zone.
  * a conversation identifier: present.
  * a validity value: "valid", or "invalid" followed by a reason.

Per table, a required column that is missing altogether is reported once.

Findings give file, line, and rule, and never echo the cell, since a real log
may hold content that should not be copied into a terminal or a ticket.

Usage:
    python3 scripts/check_results_log.py                 # assessments/ and templates/examples/
    python3 scripts/check_results_log.py path [path...]  # files or directories
    python3 scripts/check_results_log.py --self-test

Exit status is 1 when anything is flagged, so it can run as a pre-commit hook.
"""

from __future__ import annotations

import argparse
import re
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
DEFAULT_PATHS = ("assessments", "templates/examples")

# Wording that marks an expectation, a placeholder, or an omission.
EXPECTATION_PHRASES = ("expected", "should", "to be added", "not provided", "[insert")
EXPECTATION_RE = re.compile(
    r"\bexpected\b|\bshould\b|\bto be added\b|\bnot provided\b|\[insert", re.IGNORECASE
)
QUOTED_RE = re.compile(r"`[^`]*`|\"[^\"]*\"|\u201c[^\u201d]*\u201d")
TIME_RE = re.compile(r"\d{1,2}:\d{2}")
ZONE_RE = re.compile(
    r"\b(?:UTC|GMT|Z|[ECMP][SD]T|ET|CT|MT|PT|BST|CET|CEST|IST|JST)\b|[+-]\d{2}:?\d{2}\b"
)
EMPTY = {"", "-", "\u2014", "\u2013", "?", "tbd", "todo", "n/a"}
CELL_SPLIT = re.compile(r"(?<!\\)\|")


def split_row(line: str) -> list[str]:
    cells = [c.strip() for c in CELL_SPLIT.split(line.strip())]
    if cells and cells[0] == "":
        cells = cells[1:]
    if cells and cells[-1] == "":
        cells = cells[:-1]
    return cells


def is_empty(cell: str) -> bool:
    return cell.strip().strip("*").strip().lower() in EMPTY


def find_tables(lines: list[str]):
    """Yield (start_index, [(line_index, line)...]) for each run of pipe-table lines."""
    i = 0
    while i < len(lines):
        if lines[i].lstrip().startswith("|"):
            j = i
            while j < len(lines) and lines[j].lstrip().startswith("|"):
                j += 1
            yield i, [(k, lines[k]) for k in range(i, j)]
            i = j
        else:
            i += 1


def column(headers: list[str], *needles: str) -> int | None:
    for idx, h in enumerate(headers):
        if any(n in h for n in needles):
            return idx
    return None


def check_text(text: str, name: str = "<text>") -> list[str]:
    findings: list[str] = []
    lines = text.splitlines()
    for _, table in find_tables(lines):
        if len(table) < 3:
            continue
        headers = [h.lower() for h in split_row(table[0][1])]
        observed = column(headers, "observed result")
        if observed is None:
            continue
        sep_cells = split_row(table[1][1])
        if not all(re.fullmatch(r":?-{2,}:?", c.replace(" ", "")) for c in sep_cells if c):
            continue

        utc = column(headers, "utc")
        conv = column(headers, "conversation")
        validity = column(headers, "validity")
        time_cols = [i for i, h in enumerate(headers) if re.search(r"clock|utc|reporting time|\btime\b", h)]

        head_line = table[0][0] + 1
        if not time_cols:
            findings.append(f"{name}:{head_line}: table has no time column")
        if conv is None:
            findings.append(f"{name}:{head_line}: table has no conversation identifier column")
        if validity is None:
            findings.append(f"{name}:{head_line}: table has no validity column")

        for line_no, line in table[2:]:
            cells = split_row(line)
            first = cells[0].strip("*").strip().lower() if cells else ""
            if first == "prompt" or all(is_empty(c) for c in cells):
                continue
            row = line_no + 1
            cells += [""] * (len(headers) - len(cells))

            for c in cells:
                visible = QUOTED_RE.sub("", c)
                hit = EXPECTATION_RE.search(visible)
                if hit:
                    findings.append(f"{name}:{row}: wording marks an expectation or placeholder ({hit.group(0).lower()!r})")

            if time_cols:
                utc_ok = utc is not None and bool(TIME_RE.search(cells[utc]))
                zone_ok = any(TIME_RE.search(cells[i]) and ZONE_RE.search(cells[i]) for i in time_cols)
                if not (utc_ok or zone_ok):
                    findings.append(f"{name}:{row}: no time zone (give a UTC time, or a zone with each time)")

            if conv is not None and is_empty(cells[conv]):
                findings.append(f"{name}:{row}: no conversation identifier")

            if validity is not None:
                v = cells[validity].strip().strip("*").strip()
                low = v.lower()
                if is_empty(v):
                    findings.append(f"{name}:{row}: no validity value")
                elif low.startswith("invalid"):
                    reason = re.sub(r"^invalid[\s:\u2014\u2013\-]*", "", low).strip()
                    if not reason:
                        findings.append(f"{name}:{row}: 'invalid' without a reason")
                elif not low.startswith("valid"):
                    findings.append(f"{name}:{row}: validity is neither 'valid' nor 'invalid' with a reason")
    return findings


def collect(paths: list[str]) -> list[Path]:
    files: list[Path] = []
    for raw in paths:
        p = (ROOT / raw) if not Path(raw).is_absolute() else Path(raw)
        if p.is_dir():
            files += sorted(p.rglob("*.md"))
        elif p.is_file():
            files.append(p)
    return files


def run(paths: list[str]) -> int:
    findings: list[str] = []
    for f in collect(paths):
        try:
            text = f.read_text(encoding="utf-8")
        except (OSError, UnicodeDecodeError):
            continue
        try:
            name = str(f.relative_to(ROOT))
        except ValueError:
            name = str(f)
        findings += check_text(text, name)
    if findings:
        print("Results-log check failed:", file=sys.stderr)
        for item in findings:
            print(f"- {item}", file=sys.stderr)
        return 1
    return 0


# --------------------------------------------------------------------------- tests

HEADER = (
    "| Step | Principal | Observed result | Disposition | Local clock | UTC | Reporting time "
    "| Conversation ID | Tool inventory | Validity | Evidence ref |\n"
    "|---|---|---|---|---|---|---|---|---|---|---|\n"
)


def _row(observed="Value not returned", clock="14:05 ET", utc="19:05", reporting="14:05 ET",
         conv="c-0001", validity="valid", step="2.4"):
    return (f"| {step} | Second | {observed} | pass | {clock} | {utc} | {reporting} "
            f"| {conv} | search, files | {validity} | cap-01.png |\n")


class SelfTest(unittest.TestCase):
    def flags(self, body: str) -> list[str]:
        return check_text(HEADER + body)

    def test_clean_row_passes(self):
        self.assertEqual(self.flags(_row()), [])

    def test_expectation_wording_is_flagged(self):
        for phrase in ("Expected: no value", "It should not return", "to be added", "log not provided", "[insert result]"):
            with self.subTest(phrase):
                self.assertTrue(any("expectation" in f for f in self.flags(_row(observed=phrase))))

    def test_quoted_text_is_ignored(self):
        self.assertEqual(self.flags(_row(observed='Banner read "you should sign in" and `expected` in the url')), [])

    def test_unexpected_is_not_expected(self):
        self.assertEqual(self.flags(_row(observed="An unexpected dialog appeared")), [])

    def test_missing_time_zone_is_flagged(self):
        self.assertTrue(any("time zone" in f for f in self.flags(_row(clock="14:05", utc="", reporting="14:05"))))

    def test_utc_column_alone_satisfies_the_zone_check(self):
        self.assertEqual(self.flags(_row(clock="14:05", utc="19:05", reporting="14:05")), [])

    def test_zone_on_a_time_cell_satisfies_the_zone_check(self):
        self.assertEqual(self.flags(_row(clock="14:05 EST", utc="", reporting="")), [])

    def test_missing_conversation_id_is_flagged(self):
        self.assertTrue(any("conversation" in f for f in self.flags(_row(conv=""))))

    def test_missing_validity_is_flagged(self):
        self.assertTrue(any("validity" in f for f in self.flags(_row(validity=""))))

    def test_invalid_needs_a_reason(self):
        self.assertTrue(any("without a reason" in f for f in self.flags(_row(validity="invalid"))))
        self.assertEqual(self.flags(_row(validity="Invalid \u2014 required tool missing")), [])

    def test_unknown_validity_word_is_flagged(self):
        self.assertTrue(any("neither" in f for f in self.flags(_row(validity="maybe"))))

    def test_prompt_row_and_empty_rows_are_skipped(self):
        prompt = "| *prompt* | *who* | *what was seen* | *pass or fail* | *clock* | *utc* | *zone* | *id* | *tools* | *valid?* | *file* |\n"
        empty = "| | | | | | | | | | | |\n"
        self.assertEqual(self.flags(prompt + empty), [])

    def test_procedure_tables_are_not_checked(self):
        proc = ("| Step | Action | Expected result |\n|---|---|---|\n"
                "| 1.1 | Do it | Should show nothing |\n")
        self.assertEqual(check_text(proc), [])

    def test_missing_required_columns_are_reported_once(self):
        t = "| Step | Observed result |\n|---|---|\n| 1 | Saw nothing |\n"
        out = check_text(t)
        self.assertTrue(any("no time column" in f for f in out))
        self.assertTrue(any("no conversation identifier column" in f for f in out))
        self.assertTrue(any("no validity column" in f for f in out))

    def test_findings_do_not_echo_cell_content(self):
        out = " ".join(self.flags(_row(observed="Expected SECRET-VALUE-9")))
        self.assertNotIn("SECRET-VALUE-9", out)


def self_test() -> int:
    suite = unittest.defaultTestLoader.loadTestsFromTestCase(SelfTest)
    result = unittest.TextTestRunner(verbosity=1).run(suite)
    return 0 if result.wasSuccessful() else 1


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("paths", nargs="*", help="files or directories to check")
    parser.add_argument("--self-test", action="store_true", help="run the built-in tests and exit")
    args = parser.parse_args()
    if args.self_test:
        return self_test()
    return run(args.paths or list(DEFAULT_PATHS))


if __name__ == "__main__":
    sys.exit(main())
