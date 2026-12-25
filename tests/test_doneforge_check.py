import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent.parent / "scripts"))
from doneforge_check import check

GOOD = """# Final Report
**Status: DONE — 100%**
## Evidence
| Must-have | Verified how | Actual result |
| R1 | curl | 200 |
- [x] R1 login works
## Bonus (not asked, easy to remove)
- none
## Overthink questions for you
1. Rate limit now or later?
"""

HALF = """# Final Report
**Status: DONE — 100%**
It should work now, mostly done.
- [x] R1
- [ ] R2
- [ ] R3
"""


def test_good_passes():
    problems, warnings, pct = check(GOOD)
    assert problems == [], problems
    assert pct == 100


def test_half_done_caught():
    problems, warnings, pct = check(HALF)
    assert pct == 33
    assert any("claimed 100%" in p for p in problems)
    assert any("unchecked" in p for p in problems)
    assert any("should work" in w for w in warnings)


def test_missing_evidence_caught():
    problems, _, _ = check("# Goal\n- [x] R1 thing\n")
    assert any("evidence" in p for p in problems)


if __name__ == "__main__":
    test_good_passes(); test_half_done_caught(); test_missing_evidence_caught()
    print("3/3 tests passed")
