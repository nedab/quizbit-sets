#!/usr/bin/env python3
"""CI gate: every set must be valid – header, >=10 questions, 2..3 options, answer among options."""
import csv, glob, os, sys

os.chdir(os.path.join(os.path.dirname(__file__), ".."))
bad = []
count = 0
for f in sorted(glob.glob("sets/**/*.csv", recursive=True)):
    rows = [r for r in csv.reader(open(f, encoding="utf-8"), delimiter=";") if r and any(c.strip() for c in r)]
    if not rows:
        continue
    if rows[0][:3] != ["Set", "Thema", "Frage"]:
        bad.append((f, "header"))
        continue
    qs = rows[1:]
    count += 1
    if len(qs) < 10:
        bad.append((f, f"count={len(qs)}"))
    for r in qs:
        opts = [o.strip() for o in r[3].split("|")] if len(r) >= 4 else []
        if len(r) < 5 or r[4].strip() not in opts:
            bad.append((f, r[2][:40] if len(r) > 2 else "?"))
        elif not 2 <= len(opts) <= 3:
            bad.append((f, f"optcount={len(opts)}: {r[2][:40]}"))
if bad:
    print("INVALID:")
    for f, why in bad:
        print(" ", f, why)
    sys.exit(1)
print(f"all {count} sets valid")
