#!/usr/bin/env python3
"""Render a QMK keymap (LAYOUT_split_3x6_3) as an SVG.

Shows (1) how layers open each other (layer-taps, MO, DF),
(2) every layer as a split keyboard with human-readable key names, and
(3) combos: each combo is marked on the layers where all its keys exist,
and listed in a card section at the bottom.

Usage:
    python make_keymap_svg.py <keymap_dir> [out.svg]

<keymap_dir> is a folder containing keymap.c (and keymap.h).
Default output: <keymap_dir>/keymap.svg
"""
import html
import math
import os
import re
import sys
import xml.etree.ElementTree as ET
from collections import defaultdict

LAYOUT = "LAYOUT_split_3x6_3"
KEYS_PER_ROW = 12
THUMBS = 6
KEY_COUNT = 3 * KEYS_PER_ROW + THUMBS

# Layout grouping for the relations diagram. Layers not listed go in the middle.
LEFT_GROUP = ["LESSWOOD", "GAME"]
RIGHT_GROUP = ["ADJUST"]

DEFAULT_COL = {
    "BASE": "#2563eb", "LESSWOOD": "#0f766e", "DIACRIT": "#7c3aed",
    "SYM": "#db2777", "NAV": "#ea580c", "FUNC": "#dc2626", "ADJUST": "#475569",
    "VSTUDIO": "#0369a1", "MOUSE": "#a16207", "GAME": "#16a34a",
}
PALETTE = ["#2563eb", "#4338ca", "#0f766e", "#7c3aed", "#db2777", "#ea580c", "#dc2626",
           "#475569", "#0369a1", "#a16207", "#16a34a", "#0891b2", "#65a30d", "#be185d"]
COMBO_COL = "#f59e0b"
SHOW_CHIPS = False  # combo chips under each layer map (off: combos are drawn on the keys)
# one colour per combo (cycled), so shapes and labels can be matched to chips and cards
COMBO_COLS = ["#d97706", "#059669", "#2563eb", "#db2777", "#7c3aed",
              "#0d9488", "#dc2626", "#65a30d", "#0284c7", "#ea580c"]


def combo_col(n):
    return COMBO_COLS[(n - 1) % len(COMBO_COLS)]


# ---------------------------------------------------------------- names
def N(main, sub="", kind="key", target=None):
    return {"main": main, "sub": sub, "kind": kind, "target": target, "df": False}


# Friendly labels for macros that aren't plain key codes. Checked before #define expansion.
NAMES = {
    "QK_LLCK": N("Lock", "layer lock", "special"),
    "QK_BOOT": N("Boot", "reset", "special"),
    "TM_MUTE": N("Mute", "Ctrl+Shift+M", "combo"),
    "CAPSWORD": N("Caps Word", "", "special"),
    "CONSTCSE": N("CONST", "case", "special"),
    "CAMELCSE": N("camel", "case", "special"),
    "PASCLCSE": N("Pascal", "case", "special"),
    "DM_RSTP": N("Stop", "macro", "special"),
    "DM_PLY1": N("Play", "macro 1", "special"), "DM_REC1": N("Rec", "macro 1", "special"),
    "DM_PLY2": N("Play", "macro 2", "special"), "DM_REC2": N("Rec", "macro 2", "special"),
    "SELWORD": N("Sel word", "", "key"),
    "SK_PRDSK": N("Prev desk", "", "combo"), "SK_NWDSK": N("New desk", "", "combo"),
    "SK_CLDSK": N("Close desk", "", "combo"), "SK_NXDSK": N("Next desk", "", "combo"),
    "U_EURO": N("€", "", "text"), "U_SS": N("ß", "", "text"), "U_NTIL": N("ñ", "", "text"),
    "U_CCED": N("ç", "", "text"), "U_UGRAV": N("ù", "", "text"), "U_OGRAV": N("ò", "", "text"),
    "U_EGRAV": N("è", "", "text"), "U_AGRAV": N("à", "", "text"), "U_IGRAV": N("ì", "", "text"),
    "U_UTREM": N("ü", "", "text"), "U_OTREM": N("ö", "", "text"), "U_ETREM": N("ë", "", "text"),
    "U_ATREM": N("ä", "", "text"), "U_ITREM": N("ï", "", "text"), "U_UAIGU": N("ú", "", "text"),
    "U_OAIGU": N("ó", "", "text"), "U_EAIGU": N("é", "", "text"), "U_AAIGU": N("á", "", "text"),
    "U_IAIGU": N("í", "", "text"),
    "U_ACIRC": N("â", "", "text"), "U_ECIRC": N("ê", "", "text"), "U_ICIRC": N("î", "", "text"),
    "U_OCIRC": N("ô", "", "text"), "U_UCIRC": N("û", "", "text"),
    "PK_SMHAP": N(":-)", "", "text"), "PK_SMSAD": N(":-(", "", "text"), "PK_ISNOT": N("is not", "", "text"),
    "PK_ZEROX": N("0x", "", "text"), "PK_DZERO": N("00", "", "text"), "PK_TZERO": N("000", "", "text"),
    "PK_LAMBDA": N("=>", "", "text"), "PK_LAMBDABLK": N("=> {", "", "text"), "PK_HASH": N("#", "", "text"),
    "PK_JO": N("jo", "", "text"), "PK_JOU": N("jou", "", "text"), "PK_WIJ": N("wij", "", "text"),
    "PK_REP_FNC": N("Repeat", "hold FUNC", "layer", "FUNC"),
    "VS_FORMAT": N("Format", "Shift+Alt+F", "vs"), "VS_PRERRS": N("Prev err", "Shift+F8", "vs"),
    "VS_BRKPT": N("Breakpoint", "F9", "vs"), "VS_DEBUG": N("Debug", "F5", "vs"),
    "VS_STPDBG": N("Stop dbg", "Shift+F", "vs"), "VS_SEARCH": N("Find", "Ctrl+Shift+F", "vs"),
    "VS_NXERRS": N("Next err", "F8", "vs"), "VS_STINTO": N("Step in", "F11", "vs"),
    "VS_STOVER": N("Step over", "F10", "vs"), "VS_STOUT": N("Step out", "Shift+F11", "vs"),
    "VS_GOFILE": N("Go file", "Ctrl+P", "vs"), "VS_GODEF": N("Go def", "F12", "vs"),
    "VS_PKDEF": N("Peek def", "Alt+F12", "vs"), "VS_GOALL": N("Go all", "Ctrl+T", "vs"),
    "VS_COMMND": N("Command", "Ctrl+Shift+P", "vs"), "VS_GOIMPL": N("Go impl", "Ctrl+F12", "vs"),
    "VS_SHOWPARAM": N("Params", "Ctrl+Shift+Sp", "vs"), "VS_GOLINE": N("Go line", "Ctrl+G", "vs"),
    "VS_GOREF": N("Refs", "Shift+F12", "vs"), "VS_QACT": N("Quick act", "Ctrl+.", "vs"),
    "VS_ISENSE": N("IntelliS", "Ctrl+Space", "vs"), "VS_COPILOT": N("Copilot", "Alt+/", "vs"),
    "OM_U": N("Fwd", "move", "mouse"), "OM_D": N("Back", "move", "mouse"),
    "OM_L": N("Left", "steer", "mouse"), "OM_R": N("Right", "steer", "mouse"),
    "OM_W_U": N("Wheel", "up", "mouse"), "OM_W_D": N("Wheel", "down", "mouse"),
    "OM_BTNS": N("Click", "button", "mouse"), "OM_DBLS": N("Dbl", "click", "mouse"),
    "OM_HLDS": N("Hold", "button", "mouse"), "OM_RELS": N("Release", "button", "mouse"),
    "OM_SEL1": N("Btn 1", "select", "mouse"), "OM_SEL2": N("Btn 2", "select", "mouse"),
    "OM_SEL3": N("Btn 3", "select", "mouse"), "OM_FAST": N("Fast", "hold", "mouse"),
    "OM_SLOW": N("Slow", "hold", "mouse"),
}

BASIC = {
    "KC_GRAVE": "`", "KC_GRV": "`", "KC_ESCAPE": "Esc", "KC_ESC": "Esc",
    "KC_DOT": ".", "KC_SLASH": "/", "KC_SLSH": "/", "KC_BSLS": "\\", "KC_BACKSLASH": "\\",
    "KC_QUOT": "'", "KC_DOUBLE_QUOTE": '"', "KC_DQUO": '"',
    "KC_SCLN": ";", "KC_COMMA": ",", "KC_MINS": "-", "KC_EQUAL": "=", "KC_EQL": "=",
    "KC_LBRC": "[", "KC_RBRC": "]", "KC_LCBR": "{", "KC_RCBR": "}", "KC_LPRN": "(",
    "KC_RPRN": ")", "KC_LABK": "<", "KC_RABK": ">", "KC_PERC": "%", "KC_PLUS": "+",
    "KC_DLR": "$", "KC_AT": "@", "KC_COLN": ":", "KC_COLON": ":", "KC_EXLM": "!", "KC_EXCLAIM": "!",
    "KC_QUES": "?", "KC_QUESTION": "?",
    "KC_TILD": "~", "KC_CIRC": "^", "KC_ASTR": "*", "KC_UNDS": "_", "KC_AMPR": "&",
    "KC_PIPE": "|", "KC_ENTER": "Enter", "KC_ENT": "Enter", "KC_SPC": "Space",
    "KC_SPACE": "Space", "KC_BSPC": "Bksp", "KC_TAB": "Tab", "KC_DEL": "Del",
    "KC_CAPS": "Caps", "KC_PSCR": "PrtSc", "KC_LEFT": "←", "KC_RGHT": "→",
    "KC_RIGHT": "→", "KC_UP": "↑", "KC_DOWN": "↓", "KC_HOME": "Home",
    "KC_END": "End", "KC_PGUP": "PgUp", "KC_PGDN": "PgDn", "KC_WSCH": "WinSw",
    "KC_LGUI": "Win", "KC_LALT": "Alt", "KC_LCTL": "Ctrl", "KC_LSFT": "Shift", "KC_RSFT": "Shift",
    "KC_RGUI": "Win", "KC_RALT": "Alt", "KC_RCTL": "Ctrl",
}
MOD_KEYS = {"KC_LGUI", "KC_LALT", "KC_LCTL", "KC_LSFT", "KC_RSFT", "KC_RGUI", "KC_RALT", "KC_RCTL"}
MODS = {"GUI": "Win", "ALT": "Alt", "CTL": "Ctrl", "SFT": "Shift"}
CMODS = {"C": "Ctrl", "G": "Win", "S": "Shift", "A": "Alt"}


def basic(kc):
    if kc in BASIC:
        return BASIC[kc]
    m = re.fullmatch(r"KC_([A-Z0-9])", kc)
    if m:
        return m.group(1)
    m = re.fullmatch(r"KC_(F[0-9]+)", kc)
    if m:
        return m.group(1)
    return kc.replace("KC_", "")


# ---------------------------------------------------------------- parsing
def strip_comments(s):
    s = re.sub(r"/\*.*?\*/", "", s, flags=re.S)
    return re.sub(r"//[^\n]*", "", s)


def split_top(s):
    out, depth, cur = [], 0, ""
    for ch in s:
        if ch == "(":
            depth += 1
        elif ch == ")":
            depth -= 1
        if ch == "," and depth == 0:
            out.append(cur)
            cur = ""
        else:
            cur += ch
    out.append(cur)
    return [" ".join(t.split()) for t in out if t.strip()]


def read_layers(c_src):
    layers = []
    for m in re.finditer(r"\[(\w+)\]\s*=\s*" + LAYOUT + r"\s*\(", c_src):
        depth, i = 1, m.end()
        while depth:
            ch = c_src[i]
            if ch == "(":
                depth += 1
            elif ch == ")":
                depth -= 1
            i += 1
        toks = split_top(c_src[m.end():i - 1])
        if len(toks) != KEY_COUNT:
            raise SystemExit(f"layer {m.group(1)}: expected {KEY_COUNT} keys, got {len(toks)}")
        layers.append((m.group(1), toks))
    if not layers:
        raise SystemExit(f"no {LAYOUT} layers found in keymap.c")
    return layers


def read_defines(text):
    d = {}
    for line in strip_comments(text).splitlines():
        m = re.match(r"\s*#define\s+(\w+)\s+(.+?)\s*$", line)
        if m:
            d[m.group(1)] = m.group(2)
    return d


def read_combos(c_src):
    """Return [{'name', 'keys': [tok...], 'out': tok}] in key_combos[] order."""
    arrays = {}
    for m in re.finditer(r"const\s+uint16_t\s+PROGMEM\s+(\w+)\[\]\s*=\s*\{([^}]*)\}\s*;", c_src):
        arrays[m.group(1)] = [t.strip() for t in m.group(2).split(",")
                              if t.strip() and t.strip() != "COMBO_END"]
    combos = []
    for m in re.finditer(r"\[(\w+)\]\s*=\s*COMBO\(\s*(\w+)\s*,\s*([^)\s]+)\s*\)", c_src):
        keys = arrays.get(m.group(2))
        if keys is None:
            continue
        combos.append({"id": m.group(1), "name": m.group(2), "keys": keys, "out": m.group(3)})
    return combos


def read_combo_layer_rules(c_src):
    """Read combo_should_trigger() from keymap.c.
    Returns (allowed, blocked): allowed = {combo id: set(layers)} for combos listed in its switch,
    blocked = set(layers) where every combo is off (`if (layer_state_is(X)) { return false; }`)."""
    m = re.search(r"bool combo_should_trigger\(.*?\{(.*?)\n\}", c_src, re.S)
    if not m:
        return {}, set()
    text = m.group(1)
    blocked = set(re.findall(r"if\s*\(\s*layer_state_is\((\w+)\)\s*\)\s*\{\s*return false", text))
    allowed = {}
    for r in re.finditer(r"((?:case\s+\w+:\s*)+)return\s+([^;]+);", text):
        layers = set(re.findall(r"layer_state_is\((\w+)\)", r.group(2)))
        for cid in re.findall(r"case\s+(\w+):", r.group(1)):
            allowed[cid] = layers
    return allowed, blocked


# ---------------------------------------------------------------- key meaning
def parse_expr(e):
    e = e.strip()
    m = re.fullmatch(r"(MO|DF|OSM|TD)\((\w+)\)", e)
    if m:
        kind, arg = m.groups()
        if kind == "MO":
            return dict(N(arg, "hold", "layer", arg), df=False)
        if kind == "DF":
            return dict(N(arg, "default", "layer", arg), df=True)
        if kind == "OSM":
            mod = MODS.get(re.sub(r"^MOD_[LR]?", "", arg), arg)
            return N(mod, "one-shot", "mod")
        return N(arg.replace("TD_", ""), "tap dance", "td")
    m = re.fullmatch(r"LT\((\w+),\s*(\w+)\)", e)
    if m:
        layer, kc = m.groups()
        return dict(N(basic(kc), "hold " + layer, "layer", layer), df=False)
    m = re.fullmatch(r"[LR]?(GUI|ALT|CTL|SFT)_T\((\w+)\)", e)
    if m:
        return N(basic(m.group(2)), "hold " + MODS[m.group(1)], "mod")
    if re.fullmatch(r"([CGSA])\((.*)\)", e):
        mods, t = [], e
        while True:
            m = re.fullmatch(r"([CGSA])\((.*)\)", t)
            if not m:
                break
            mods.append(CMODS[m.group(1)])
            t = m.group(2)
        key = basic(t)
        full = "+".join(mods + [key])
        if len(full) <= 11:
            return N(full, "", "combo")
        return N(key, "+".join(mods), "combo")
    if e.startswith("KC_"):
        return N(basic(e), "", "mod" if e in MOD_KEYS else "key")
    return N(e if len(e) <= 8 else e[:8], "", "key")


def info(tok, defines, depth=0):
    tok = tok.strip()
    if tok == "XXXXXXX":
        return N("", "", "none")
    if tok == "_______":
        return N("trans", "", "trans")
    if tok in NAMES:
        return dict(NAMES[tok])
    if tok in defines and depth < 8:
        return info(defines[tok], defines, depth + 1)
    return parse_expr(tok)


def canon(tok, defines, depth=0):
    """Fully expand #defines so that e.g. SHOME_EQ and LSFT_T(KC_EQL) compare equal."""
    tok = " ".join(tok.split())
    if tok in defines and depth < 8:
        return canon(defines[tok], defines, depth + 1)
    return tok.replace(" ", "")


def label(tok, defines):
    i = info(tok, defines)
    s = i["main"] + (f" ({i['sub']})" if i["sub"] else "")
    return s or tok


# ---------------------------------------------------------------- rendering helpers
def esc(s):
    return html.escape(s, quote=True)


def tint(h, t=0.80):
    r, g, b = int(h[1:3], 16), int(h[3:5], 16), int(h[5:7], 16)
    return "#%02x%02x%02x" % tuple(round(c + (255 - c) * t) for c in (r, g, b))


def fs_main(s):
    n = len(s)
    return 14 if n <= 2 else 13 if n <= 3 else 11 if n <= 5 else 9.5 if n <= 7 else 8.5 if n <= 9 else 7.5


def fs_sub(s):
    return 7.5 if len(s) <= 13 else 6.5


STYLE = {
    "key": ("#fafaf9", "#a8a29e", 1.0, False),
    "mod": ("#e2e8f0", "#64748b", 1.0, False),
    "td": ("#f3e8ff", "#9333ea", 1.4, False),
    "combo": ("#ecfeff", "#0891b2", 1.0, False),
    "text": ("#dcfce7", "#16a34a", 1.0, False),
    "special": ("#fee2e2", "#dc2626", 1.2, False),
    "vs": ("#e0e7ff", "#4f46e5", 1.0, False),
    "mouse": ("#fef9c3", "#ca8a04", 1.0, False),
    "trans": ("#ffffff", "#d6d3d1", 1.0, True),
}


class Ctx:
    """Shared state, filled in main()."""
    col = {}
    edges = {}          # (src, dst) -> solid?
    node_in = defaultdict(list)
    pos = {}
    colidx = {}
    by_name = {}        # layer -> (rows of info, thumbs of info)
    layer_canon = {}    # layer -> canonical token list (42, same order as keymap)
    combos = []        # [{'n', 'name', 'keytoks', 'keys', 'out', 'active'}]


def key_svg(x, y, i):
    K = 52
    k = i["kind"]
    cx, cy = x + K / 2, y + K / 2
    if k == "none":
        return f'<rect x="{x}" y="{y}" width="{K}" height="{K}" rx="7" fill="#f4f4f5"/>'
    if k == "layer":
        c = Ctx.col[i["target"]] if i["target"] in Ctx.col else "#64748b"
        fill, stroke, sw, dashed = tint(c), c, 1.6, False
    else:
        fill, stroke, sw, dashed = STYLE.get(k, STYLE["key"])
    dash = ' stroke-dasharray="3 2"' if dashed else ""
    out = [f'<rect x="{x}" y="{y}" width="{K}" height="{K}" rx="7" fill="{fill}" stroke="{stroke}" stroke-width="{sw}"{dash}/>']
    tcol = "#a8a29e" if k == "trans" else "#0f172a"
    main, sub = i["main"], i["sub"]
    if sub:
        out.append(f'<text x="{cx}" y="{cy - 5}" font-size="{fs_main(main)}" font-weight="600" text-anchor="middle" dominant-baseline="middle" fill="{tcol}">{esc(main)}</text>')
        out.append(f'<text x="{cx}" y="{cy + 10}" font-size="{fs_sub(sub)}" text-anchor="middle" dominant-baseline="middle" fill="#475569">{esc(sub)}</text>')
    else:
        out.append(f'<text x="{cx}" y="{cy}" font-size="{fs_main(main)}" font-weight="600" text-anchor="middle" dominant-baseline="middle" fill="{tcol}">{esc(main)}</text>')
    return "".join(out)


def badge(cx, cy, n, col=COMBO_COL):
    return (f'<circle cx="{cx}" cy="{cy}" r="8" fill="{col}" stroke="#ffffff" stroke-width="1"/>'
            f'<text x="{cx}" y="{cy + 0.5}" font-size="8.5" font-weight="700" text-anchor="middle" dominant-baseline="middle" fill="#ffffff">{n}</text>')


def edge_path(src, dst):
    sx, sy, sw, sh = Ctx.pos[src]
    dx, dy, dw, dh = Ctx.pos[dst]
    y1, y2 = sy + sh / 2, dy + dh / 2
    if Ctx.colidx[src] == Ctx.colidx[dst]:
        return f"M{sx},{y1} C{sx - 70},{y1} {dx - 70},{y2} {dx},{y2}"
    if Ctx.colidx[dst] > Ctx.colidx[src]:
        x1, x2 = sx + sw, dx
    else:
        x1, x2 = sx, dx + dw
    mx = (x1 + x2) / 2
    return f"M{x1},{y1} C{mx},{y1} {mx},{y2} {x2},{y2}"


def node_h(n):
    return 36 + max(1, len(Ctx.node_in[n])) * 13 + 8


def node_svg(n):
    x, y, w, h = Ctx.pos[n]
    c = Ctx.col[n]
    out = [f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="10" fill="#ffffff" stroke="{c}" stroke-width="1.5"/>',
           f'<rect x="{x}" y="{y}" width="7" height="{h}" rx="3" fill="{c}"/>',
           f'<text x="{x + 18}" y="{y + 22}" font-size="13" font-weight="700" fill="{c}">{esc(n)}</text>']
    for k, line in enumerate(Ctx.node_in[n]):
        out.append(f'<text x="{x + 18}" y="{y + 40 + 13 * k}" font-size="9.5" fill="#334155">{esc(line)}</text>')
    return "".join(out)


def chip_text(cb):
    out = info(cb["out"], Ctx.defines)["main"]
    keys = " + ".join(info(t, Ctx.defines)["main"] for t in cb["keytoks"])
    return f"#{cb['n']}  {out}  =  {keys}"


def chip_layout(cbs, avail):
    """Flow combo chips into rows. Returns ([(x, row, width, text)], row_count)."""
    pos, x, row = [], 0, 0
    for cb in cbs:
        text = chip_text(cb)
        w = int(len(text) * 6.0 + 18)
        if x and x + w > avail:
            x, row = 0, row + 1
        pos.append((x, row, w, text))
        x += w + 6
    return pos, (row + 1 if cbs else 0)


def label_candidates(path, w, dots, h=16):
    """Candidate centres for a label of width w on the polyline `path`, best first.
    Each candidate is scored by how far it is from every dot, nearest the middle on ties."""
    segs = list(zip(path, path[1:]))
    total = sum(math.dist(a, b) for a, b in segs)
    ranked = []
    samples = 40
    for step in range(1, samples):
        target, acc, spot = total * step / samples, 0.0, None
        for a, b in segs:
            d = math.dist(a, b)
            if d and acc + d >= target:
                t = (target - acc) / d
                spot = (a[0] + (b[0] - a[0]) * t, a[1] + (b[1] - a[1]) * t)
                break
            acc += d
        if spot is None:
            continue
        # distance from each dot to the label rectangle (negative = dot under the label)
        clear = min(max(abs(dx - spot[0]) - w / 2, abs(dy - spot[1]) - h / 2) for dx, dy in dots)
        score = min(clear, 12) - abs(step - samples / 2) * 0.05
        ranked.append((score, spot))
    ranked.sort(key=lambda r: -r[0])
    return [spot for _, spot in ranked] or [path[-1]]


def panel_svg(idx, name, px, py):
    W, P = 780, 56
    c = Ctx.col[name]
    rows, thumbs = Ctx.by_name[name]
    ins = sorted({s for (s, d) in Ctx.edges if d == name})
    outs = sorted({d for (s, d) in Ctx.edges if s == name})
    combo_here = [cb for cb in Ctx.combos if name in cb["active"]]
    out = [f'<rect x="{px}" y="{py}" width="{W}" height="{Ctx.panel_h}" rx="14" fill="#ffffff" stroke="{c}" stroke-width="2"/>',
           f'<text x="{px + 20}" y="{py + 26}" font-size="15" font-weight="700" fill="{c}">{idx}  {esc(name)}</text>',
           f'<text x="{px + W - 20}" y="{py + 26}" font-size="10" text-anchor="end" fill="#64748b">in: {esc(", ".join(ins) or "-")}   out: {esc(", ".join(outs) or "-")}</text>']
    x0L, x0R = px + 20, px + 416
    centers = {}          # key index -> (cx, cy, x, y)
    for r, row in enumerate(rows):
        y = py + 40 + r * P
        for col, i in enumerate(row):
            x = (x0L if col < 6 else x0R) + (col % 6) * P
            centers[r * KEYS_PER_ROW + col] = (x + 26, y + 26, x, y)
            out.append(key_svg(x, y, i))
    ty = py + 40 + 3 * P + 12
    for col, i in enumerate(thumbs):
        x = (x0L + (3 + col) * P) if col < 3 else (x0R + (col - 3) * P)
        centers[3 * KEYS_PER_ROW + col] = (x + 26, ty + 26, x, ty)
        out.append(key_svg(x, ty, i))
    # every combo key gets one coloured ring per combo it belongs to (nested rings)
    canon_list = Ctx.layer_canon[name]
    key_combos = defaultdict(list)

    def neighbours(cb):
        """Two-key combo whose keys touch: no ring needed, the label between them says it all."""
        if len(cb["keys"]) != 2:
            return False
        (ax, ay, _, _), (bx, by, _, _) = [centers[canon_list.index(k)] for k in cb["keys"]]
        return math.hypot(ax - bx, ay - by) < 1.5 * P

    for cb in combo_here:
        if neighbours(cb):
            continue
        for k in cb["keys"]:
            lst = key_combos[canon_list.index(k)]
            if cb["n"] not in lst:
                lst.append(cb["n"])
    # Keys of non-neighbour combos get a dot in the top-right band (clear of the key name),
    # and the dots of each combo are joined by a line in the combo's colour.
    # dot slot per skipping combo: top-right, bottom-right, top-left, bottom-left.
    # Combos that share a key take different slots, so each line stays straight.
    DOT_SLOTS = [(42, 9), (42, 45), (10, 9), (10, 45)]
    skip = [cb for cb in combo_here if not neighbours(cb)]
    slot_of = {}
    for cb in skip:
        used = {slot_of[o["n"]] for o in skip
                if o["n"] in slot_of and set(o["keys"]) & set(cb["keys"])}
        slot_of[cb["n"]] = next(s for s in range(len(DOT_SLOTS)) if s not in used)
    dot_at = {}
    for j, ns in key_combos.items():
        _, _, kx, ky = centers[j]
        for n in ns:
            sx, sy = DOT_SLOTS[slot_of[n]]
            dot_at[(n, j)] = (kx + sx, ky + sy)
    for cb in combo_here:
        if neighbours(cb):
            continue
        idxs = [canon_list.index(k) for k in cb["keys"]]
        pts = " ".join(f"{dot_at[(cb['n'], j)][0]:.1f},{dot_at[(cb['n'], j)][1]:.1f}" for j in idxs)
        out.append(f'<polyline points="{pts}" fill="none" stroke="#ffffff" stroke-width="5" stroke-linejoin="round" stroke-linecap="round"/>')
        out.append(f'<polyline points="{pts}" fill="none" stroke="{combo_col(cb["n"])}" stroke-width="2.4" stroke-linejoin="round" stroke-linecap="round"/>')
    for (n, j), (dx, dy) in dot_at.items():
        out.append(f'<circle cx="{dx:.1f}" cy="{dy:.1f}" r="3.8" fill="{combo_col(n)}" stroke="#ffffff" stroke-width="1.2"/>')
    # output label written over the combo's keys (centroid), nudged down if labels collide
    placed = []
    all_dots = list(dot_at.values())
    # the "hold ..." sub-label of each key: labels should not sit on it
    flat = [i for row in rows for i in row] + thumbs
    avoid = [(centers[idx][2] + 4, centers[idx][3] + 30, centers[idx][2] + 48, centers[idx][3] + 42)
             for idx, i in enumerate(flat) if i["sub"]]

    def hits_text(s, w):
        return any(x0 < s[0] + w / 2 and s[0] - w / 2 < x1 and s[1] - 8 < y1 and y0 < s[1] + 8
                   for x0, y0, x1, y1 in avoid)

    def span(cb):
        """Length of the line joining a skipping combo's dots (longer lines place first)."""
        if neighbours(cb):
            return 0.0
        pts = [dot_at[(cb["n"], canon_list.index(k))] for k in cb["keys"]]
        return sum(math.dist(a, b) for a, b in zip(pts, pts[1:]))

    # touching-key labels go first and keep their place; skipping-key labels then move around them.
    # Shortest line first: a combo with a long line has room to slide, a short one often does not.
    for cb in sorted(combo_here, key=lambda c: (not neighbours(c), span(c))):
        col = combo_col(cb["n"])
        text = info(cb["out"], Ctx.defines)["main"]
        w = len(text) * 6.6 + 12
        if neighbours(cb):
            # touching keys: label at the middle of the keys
            pts = [centers[canon_list.index(k)] for k in cb["keys"]]
            cxm = sum(p[0] for p in pts) / len(pts)
            cym = sum(p[1] for p in pts) / len(pts)
            spots = [(cxm, cym)]
            if hits_text((cxm, cym), w):
                spots.append((cxm, cym - 4))  # nudge up so the label clears the "hold ..." text
            spots = sorted(spots, key=lambda s: hits_text(s, w))
        else:
            # skipping keys: label sits on the line joining the dots, clear of every dot
            path = [dot_at[(cb["n"], canon_list.index(k))] for k in cb["keys"]]
            spots = label_candidates(path, w, all_dots)
            spots = sorted(spots, key=lambda s: hits_text(s, w))  # stable: keeps the ranking

        def free(lx, ly):
            # 14 px inner height: pills that only touch at their rounded edges count as clear
            return not any(lx < bx + bw and bx < lx + w and ly < by + 14 and by < ly + 14
                           for bx, by, bw in placed)

        pick = next((s for s in spots if free(s[0] - w / 2, s[1] - 8)), None)
        if pick is None and neighbours(cb):
            pick = spots[0]  # touching-key label stays at its centre even if it overlaps
        if pick is None:
            # conflict: put this combo at the bottom of its first key
            _, _, kx, ky = centers[canon_list.index(cb["keys"][0])]
            pick = (kx + 26, ky + 50)
            while not free(pick[0] - w / 2, pick[1] - 8):
                pick = (pick[0], pick[1] + 18)
        cx, cy = pick
        x, y = cx - w / 2, cy - 8
        placed.append((x, y, w))
        out.append(f'<rect x="{x:.1f}" y="{y:.1f}" width="{w:.1f}" height="16" rx="8" fill="{col}" stroke="#ffffff" stroke-width="1"/>')
        out.append(f'<text x="{x + w / 2:.1f}" y="{y + 8:.1f}" font-size="10" font-weight="700" text-anchor="middle" dominant-baseline="middle" fill="#ffffff">{esc(text)}</text>')
    # chips listing each combo on this layer: "#n output = key + key"
    xs, _ = chip_layout(combo_here, W - 40)
    for cb, (cx, row, cw, text) in (zip(combo_here, xs) if SHOW_CHIPS else []):
        x, y = px + 20 + cx, py + 296 + row * 26
        out.append(f'<rect x="{x}" y="{y}" width="{cw}" height="20" rx="10" fill="#ffffff" stroke="{combo_col(cb["n"])}" stroke-width="2"/>')
        out.append(f'<text x="{x + cw / 2}" y="{y + 10}" font-size="10" text-anchor="middle" dominant-baseline="middle" fill="#0f172a">{esc(text)}</text>')
    return "".join(out)


def combo_cards(y0, defines):
    CW, CH, G = 520, 68, 25
    out = [f'<text x="30" y="{y0 + 14}" font-size="18" font-weight="700" fill="#0f172a">Combos</text>']
    out.append(f'<text x="30" y="{y0 + 34}" font-size="11" fill="#475569">On each layer map, combo keys have an amber outline and the combo appears as a chip (#number, output, keys). A combo is listed on every layer where all of its keys exist.</text>')
    top = y0 + 52
    for i, cb in enumerate(Ctx.combos):
        x = 30 + (i % 3) * (CW + G)
        y = top + (i // 3) * (CH + 12)
        keys_txt = " + ".join(label(k, defines) for k in cb["keytoks"])
        out_txt = label(cb["out"], defines)
        active = ", ".join(cb["active"]) or "not active on any layer"
        out.append(f'<rect x="{x}" y="{y}" width="{CW}" height="{CH}" rx="10" fill="#ffffff" stroke="{COMBO_COL}" stroke-width="1.5"/>')
        out.append(badge(x + 18, y + 18, cb["n"], combo_col(cb["n"])))
        out.append(f'<text x="{x + 36}" y="{y + 22}" font-size="13" font-weight="700" fill="#0f172a">{esc(out_txt)}</text>')
        out.append(f'<text x="{x + 36}" y="{y + 40}" font-size="10" fill="#334155">keys: {esc(keys_txt)}</text>')
        out.append(f'<text x="{x + 36}" y="{y + 56}" font-size="9.5" fill="#64748b">active on: {esc(active)}   ({esc(cb["name"])})</text>')
    rows = math.ceil(len(Ctx.combos) / 3)
    return out, top + rows * (CH + 12)


# ---------------------------------------------------------------- main
def main():
    if len(sys.argv) < 2:
        raise SystemExit(__doc__)
    keymap_dir = os.path.abspath(sys.argv[1])
    out_path = sys.argv[2] if len(sys.argv) > 2 else os.path.join(keymap_dir, "keymap.svg")

    c_src = strip_comments(open(os.path.join(keymap_dir, "keymap.c"), encoding="utf-8").read())
    defines = read_defines(c_src)
    for fn in os.listdir(keymap_dir):
        if fn.endswith(".h"):
            defines.update(read_defines(open(os.path.join(keymap_dir, fn), encoding="utf-8").read()))

    Ctx.defines = defines
    raw = read_layers(c_src)
    names = [n for n, _ in raw]
    palette = iter(PALETTE)
    Ctx.col = {n: DEFAULT_COL.get(n) or next(palette) for n in names}

    Ctx.by_name, Ctx.edges, Ctx.node_in = {}, {}, defaultdict(list)
    for name, toks in raw:
        infos = [info(t, defines) for t in toks]
        rows = [infos[r * KEYS_PER_ROW:(r + 1) * KEYS_PER_ROW] for r in range(3)]
        thumbs = infos[3 * KEYS_PER_ROW:]
        Ctx.by_name[name] = (rows, thumbs)
        for i in [x for r in rows for x in r] + thumbs:
            dst = i["target"]
            if not dst or dst == name or dst not in Ctx.col:
                continue
            Ctx.edges[(name, dst)] = Ctx.edges.get((name, dst), False) or not i["df"]
            line = f"{name}: default" if i["df"] else f"{name}: {i['main']} hold"
            if line not in Ctx.node_in[dst]:
                Ctx.node_in[dst].append(line)

    # combos
    Ctx.layer_canon = {name: [canon(t, defines) for t in toks] for name, toks in raw}
    Ctx.combos = []
    allowed, blocked = read_combo_layer_rules(c_src)
    for n_, cb in enumerate(read_combos(c_src), 1):
        keys = [canon(k, defines) for k in cb["keys"]]
        active = [name for name in names if all(k in Ctx.layer_canon[name] for k in keys)
                  and name not in blocked]
        if cb["id"] in allowed:
            active = [name for name in active if name in allowed[cb["id"]]]
        Ctx.combos.append({"n": n_, "name": cb["name"], "keytoks": cb["keys"], "keys": keys,
                           "out": cb["out"], "active": active})

    # panel height grows if a layer has many combo chips
    max_rows = max((chip_layout([cb for cb in Ctx.combos if n in cb["active"]], 740)[1] for n in names), default=0)
    Ctx.panel_h = max(300, 326 + 26 * (max_rows - 1)) if SHOW_CHIPS else 300
    PITCH = Ctx.panel_h + 24

    # columns
    left = [n for n in LEFT_GROUP if n in names]
    right = [n for n in RIGHT_GROUP if n in names]
    middle = [n for n in names if n not in left and n not in right]
    cols = [left, middle, right]
    XS = [90, 735, 1380]
    Ctx.colidx = {n: c for c, col in enumerate(cols) for n in col}
    Ctx.pos = {}
    bottoms = []
    for c, col in enumerate(cols[:2]):
        y = 124
        for n in col:
            h = node_h(n)
            Ctx.pos[n] = (XS[c], y, 250, h)
            y += h + 22
        bottoms.append(y)
    mid_top, mid_bottom = 124, (bottoms[1] - 22 if middle else 124)
    stack = sum(node_h(n) for n in right) + 22 * max(0, len(right) - 1)
    y = mid_top + max(0, (mid_bottom - mid_top - stack) / 2)
    for n in right:
        h = node_h(n)
        Ctx.pos[n] = (XS[2], y, 250, h)
        y += h + 22
    top_bottom = max(y0 + h0 for (_, y0, _, h0) in Ctx.pos.values())

    # title from path: .../keyboards/<vendor>/<board>/keymaps/<name>
    parts = keymap_dir.replace("\\", "/").split("/")
    if "keyboards" in parts and "keymaps" in parts:
        kb = "/".join(parts[parts.index("keyboards") + 1:parts.index("keymaps")])
    else:
        kb = "/".join(parts[-3:-1])
    title = f"{kb} · {parts[-1]} keymap"

    W = 1650
    rows_of_panels = math.ceil(len(names) / 2)
    panels_top = top_bottom + 96
    panels_bottom = panels_top + rows_of_panels * PITCH
    # combo cards at the bottom are off: combos are drawn on the layer maps and listed as chips
    SHOW_COMBO_CARDS = False
    if SHOW_COMBO_CARDS:
        combo_parts, combos_bottom = combo_cards(panels_bottom + 30, defines)
    else:
        combo_parts, combos_bottom = [], panels_bottom
    H = combos_bottom + 30

    svg = [f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}">', "<defs>"]
    for n in names:
        svg.append(f'<marker id="a-{esc(n)}" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto"><path d="M0,0 L10,5 L0,10 z" fill="{Ctx.col[n]}"/></marker>')
    svg.append("</defs>")
    svg.append('<style>text{font-family:"Segoe UI",system-ui,-apple-system,sans-serif}</style>')
    svg.append(f'<rect width="{W}" height="{H}" fill="#f8fafc"/>')
    svg.append(f'<text x="30" y="40" font-size="24" font-weight="700" fill="#0f172a">{esc(title)}</text>')
    svg.append('<text x="30" y="62" font-size="12" fill="#475569">Layer relations (top) and each layer\'s keys (below). Arrow colour = source layer; keys are tinted by the layer they open. Combos: coloured dots and lines join their keys, and the output label sits on the line.</text>')
    svg.append('<line x1="30" y1="84" x2="70" y2="84" stroke="#334155" stroke-width="2"/>')
    svg.append('<text x="78" y="88" font-size="11" fill="#334155">hold / momentary layer (LT, MO)</text>')
    svg.append('<line x1="300" y1="84" x2="340" y2="84" stroke="#334155" stroke-width="2" stroke-dasharray="6 4"/>')
    svg.append('<text x="348" y="88" font-size="11" fill="#334155">default-layer switch (DF)</text>')

    for (s, d), solid in Ctx.edges.items():
        dash = "" if solid else ' stroke-dasharray="6 4"'
        svg.append(f'<path d="{edge_path(s, d)}" fill="none" stroke="{Ctx.col[s]}" stroke-width="2.2" opacity="0.85"{dash} marker-end="url(#a-{esc(s)})"/>')
    for n in names:
        svg.append(node_svg(n))

    svg.append(f'<text x="30" y="{top_bottom + 50}" font-size="18" font-weight="700" fill="#0f172a">Layer maps</text>')
    for i, n in enumerate(names):
        px = 30 + (i % 2) * 810
        py = panels_top + (i // 2) * PITCH
        svg.append(panel_svg(i, n, px, py))
    svg.extend(combo_parts)
    svg.append("</svg>")

    text = "\n".join(svg)
    ET.fromstring(text.encode("utf-8"))  # well-formedness check
    with open(out_path, "w", encoding="utf-8") as f:
        f.write(text)
    print(f"wrote {out_path} ({len(text)} bytes): {len(names)} layers, "
          f"{len(Ctx.edges)} layer relations, {len(Ctx.combos)} combos")
    for (s, d), solid in Ctx.edges.items():
        print(f"  {s} -> {d} ({'hold' if solid else 'default'})")
    for cb in Ctx.combos:
        print(f"  combo {cb['n']} {cb['name']}: {' + '.join(cb['keytoks'])} -> {cb['out']}  active: {', '.join(cb['active']) or 'none'}")


if __name__ == "__main__":
    main()
