# Orchids for Alacritty

A light & dark terminal color theme for [Alacritty](https://alacritty.org) —
every hue sampled from five living orchid species.

This is the Alacritty port of the
[Orchids VS Code theme](https://github.com/MatteoGuadrini/orchids/tree/main/vscode).

## Install

Point the `import` directive in your `alacritty.toml` at one of the theme
files:

```toml
import = ["/path/to/orchids/themes/orchids-dark.toml"]
# or
import = ["/path/to/orchids/themes/orchids-light.toml"]
```

Or copy them into Alacritty's config directory and reference them by name:

```sh
mkdir -p ~/.config/alacritty/themes
cp alacritty/themes/*.toml ~/.config/alacritty/themes/
```

then in `alacritty.toml`:

```toml
import = ["~/.config/alacritty/themes/orchids-dark.toml"]
```

Alternatively, paste the contents of a theme file directly into
`alacritty.toml` — Alacritty accepts the `[colors.*]` tables inline.

## Themes

- **Orchids Dark** — `orchids-dark.toml`
- **Orchids Light** — `orchids-light.toml`

## Files

- `themes/orchids-dark.toml` — dark theme (generated)
- `themes/orchids-light.toml` — light theme (generated)
- `../tools/convert_vscode_theme.py` — the shared converter at the
  repository root; converts the VS Code theme JSON to Alacritty TOML.
  Re-run it after editing the VS Code themes (from the repo root):

  ```sh
  python3 tools/convert_vscode_theme.py alacritty
  ```

## Packaging

Alacritty has no extension registry or build step — the `.toml` files in
`themes/` are the distributable artifacts. To distribute them broadly,
contribute them to community theme collections such as
[mbadolato/chezmoi-extras](https://github.com/mbadolato/chezmoi-extras) or
alacritty-theme projects on GitHub.
