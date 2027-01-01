#!/usr/bin/env python3
"""Rebuild the FUTO .dict package from package/.

The .dict file is a ZIP archive: FUTO Keyboard registers for .dict /
application/octet-stream, not .zip, so the extension matters.
Bump the name in package/FUTOKeyboard_ChineseDictionary_Name for every
release, otherwise FUTO will not re-extract an updated dictionary.
"""
import zipfile
from pathlib import Path

ROOT = Path(__file__).parent
PACKAGE = ROOT / "package"
NAME = (PACKAGE / "FUTOKeyboard_ChineseDictionary_Name").read_text().strip()
VERSION = NAME.rsplit("v", 1)[-1]
OUT = ROOT / "dist" / f"FUTO-Jyutping-Cantonese-v{VERSION}.dict"

OUT.parent.mkdir(exist_ok=True)
with zipfile.ZipFile(OUT, "w", zipfile.ZIP_DEFLATED) as z:
    for f in sorted(PACKAGE.iterdir()):
        if f.is_file():
            z.write(f, arcname=f.name)
print(f"{OUT}  {OUT.stat().st_size / 1e6:.2f} MB  ({NAME})")
