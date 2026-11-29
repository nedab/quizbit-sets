#!/usr/bin/env python3
"""Regeneriert sets/index.json (inkl. QR-Code-Anzahl pro Set, gespiegelt zu QuizBits LZQ-Protokoll)."""
import csv, io, json, zlib, glob, os

os.chdir(os.path.join(os.path.dirname(__file__), ".."))
CHUNK_HEX = 1100  # wie QrTransfer.CHUNK_HEX_CHARS

def qr_count(text: str) -> int:
    hexlen = len(zlib.compress(text.encode("utf-8"), 9).hex())
    return 1 if hexlen <= CHUNK_HEX + 32 else -(-hexlen // CHUNK_HEX)

sets = []
for path in sorted(glob.glob("sets/**/*.csv", recursive=True)):
    with open(path, encoding="utf-8") as f:
        rows = list(csv.reader(f, delimiter=";"))
    questions = [r for r in rows[1:] if r and r[0].strip()]
    text = open(path, encoding="utf-8").read()
    rel = path.replace("\\", "/")
    parts = rel.split("/")
    # category = full subpath without filename, e.g. "sprachen/englisch" (subcategories as folders)
    category = "/".join(parts[1:-1]) if len(parts) > 2 else "sonstiges"
    import re as _re
    base = os.path.basename(path)
    m = _re.match(r"^(?P<slug>.+)__q(?P<q>\d+)__v(?P<v>\d+)__(?P<lvl>[a-z0-9]+)\.csv$", base)
    entry = {
        "file": rel,
        "category": category,
        "name": rows[1][0] if len(rows) > 1 else path,
        "lang": base[:2],
        "questions": len(questions),
        "qr": qr_count(text),
        "version": int(m.group("v")) if m else 1,
        "level": m.group("lvl") if m else None,
    }
    sets.append(entry)

meta = {
    "app": "QuizBit",
    "setsRepo": "https://github.com/nedab/quizbit-sets",
    "rawBase": "https://raw.githubusercontent.com/nedab/quizbit-sets/main/",
    "note": "Each set = CSV, >=10 questions (more is better for the level system). qr = QR codes needed for offline transfer (QuizBit LZQ protocol).",
    "sets": sorted(sets, key=lambda e: (e["lang"], e["name"])),
}
with open("sets/index.json", "w", encoding="utf-8") as f:
    json.dump(meta, f, ensure_ascii=False, indent=2)
print(f"{len(sets)} sets -> sets/index.json")
