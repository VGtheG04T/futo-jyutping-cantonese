Jyutping 粵拼 (Cantonese) dictionary for FUTO Keyboard — v1.1
==============================================================

WHAT THIS IS
FUTO Keyboard's Chinese input is Pinyin-only in its settings (full/double
Pinyin + stroke, via the Rime engine) and has no Jyutping option or
custom-schema picker yet. This package is a FUTO Chinese dictionary ZIP
whose "luna_pinyin" schema is actually Jyutping, so FUTO's Full Pinyin
slot types Cantonese Jyutping instead. Traditional characters, tones
optional.

INSTALL
1. Update FUTO Keyboard to a version with Chinese input (0.1.28+).
2. Open FUTO-Jyutping-Cantonese-v1.1.dict with FUTO Keyboard (do NOT extract it — it is a ZIP inside, but FUTO only registers for .dict files) (tap the file
   in your Files/Downloads app and choose FUTO Keyboard), or import it
   from FUTO settings > Languages & Models > Chinese > Dictionary.
   Confirm the import. It replaces the Chinese (Pinyin) dictionary —
   re-import FUTO's official Chinese dictionary any time to go back.
3. In FUTO settings > Languages & Models, add Chinese (Traditional)
   with the QWERTY/Pinyin layout (not the stroke layout).
4. In FUTO settings > Keyboard & Typing > Chinese input settings:
   - Pinyin scheme: Full Pinyin   (this is the Jyutping slot now)
   - Fuzzy Pinyin: all OFF        (fuzzy rules would corrupt Jyutping)
   - Simplified/Traditional: Traditional (output is Traditional anyway)
5. Switch to the Chinese layout and type Jyutping without tones:
     nei hou        -> 你好
     m goi          -> 唔該
     ngo hai        -> 我係
     sik faan       -> 食飯
   First compile after import can take a little while; give it a moment
   on first use. If candidates look like leftover Pinyin phrases, clear
   FUTO's learned words once (your old Pinyin user dictionary is keyed
   by the same schema name).

TONE KEYS (optional)
After a syllable: v = tone 1, x = 2, q = 3, vv = 4, xx = 5, qq = 6.
Example: nei xx hou x -> 你好. Initials-only abbreviation also works
(nh -> 你好 style candidates). Common spellings are forgiven
(je/ye, jyu/ju/yu, eo/oe, aa/a).

LIMITS
- This replaces Pinyin while installed; there is no in-FUTO switch
  between Pinyin and Jyutping until FUTO adds custom Rime schemas.
- Stroke layout won't work with this package (no stroke dictionary).
- Double Pinyin schemes won't work; keep Full Pinyin selected.
- No emoji/symbol suggestions or Mandarin reverse lookup (trimmed to
  keep the package self-contained).
- Not tested on a physical phone by the maker; if import or typing
  fails, note your FUTO version and what the suggestion bar shows.

DATA & LICENCE
Dictionary tables (jyut6ping3.chars / .words / .lettered), the
jyut6ping3 dictionary hub and essay-cantonese vocabulary are from
rime-cantonese by CanCLID (Cantonese Computational Linguistics
Infrastructure Development Workgroup), https://github.com/rime/rime-cantonese
released under Creative Commons Attribution 4.0 International
(CC BY 4.0) — see LICENSE-CC-BY-4.0.txt in this ZIP. Tables are
unmodified. The schema is adapted from upstream jyut6ping3.schema.yaml:
reverse-lookup dependencies, emoji, OpenCC character variants and the
predictor were removed, punctuation/key bindings inlined, and copies
were placed under the luna_pinyin / luna_pinyin_simp schema IDs that
FUTO selects. Jyutping is the LSHK Cantonese romanisation scheme.
