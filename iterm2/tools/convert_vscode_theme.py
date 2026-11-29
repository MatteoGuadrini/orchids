#!/usr/bin/env python3
"""Convert the Orchids VS Code themes to iTerm2 color presets.

Reads  vscode/themes/orchids-{dark,light}-color-theme.json
Writes iterm2/themes/Orchids-{Dark,Light}.itermcolors

The .itermcolors format is a JSON object mapping iTerm2 color slot names
to {"Color Space", "Red Component", "Green Component", "Blue Component"}
dicts with float components in [0, 1].

Usage:
    python3 iterm2/tools/convert_vscode_theme.py
"""

import json
import os
import re

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
VSCODE_THEMES = os.path.join(ROOT, "vscode", "themes")
ITERM2_THEMES_DIR = os.path.join(ROOT, "iterm2", "themes")

AUTHOR = "Matteo Guadrini"


def hex_to_rgb(hex_color):
    """Parse #RRGGBB[AA] to (r, g, b) floats in [0, 1]; alpha is ignored."""
    c = hex_color.strip().lstrip("#")
    if re.fullmatch(r"[0-9a-fA-F]{3}", c):
        c = "".join(ch * 2 for ch in c)
    if re.fullmatch(r"[0-9a-fA-F]{6}", c):
        r, g, b = c[0:2], c[2:4], c[4:6]
    elif re.fullmatch(r"[0-9a-fA-F]{8}", c):
        r, g, b = c[0:2], c[2:4], c[4:6]
    else:
        raise ValueError(f"unsupported color: {hex_color}")
    return (int(r, 16) / 255, int(g, 16) / 255, int(b, 16) / 255)


def iterm_entry(hex_color):
    r, g, b = hex_to_rgb(hex_color)
    return {
        "Color Space": "sRGB",
        "Red Component": round(r, 6),
        "Green Component": round(g, 6),
        "Blue Component": round(b, 6),
    }


def first(colors, *keys):
    for k in keys:
        v = colors.get(k)
        if v:
            return v
    return None


# iTerm2 Ansi N Color slot order: 0-7 normal, 8-15 bright.
ANSI_VSCODE_KEYS = [
    "terminal.ansiBlack", "terminal.ansiRed", "terminal.ansiGreen",
    "terminal.ansiYellow", "terminal.ansiBlue", "terminal.ansiMagenta",
    "terminal.ansiCyan", "terminal.ansiWhite",
    "terminal.ansiBrightBlack", "terminal.ansiBrightRed",
    "terminal.ansiBrightGreen", "terminal.ansiBrightYellow",
    "terminal.ansiBrightBlue", "terminal.ansiBrightMagenta",
    "terminal.ansiBrightCyan", "terminal.ansiBrightWhite",
]


def convert_theme(vscode_path, preset_name):
    with open(vscode_path) as f:
        vscode = json.load(f)
    c = vscode.get("colors", {})

    bg = first(c, "terminal.background", "editor.background")
    fg = first(c, "terminal.foreground", "editor.foreground")

    preset = {}
    put = preset.__setitem__

    put("Background Color", iterm_entry(bg))
    put("Foreground Color", iterm_entry(fg))
    put("Cursor Color", iterm_entry(
        first(c, "terminalCursor.foreground", "editorCursor.foreground")))
    put("Cursor Text Color", iterm_entry(bg))
    put("Cursor Guide Color", iterm_entry(
        first(c, "editorIndentGuide.activeBackground",
              "editorIndentGuide.background") or bg))
    put("Selection Color", iterm_entry(
        first(c, "terminal.selectionBackground", "editor.selectionBackground")))
    put("Selected Text Color", iterm_entry(fg))
    put("Link Color", iterm_entry(
        first(c, "textLink.foreground", "terminal.ansiCyan") or fg))
    put("Misspelled Word Color", iterm_entry(
        first(c, "editorError.foreground", "errorForeground") or fg))
    put("Badge Color", iterm_entry(
        first(c, "list.highlightForeground", "textLink.foreground") or fg))

    for i, key in enumerate(ANSI_VSCODE_KEYS):
        color = first(c, key)
        if color:
            put(f"Ansi {i} Color", iterm_entry(color))

    # iTerm2 stores the preset name inside the file; top-level key order is
    # preserved by json.dump.
    return preset


def main():
    os.makedirs(ITERM2_THEMES_DIR, exist_ok=True)

    variants = [
        ("orchids-dark-color-theme.json", "Orchids Dark", "Orchids-Dark"),
        ("orchids-light-color-theme.json", "Orchids Light", "Orchids-Light"),
    ]
    for source, display_name, out_name in variants:
        preset = convert_theme(os.path.join(VSCODE_THEMES, source), display_name)
        out = os.path.join(ITERM2_THEMES_DIR, f"{out_name}.itermcolors")
        with open(out, "w") as f:
            json.dump(preset, f, indent=2)
            f.write("\n")
        print(f"{display_name}: {len(preset)} color slots -> {out}")


if __name__ == "__main__":
    main()
