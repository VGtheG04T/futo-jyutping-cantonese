#!/usr/bin/env python3
"""Validate the built FUTO Jyutping package (run sandboxed: it parses
downloaded dictionary tables)."""
import re
import sys
import zipfile
from collections import defaultdict
from pathlib import Path

import yaml

pkg = Path(sys.argv[1])
zpath = Path(sys.argv[2])
out = []

# 1. ZIP + FUTO marker detection (mirrors ImportResourceActivity.detectChineseDict)
with zipfile.ZipFile(zpath) as z:
    names = z.namelist()
    assert "FUTOKeyboard_ChineseDictionary_Name" in names, names
    assert "FUTOKeyboard_ChineseDictionary_Version" in names, names
    name = z.read("FUTOKeyboard_ChineseDictionary_Name").decode().strip()
    version = int(z.read("FUTOKeyboard_ChineseDictionary_Version").decode().strip())
    bad = z.testzip()
    assert bad is None, bad
out.append(f"FUTO markers OK: name={name!r} version={version}; zip CRC OK; {len(names)} entries, all at root: {all('/' not in n for n in names)}")

# 2. YAML validity of schemas / default / dict headers
for f in sorted(pkg.glob("*.schema.yaml")) + [pkg / "default.yaml"]:
    doc = yaml.safe_load(f.read_text(encoding="utf-8"))
    out.append(f"YAML OK: {f.name} schema_id={doc.get('schema', {}).get('schema_id', '-')}")
    if f.name.endswith(".schema.yaml"):
        assert doc["translator"]["dictionary"] == "jyut6ping3"
        assert doc["speller"]["alphabet"] == "zyxwvutsrqponmlkjihgfedcba"
        # no external dependencies left
        text = f.read_text(encoding="utf-8")
        for banned in ("import_preset", "__include", "opencc", "dependencies"):
            assert banned not in text, (f.name, banned)

hub = (pkg / "jyut6ping3.dict.yaml").read_text(encoding="utf-8")
header = yaml.safe_load(hub.split("...")[0].split("---", 1)[1])
assert header["name"] == "jyut6ping3" and header["vocabulary"] == "essay-cantonese"
for table in header["import_tables"]:
    assert (pkg / f"{table}.dict.yaml").exists(), table
assert (pkg / "essay-cantonese.txt").exists()
out.append(f"Dict hub OK: import_tables={header['import_tables']} vocabulary=essay-cantonese")

# 3. Toneless lookup simulation over chars+words (what typing without tones sees)
index = defaultdict(list)
entries = 0
for table in ("jyut6ping3.chars", "jyut6ping3.words", "jyut6ping3.lettered"):
    body = (pkg / f"{table}.dict.yaml").read_text(encoding="utf-8").split("\n...\n", 1)[1]
    for line in body.splitlines():
        if not line.strip() or line.startswith("#"):
            continue
        parts = line.split("\t")
        if len(parts) < 2:
            continue
        entries += 1
        toneless = re.sub(r"\d", "", parts[1]).replace(" ", "")
        if len(index[toneless]) < 500:
            index[toneless].append(parts[0])
out.append(f"Dictionary entries parsed: {entries}; distinct toneless codes: {len(index)}")

checks = {
    "neihou": "你好",
    "mgoi": "唔該",
    "ngo": "我",
    "hai": "係",
    "sikfaan": "食飯",
    "gwongdungwaa": "廣東話",
    "hoenggong": "香港",
    "jyutping": None,  # just show candidates
    "nei": "你",
    "hou": "好",
}
for code, want in checks.items():
    cands = index.get(code, [])
    out.append(f"  {code}: {cands}")
    if want:
        assert want in cands or want in index.get(code, []), (code, want, cands)

# essay vocabulary sanity
essay = (pkg / "essay-cantonese.txt").read_text(encoding="utf-8").splitlines()
assert len(essay) > 200_000
out.append(f"essay-cantonese.txt: {len(essay)} lines, top: {essay[:3]}")

print("\n".join(out))
print("ALL CHECKS PASSED")
