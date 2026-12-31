# Orchids for Obsidian

A light & dark theme for [Obsidian](https://obsidian.md) — every hue
sampled from five living orchid species.

This is the Obsidian port of the
[Orchids VS Code theme](https://github.com/MatteoGuadrini/orchids/tree/main/vscode).

## Install

Copy this folder into your vault's themes directory, renaming it to match
the theme name in `manifest.json`:

```sh
mkdir -p <vault>/.obsidian/themes/Orchids
cp manifest.json versions.json theme.css <vault>/.obsidian/themes/Orchids/
```

Then open **Settings → Appearance → Themes** and pick **Orchids**. The
single `theme.css` covers both color schemes — Obsidian applies the
`.theme-dark` or `.theme-light` block based on the **Base color scheme**
setting, so switching between light and dark mode just works.

The same files also work as a CSS snippet: copy `theme.css` into
`<vault>/.obsidian/snippets/` and enable it under **Settings → Appearance
→ CSS snippets**.

## Themes

- **Orchids Dark** — `.theme-dark` block in `theme.css`
- **Orchids Light** — `.theme-light` block in `theme.css`

## Files

- `theme.css` — both color schemes (generated)
- `manifest.json` — theme manifest for the community directory (generated)
- `versions.json` — theme version → minimum Obsidian version (generated)
- `../tools/convert_vscode_theme.py` — the shared converter at the
  repository root; converts the VS Code theme JSON to an Obsidian theme.
  Re-run it after editing the VS Code themes (from the repo root):

  ```sh
  python3 tools/convert_vscode_theme.py obsidian
  ```

## Packaging

Obsidian themes are distributed through the
[Obsidian community directory](https://community.obsidian.md/themes):
publish this repository (or a dedicated theme repository containing
`manifest.json`, `versions.json`, `theme.css`, `README.md`, and a
`screenshot`) on GitHub and submit it via **Submit your theme** in the
developer docs. Once published, new releases ship automatically through
GitHub Releases — see the
[submission guide](https://docs.obsidian.md/themes/app-themes/submit-theme).
