# Orchids for Zed

A light & dark color theme for [Zed](https://zed.dev) — every hue sampled
from five living orchid species.

This is the Zed port of the
[Orchids VS Code theme](https://github.com/MatteoGuadrini/orchids/tree/main/vscode).

## Install

Search for **Orchids** in Zed's extension registry (`zed: extensions` from the
command palette) and install it, or add the theme files manually to
`~/.config/zed/themes/`.

## Themes

- **Orchids Dark**
- **Orchids Light**

## Files

- `themes/orchids.json` — Zed theme family (generated)
- `../tools/convert_vscode_theme.py` — the shared converter at the
  repository root; converts the VS Code theme JSON to Zed format.
  Re-run it after editing the VS Code themes (from the repo root):

  ```sh
  python3 tools/convert_vscode_theme.py zed
  ```

## Packaging

There is no build step or archive to produce — a Zed extension is just the
contents of this directory (`extension.toml` + `themes/`). "Packaging" means
publishing: add this repo as a submodule to the
[`zed-industries/extensions`](https://github.com/zed-industries/extensions)
registry and open a PR. See [PUBLISHING.md](PUBLISHING.md) for the full
procedure.

For a local install without publishing, copy `themes/orchids.json` into
`~/.config/zed/themes/` and pick **Orchids Dark** or **Orchids Light** from
the theme selector.

## Publishing

See [PUBLISHING.md](PUBLISHING.md) for how to submit this extension to the
Zed extension registry.
