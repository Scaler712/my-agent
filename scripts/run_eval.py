#!/usr/bin/env python3
"""Replays the logged auto-improve run of the weekly-update eval (demo data, deterministic)."""
import sys, time

ROUNDS = [
    (0, "baseline", 62, None),
    (1, "Only signed deals count as closed", 70, True),
    (2, "Shorter opener", 68, False),
    (3, "Check CSV file date first", 74, True),
    (5, "Lead with the number", 85, True),
    (8, "One ask, stated plainly", 91, True),
    (11, "Never estimate a number, because people forward this email", 95, True),
]
CASES = 20
delay = 0.35 if "--slow" in sys.argv else 0.0

print("eval: weekly-update  cases: 20  grader: grader.md (locked)")
print("editable: skills/weekly-update/SKILL.md\n")
best = 0
for rnd, change, rate, keep in ROUNDS:
    passed = round(CASES * rate / 100)
    bar = "#" * (rate // 5) + "." * (20 - rate // 5)
    print(f"round {rnd:>2}  [{bar}] {passed:>2}/{CASES} pass  {rate}%")
    if keep is None:
        best = rate
    elif keep:
        print(f"          + {change}")
        print(f"          git commit -m \"round {rnd}: {rate}%\"")
        best = rate
    else:
        print(f"          - {change}  ({rate}% < {best}%)")
        print("          git checkout -- SKILL.md")
    time.sleep(delay)
    if rate >= 95:
        print("\ntarget 95% reached. stopping.")
        break
print("held-back cases: 5/5 PASS")
