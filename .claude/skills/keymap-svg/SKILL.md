---
name: keymap-svg
description: Render a QMK keymap as an SVG, showing how layers open each other (layer-taps, MO, DF) and every layer as a split keyboard with readable key names. Use when asked to draw, print, visualise, or diagram a keymap, layer relationships, or "the keymap as svg".
---

# keymap-svg

Generates a single SVG for a `LAYOUT_split_3x6_3` keymap:

- **Top:** layer boxes with arrows. Solid = hold/momentary layer keys (`LT`, `MO`, repeat). Dashed = default-layer switches (`DF`). Arrow colour = source layer. Each box lists what opens it.
- **Combos:** drawn as amber dashed lines with numbered badges on each layer where their keys exist, plus a card per combo at the bottom (keys, output, layers).
- **Below:** each layer as a split keyboard (3x6 + 3 thumbs per side), with names like `Esc`, `Ctrl+←`, `ù`, `Win+Tab` instead of `KC_` codes. Home-row mods show the letter plus held modifier.

Everything is read from the keymap at run time (`keymap.c` layers, `keymap.h` `#define`s), so it follows edits.

## How to run

From the repo root:

```
python .claude/skills/keymap-svg/make_keymap_svg.py keyboards/beekeeb/piantor_pro/keymaps/pminderhoud
```

Optional second argument sets the output path. Default is `<keymap_dir>/keymap.svg`.

The script prints each layer relation it found. Check that list against the keymap before reporting.

For the pminderhoud keymap, expect 11 layers and 23 relations.

## Steps

1. Identify the keymap folder. If the user doesn't name one, use `keyboards/beekeeb/piantor_pro/keymaps/pminderhoud`.
2. Run the script. Do not edit the generated SVG by hand; fix the script if the output is wrong.
3. Report the output path and the relation list. Say you did not view it in a browser unless you did.
4. If the user wants the SVG kept with the repo, copy it into the keymap folder. Do not commit unless asked.

## Known limits

- Layout grouping is hard-coded in the script (`LEFT_GROUP`, `RIGHT_GROUP`). Other layers go in the middle column. Change those constants for a differently shaped keymap.
- Only `LAYOUT_split_3x6_3` is supported. Other layouts fail with a key-count error.
- Friendly names for custom macros (`VS_*`, `OM_*`, `U_*`, `PK_*`, `SK_*`) live in the `NAMES` table in the script. Unknown macros show a truncated name.
- Combos are read from `key_combos[]` and their arrays in `keymap.c`. A combo is marked on each layer where all of its keys exist; that approximates when QMK fires it, since combos match on the keycode actually sent. Keys are compared after `#define` expansion.
- Tap-dance keys show their letter with "tap dance"; their behaviour is not drawn.
- `VS_STPDBG` is defined as `S(KC_F)` in `keymap.h`, so it shows as `Shift+F`. The label follows the code, not the intent.
