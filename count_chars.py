#!/usr/bin/env python3
import sys
from pathlib import Path

pkg = Path(sys.argv[1])

def entries(table):
    body = (pkg / f"{table}.dict.yaml").read_text(encoding="utf-8").split("\n...\n", 1)[1]
    for line in body.splitlines():
        if not line.strip() or line.startswith("#"):
            continue
        p = line.split("\t")
        if len(p) >= 2:
            yield p[0], p[1]

chars = {}
for text, code in entries("jyut6ping3.chars"):
    if len(text) == 1:
        chars.setdefault(text, []).append(code)
print(f"jyut6ping3.chars: distinct single characters with Jyutping reading: {len(chars)}")

all_single = set(chars)
word_entries = 0
for text, code in entries("jyut6ping3.words"):
    word_entries += 1
    for ch in text:
        all_single.add(ch)
print(f"words entries: {word_entries}; distinct characters appearing anywhere: {len(all_single)}")

# essay-cantonese frequency: top single characters, check reading coverage
essay_single = []
for line in (pkg / "essay-cantonese.txt").read_text(encoding="utf-8").splitlines():
    p = line.split("\t")
    if len(p) == 2 and len(p[0]) == 1:
        essay_single.append((p[0], int(p[1])))
essay_single.sort(key=lambda x: -x[1])
print(f"essay single-char entries: {len(essay_single)}")
for n in (3000, 5000, 10000, 15000, 20000):
    if len(essay_single) >= n:
        top = [c for c, _ in essay_single[:n]]
        missing = [c for c in top if c not in chars]
        print(f"top {n} essay chars: {n-len(missing)} have Jyutping reading, missing {len(missing)} {missing[:20]}")
