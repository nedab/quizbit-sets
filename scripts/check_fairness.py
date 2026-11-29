#!/usr/bin/env python3
"""CI-Check: >25% der Fragen eines Sets dürfen nicht 'längste = richtige Antwort' sein (Fairness)."""
import csv, glob, os, sys
os.chdir(os.path.join(os.path.dirname(__file__), ".."))
bad = []
for f in sorted(glob.glob("sets/**/*.csv", recursive=True)):
    rows = [r for r in csv.reader(open(f, encoding="utf-8"), delimiter=";") if r and any(c.strip() for c in r)][1:]
    if not rows: continue
    biased = sum(
        1 for r in rows
        if len(r) >= 5 and r[4].strip() in [o.strip() for o in r[3].split("|")]
        and len(r[4].strip()) == max(len(o.strip()) for o in r[3].split("|"))
        and len(r[4].strip()) > max((len(o.strip()) for o in r[3].split("|") if o.strip() != r[4].strip()), default=0) + 8
    )
    if biased / len(rows) > 0.25:
        bad.append((f, f"{biased}/{len(rows)} biased"))
if bad:
    print("FAIRNESS-FAIL:")
    for f, d in bad: print(" ", f, d)
    sys.exit(1)
print("fairness ok")
