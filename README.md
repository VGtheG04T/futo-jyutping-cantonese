# FUTO Jyutping Cantonese dictionary 粵拼廣東話

Cantonese **Jyutping** input for [FUTO Keyboard](https://keyboard.futo.org/) on Android.

FUTO's Chinese input currently supports Pinyin and stroke only, with no Jyutping
or custom-schema option. FUTO uses the [Rime](https://rime.im/) engine and its
selected schema is hardcoded (`luna_pinyin` for the QWERTY layout). This package
is a FUTO Chinese dictionary whose `luna_pinyin` slot contains a Jyutping schema,
so selecting "Full Pinyin" actually types Jyutping.

- **27,007 distinct characters** with Jyutping readings, 225,050+ word entries,
  260,706 dictionary entries in total
- Traditional characters, tones optional
- Data: [rime-cantonese](https://github.com/rime/rime-cantonese) by
  [CanCLID](https://github.com/CanCLID) (Cantonese Computational Linguistics
  Infrastructure Development Workgroup), CC BY 4.0 — see `package/LICENSE-CC-BY-4.0.txt`
- Jyutping romanisation by the Linguistic Society of Hong Kong (LSHK)
- Tested working on a Xiaomi 17T Pro with FUTO Keyboard (2027-01-01)

## Install

1. Download the `.dict` file from the [latest Release](../../releases/latest) (or build it yourself with `python3 build.py`, which writes it to `dist/`).
   Do **not** extract it — it is a ZIP inside, but FUTO only registers for
   `.dict` files, so a `.zip` name just opens your extractor.
2. Open the `.dict` file with FUTO Keyboard, or import it inside FUTO:
   **Settings → Languages & Models → Chinese → Dictionary → Import**.
   This replaces the Chinese Pinyin dictionary; re-import FUTO's official
   dictionary any time to go back.
3. Add **Chinese (Traditional)** with the QWERTY layout (not stroke).
4. **Settings → Keyboard & Typing → Chinese input settings:**
   scheme **Full Pinyin** (that slot is Jyutping now), **Fuzzy Pinyin all off**,
   Traditional characters.
5. Type toneless Jyutping: `nei hou` → 你好, `m goi` → 唔該, `sik faan` → 食飯,
   `gwong dung waa` → 廣東話.

Optional tone keys after a syllable: `v` `x` `q` `vv` `xx` `qq` = tones 1–6
(e.g. `neixx houx` → 你好 with tones 5 and 2).

First use may pause briefly while Rime compiles the dictionary. If candidates
look like leftover Pinyin phrases, clear FUTO's learned words once.

## Limits

- No Pinyin↔Jyutping switch inside FUTO while this is installed — it replaces
  the Pinyin dictionary.
- Stroke and Double Pinyin layouts will not work with this package.
- Traditional output only; simplified-only characters may be missing.

## For FUTO developers

Native Jyutping support would just need FUTO to let the Chinese input settings
select a `jyut6ping3` schema (a real `jyut6ping3.schema.yaml` is included in the
package for other Rime frontends / future support), or to accept custom Rime
schemas. Until then, this dictionary is a drop-in workaround using the existing
dictionary-import path. Happy for FUTO to redistribute it (CC BY 4.0, attribution
to CanCLID / rime-cantonese).

## Repository layout

- `dist/` — ready-to-import `.dict` file (attach this to a GitHub Release)
- `package/` — the dictionary package contents (schemas, dictionary tables,
  essay, licence, README) exactly as zipped into the `.dict`
- `build.py` — rebuilds the `.dict` from `package/`
- `validate.py`, `count_chars.py` — sanity checks (import markers, YAML,
  toneless lookups, character coverage)

## Licence

Dictionary data © CanCLID / rime-cantonese contributors, licensed under
[CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Schema adaptation and
packaging in this repository are also offered under CC BY 4.0.
