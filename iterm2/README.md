# Orchids for iTerm2

A light & dark terminal color theme for [iTerm2](https://iterm2.com) — every
hue sampled from five living orchid species.

This is the iTerm2 port of the
[Orchids VS Code theme](https://github.com/MatteoGuadrini/orchids/tree/main/vscode).

## Install

1. In iTerm2, open **Settings → Profiles → Colors → Color Presets → Import…**
   and pick one of the `.itermcolors` files from `themes/`.
2. Or copy them into iTerm2's preset directory and restart iTerm2:

   ```sh
   cp iterm2/themes/*.itermcolors "$HOME/Library/Application Support/iTerm2/ColorPresets/"
   ```

3. Select **Orchids Dark** or **Orchids Light** from the **Color Presets**
   dropdown.

## Themes

- **Orchids Dark**
- **Orchids Light**

## Files

- `themes/Orchids-Dark.itermcolors` — dark preset (generated)
- `themes/Orchids-Light.itermcolors` — light preset (generated)
- `../tools/convert_vscode_theme.py` — the shared converter at the
  repository root; converts the VS Code theme JSON to iTerm2 color
  presets. Re-run it after editing the VS Code themes (from the repo root):

  ```sh
  python3 tools/convert_vscode_theme.py iterm2
  ```

## Packaging

iTerm2 has no extension registry or build step — the `.itermcolors` files in
`themes/` are the distributable artifacts. "Publishing" means contributing
them to the community
[iTerm2-Color-Schemes](https://github.com/mbadolato/iTerm2-Color-Schemes)
collection so other users can find them via iTerm2's built-in scheme browser.
See [PUBLISHING.md](PUBLISHING.md) for the full procedure.
