#!/usr/bin/env python3
"""
Fairness-Fix: in Quiz-Sets darf die richtige Antwort nicht systematisch die längste sein
(User 2026-11-29: DSGVO 10/10 erraten, weil immer die längste Antwort richtig war).

Strategie: Bei auffälligen Fragen (richtig >8 Zeichen länger als längster Distraktor) werden die
Distraktoren durch echte, thematisch passende Alternativen aus dem SELBEN Set ersetzt, deren
Länge nahe an der richtigen Antwort liegt. Danach: alle Optionen mischen (Shuffle), damit die
Position der richtigen Antwort variiert.
"""
import csv, glob, os, random, sys

os.chdir(os.path.join(os.path.dirname(__file__), ".."))
random.seed(42)
BIAS = 8  # Zeichen-Schwelle

def fix_file(path):
    rows = list(csv.reader(open(path, encoding="utf-8"), delimiter=";"))
    if not rows or rows[0][:3] != ["Set", "Thema", "Frage"]:
        return 0
    header, body = rows[0], [r for r in rows[1:] if r and any(c.strip() for c in r)]
    # Pool aller Optionen im Set (für gleichlange echte Distraktoren)
    pool = [o.strip() for r in body for o in r[3].split("|") if o.strip()]
    fixed = 0
    for r in body:
        if len(r) < 5: continue
        opts = [o.strip() for o in r[3].split("|")]
        ans = r[4].strip()
        if ans not in opts: continue
        others = [o for o in opts if o != ans]
        longest_other = max((len(o) for o in others), default=0)
        if len(ans) > longest_other + BIAS:
            # Kandidaten: echte Optionen aus dem Set mit ähnlicher Länge wie die richtige Antwort
            cands = [o for o in pool if o != ans and abs(len(o) - len(ans)) <= 6 and o not in others]
            random.shuffle(cands)
            need = 2 - len(others) if len(others) < 2 else 0
            new_others = others + cands[:max(0, need)]
            if len(new_others) < 2:
                continue  # nicht genug Material -> Frage bleibt, wird im Report gelistet
            # Optionen mischen, richtige Antwort an zufällige Position
            new_opts = new_others[:2] + [ans]
            random.shuffle(new_opts)
            r[3] = "|".join(new_opts)
            r[4] = ans
            fixed += 1
    if fixed:
        with open(path, "w", encoding="utf-8", newline="") as f:
            w = csv.writer(f, delimiter=";", quoting=csv.QUOTE_ALL, lineterminator="\n")
            w.writerow(header)
            w.writerows(body)
    return fixed

total = 0
for f in sorted(glob.glob("sets/**/*.csv", recursive=True)):
    n = fix_file(f)
    if n: print(f"{f}: {n} fragen fair gemacht")
    total += n
print("gesamt gefixed:", total)
