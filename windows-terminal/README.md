# Orchids for Windows Terminal

A light & dark terminal color theme for
[Windows Terminal](https://github.com/microsoft/terminal) — every hue
sampled from five living orchid species.

This is the Windows Terminal port of the
[Orchids VS Code theme](https://github.com/MatteoGuadrini/orchids/tree/main/vscode).

## Install

Windows Terminal has no theme installer — color schemes live in the
`schemes` array of your `settings.json`.

1. Open Windows Terminal, select the **⌄** arrow in the title bar, then
   **Settings**. This opens `settings.json` in your default editor.
   (You can also press `Ctrl+Shift+,`.)
2. Copy the contents of `themes/orchids-dark.json` or
   `themes/orchids-light.json` into the `"schemes"` array:

   ```json
   "schemes": [
       {
           "name": "Orchids Dark",
           "background": "#1a1322",
           "foreground": "#efe7f6",
           "cursorColor": "#ff8fc5",
           "selectionBackground": "#5e7c2b80",
           "black": "#2b2140",
           "red": "#e5576e",
           "green": "#a9cc7e",
           "yellow": "#f2c566",
           "blue": "#7fd4cb",
           "purple": "#f07fc0",
           "cyan": "#7fd4cb",
           "white": "#d9cfe8",
           "brightBlack": "#5a4b72",
           "brightRed": "#ff7a87",
           "brightGreen": "#c0e39a",
           "brightYellow": "#ffd98a",
           "brightBlue": "#9adfd8",
           "brightPurple": "#ffa5d6",
           "brightCyan": "#9adfd8",
           "brightWhite": "#f2ecf8"
       }
   ]
   ```

3. Apply it to a profile by setting `"colorScheme": "Orchids Dark"` (or
   `"Orchids Light"`) inside that profile's object in the `"profiles"`
   → `"list"` array — or set it once for every profile in `"defaults"`:

   ```json
   "defaults": {
       "colorScheme": "Orchids Dark"
   }
   ```

Windows Terminal follows OS light/dark mode automatically when
`"colorScheme"` is given a pair:

```json
"colorScheme": {
    "light": "Orchids Light",
    "dark": "Orchids Dark"
}
```

Windows Terminal reloads `settings.json` automatically — no restart
needed.

## Themes

- **Orchids Dark** — `themes/orchids-dark.json`
- **Orchids Light** — `themes/orchids-light.json`

Each file is a single scheme object matching the `schemes` entry format;
paste it inside the `"schemes"` array as shown above.

## Files

- `themes/orchids-dark.json` — dark theme (generated)
- `themes/orchids-light.json` — light theme (generated)
- `../tools/convert_vscode_theme.py` — the shared converter at the
  repository root; converts the VS Code theme JSON to Windows Terminal
  scheme files. Re-run it after editing the VS Code themes (from the
  repo root):

  ```sh
  python3 tools/convert_vscode_theme.py windows-terminal
  ```

## Packaging

Windows Terminal has no extension registry — the scheme JSON files in
`themes/` are the distributable artifacts. Users paste them into the
`schemes` array of `settings.json`. To make the themes easier to install,
they can be submitted to community Windows Terminal theme collections
and galleries.
