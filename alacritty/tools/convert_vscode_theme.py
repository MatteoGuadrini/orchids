#!/usr/bin/env python3
"""Convert the Orchids VS Code themes to Alacritty theme files.

Reads  vscode/themes/orchids-{dark,light}-color-theme.json
Writes alacritty/themes/orchids-{dark,light}.toml

The Alacritty theme files are plain TOML fragments with [colors.*]
tables, matching the format generated on the showcase page.

Usage:
    python3 alacritty/tools/convert_vscode_theme.py
"""

import json
import os
import re

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
VSCODE_THEMES = os.path.join(ROOT, "vscode", "themes")
ALACRITTY_THEMES_DIR = os.path.join(ROOT, "alacritty", "themes")


def hex_color(value):
    """Return the color as a lowercase '#rrggbb[aa]' string for TOML."""
    c = value.strip().lstrip("#")
    if re.fullmatch(r"[0-9a-fA-F]{3}", c):
        c = "".join(ch * 2 for ch in c)
    if not re.fullmatch(r"[0-9a-fA-F]{6,8}", c):
        raise ValueError(f"unsupported color: {value}")
    return f"#{c.lower()}"


def first(colors, *keys):
    for k in keys:
        v = colors.get(k)
        if v:
            return v
    return None


ANSI_NAMES = ["black", "red", "green", "yellow", "blue", "magenta", "cyan", "white"]
ANSI_VSCODE_KEYS = [
    "terminal.ansiBlack", "terminal.ansiRed", "terminal.ansiGreen",
    "terminal.ansiYellow", "terminal.ansiBlue", "terminal.ansiMagenta",
    "terminal.ansiCyan", "terminal.ansiWhite",
    "terminal.ansiBrightBlack", "terminal.ansiBrightRed",
    "terminal.ansiBrightGreen", "terminal.ansiBrightYellow",
    "terminal.ansiBrightBlue", "terminal.ansiBrightMagenta",
    "terminal.ansiBrightCyan", "terminal.ansiBrightWhite",
]


def convert_theme(vscode_path, name):
    with open(vscode_path) as f:
        vscode = json.load(f)
    c = vscode.get("colors", {})

    bg = first(c, "terminal.background", "editor.background")
    fg = first(c, "terminal.foreground", "editor.foreground")
    cursor = first(c, "terminalCursor.foreground", "editorCursor.foreground")
    selection = first(c, "terminal.selectionBackground",
                      "editor.selectionBackground")

    ansi = [first(c, key) for key in ANSI_VSCODE_KEYS]
    if any(v is None for v in ansi):
        raise ValueError(f"missing ANSI colors in {vscode_path}")

    def block(offset):
        return "\n".join(
            f'{ANSI_NAMES[i]:<8} = "{hex_color(ansi[offset + i])}"'
            for i in range(8))

    return f'''# {name} · Alacritty
# Palette sampled from five orchid species.

[colors.primary]
background = "{hex_color(bg)}"
foreground = "{hex_color(fg)}"

[colors.cursor]
text   = "{hex_color(bg)}"
cursor = "{hex_color(cursor)}"

[colors.selection]
text       = "{hex_color(fg)}"
background = "{hex_color(selection)}"

[colors.normal]
{block(0)}

[colors.bright]
{block(8)}
'''


def main():
    os.makedirs(ALACRITTY_THEMES_DIR, exist_ok=True)

    variants = [
        ("orchids-dark-color-theme.json", "Orchids Dark", "dark"),
        ("orchids-light-color-theme.json", "Orchids Light", "light"),
    ]
    for source, display_name, variant in variants:
        toml = convert_theme(os.path.join(VSCODE_THEMES, source), display_name)
        out = os.path.join(ALACRITTY_THEMES_DIR, f"orchids-{variant}.toml")
        with open(out, "w") as f:
            f.write(toml)
        print(f"{display_name}: -> {out}")


if __name__ == "__main__":
    main()
