#!/usr/bin/env python3
"""Convert the Orchids VS Code themes to Ghostty theme files.

Reads  vscode/themes/orchids-{dark,light}-color-theme.json
Writes ghostty/themes/orchids-{dark,light}.conf

The Ghostty theme files are configuration fragments with color options.
Ghostty does not support alpha in color values, so translucent selection
colors are composited over the terminal background.

Usage:
    python3 ghostty/tools/convert_vscode_theme.py
"""

import json
import os
import re

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
VSCODE_THEMES = os.path.join(ROOT, "vscode", "themes")
GHOSTTY_THEMES_DIR = os.path.join(ROOT, "ghostty", "themes")


def rgb(value):
    """Return '#rrggbb' or '#rrggbbaa' as an (r, g, b, a) tuple."""
    c = value.strip().lstrip("#")
    if re.fullmatch(r"[0-9a-fA-F]{3}", c):
        c = "".join(ch * 2 for ch in c)
    if re.fullmatch(r"[0-9a-fA-F]{6}", c):
        c += "ff"
    if not re.fullmatch(r"[0-9a-fA-F]{8}", c):
        raise ValueError(f"unsupported color: {value}")
    return tuple(int(c[i:i + 2], 16) for i in (0, 2, 4, 6))


def hex_color(value, over=None):
    """Return an opaque lowercase '#rrggbb' string for Ghostty."""
    r, g, b, a = rgb(value)
    if a != 0xFF:
        if over is None:
            raise ValueError(f"translucent color requires a background: {value}")
        br, bg, bb, _ = rgb(over)
        alpha = a / 255
        r = round(r * alpha + br * (1 - alpha))
        g = round(g * alpha + bg * (1 - alpha))
        b = round(b * alpha + bb * (1 - alpha))
    return f"#{r:02x}{g:02x}{b:02x}"


def first(colors, *keys):
    for k in keys:
        v = colors.get(k)
        if v:
            return v
    return None


ANSI_VSCODE_KEYS = [
    "terminal.ansiBlack", "terminal.ansiRed", "terminal.ansiGreen",
    "terminal.ansiYellow", "terminal.ansiBlue", "terminal.ansiMagenta",
    "terminal.ansiCyan", "terminal.ansiWhite",
    "terminal.ansiBrightBlack", "terminal.ansiBrightRed",
    "terminal.ansiBrightGreen", "terminal.ansiBrightYellow",
    "terminal.ansiBrightBlue", "terminal.ansiBrightMagenta",
    "terminal.ansiBrightCyan", "terminal.ansiBrightWhite",
]


def comment_color(vscode):
    for entry in vscode.get("tokenColors", []):
        scopes = entry.get("scope", [])
        if isinstance(scopes, str):
            scopes = [scopes]
        if "comment" in scopes:
            fg = entry.get("settings", {}).get("foreground")
            if fg:
                return fg
    colors = vscode.get("colors", {})
    return first(colors, "panelTitle.inactiveForeground",
                 "input.placeholderForeground")


def convert_theme(vscode_path, name):
    with open(vscode_path) as f:
        vscode = json.load(f)
    c = vscode.get("colors", {})

    bg = first(c, "terminal.background", "editor.background")
    fg = first(c, "terminal.foreground", "editor.foreground")
    cursor = first(c, "terminalCursor.foreground", "editorCursor.foreground")
    selection = first(c, "terminal.selectionBackground",
                      "editor.selectionBackground")
    divider = comment_color(vscode) or fg

    ansi = [first(c, key) for key in ANSI_VSCODE_KEYS]
    if any(v is None for v in ansi):
        raise ValueError(f"missing ANSI colors in {vscode_path}")

    palette = "\n".join(
        f"palette = {i}={hex_color(color)}"
        for i, color in enumerate(ansi))

    return f'''# {name} · Ghostty
# Palette sampled from five orchid species.

{palette}
background = {hex_color(bg)}
foreground = {hex_color(fg)}
cursor-color = {hex_color(cursor)}
cursor-text = {hex_color(bg)}
selection-background = {hex_color(selection, over=bg)}
selection-foreground = {hex_color(fg)}
split-divider-color = {hex_color(divider)}
'''


def main():
    os.makedirs(GHOSTTY_THEMES_DIR, exist_ok=True)

    variants = [
        ("orchids-dark-color-theme.json", "Orchids Dark", "dark"),
        ("orchids-light-color-theme.json", "Orchids Light", "light"),
    ]
    for source, display_name, variant in variants:
        conf = convert_theme(os.path.join(VSCODE_THEMES, source), display_name)
        out = os.path.join(GHOSTTY_THEMES_DIR, f"orchids-{variant}.conf")
        with open(out, "w") as f:
            f.write(conf)
        print(f"{display_name}: -> {out}")


if __name__ == "__main__":
    main()
