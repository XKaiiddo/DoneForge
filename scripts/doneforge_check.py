#!/usr/bin/env python3
"""DoneForge checker: score a task contract / final report.

Usage: python3 doneforge_check.py <file.md> [--strict]
Exit 0 = pass, 1 = problems found, 2 = usage error.
No dependencies. Python 3.8+.
"""
import re
import sys
from pathlib import Path

BANNED = ["should work", "probably fixed", "mostly done", "in theory",
          "i believe it works", "almost done"]
REQUIRED_ANY = {
    "goal or status": [r"goal", r"status"],
    "must-haves or evidence": [r"must-have", r"evidence", r"\bR\d+\b"],
}


def check(text: str):
    problems, warnings = [], []
    low = text.lower()
    for label, patterns in REQUIRED_ANY.items():
        if not any(re.search(p, low) for p in patterns):
            problems.append(f"missing section: {label}")
    # checkbox accounting
    boxes = re.findall(r"-\s*\[( |x|X)\]\s*(R\d+)?", text)
    total = len(boxes)
    done = sum(1 for mark, _ in boxes if mark.lower() == "x")
    pct = round(100 * done / total) if total else None
    # claimed percentage vs checkbox reality
    claim = re.search(r"(\d{1,3})\s*%", text)
    if claim and pct is not None and int(claim.group(1)) > pct:
        problems.append(
            f"claimed {claim.group(1)}% but checkboxes show {done}/{total} = {pct}%")
    if total and done < total and re.search(r"\bstatus:\s*done\b", low):
        problems.append(f"says DONE but {total-done} must-have(s) unchecked")
    for phrase in BANNED:
        if phrase in low:
            warnings.append(f"banned phrase without evidence: '{phrase}'")
    if "bonus" in low and "easy to remove" not in low:
        warnings.append("bonus mentioned but not marked 'easy to remove'")
    if "overthink" not in low and "question" not in low:
        warnings.append("no overthink questions for the user (Gate 7)")
    if not re.search(r"verified|evidence|actual result", low):
        problems.append("no verification/evidence section (Gate 6)")
    return problems, warnings, pct


def main(argv):
    if len(argv) < 2:
        print(__doc__)
        return 2
    path = Path(argv[1])
    if not path.is_file():
        print(f"not a file: {path}")
        return 2
    problems, warnings, pct = check(path.read_text(encoding="utf-8"))
    if pct is not None:
        print(f"checkbox completion: {pct}%")
    for w in warnings:
        print(f"WARN: {w}")
    for p in problems:
        print(f"FAIL: {p}")
    if problems or ("--strict" in argv and warnings):
        print("DoneForge check: NOT DONE yet — fix the above.")
        return 1
    print("DoneForge check: PASS")
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv))
