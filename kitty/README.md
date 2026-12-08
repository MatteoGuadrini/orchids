# Orchids for Kitty

A light & dark terminal color theme for [Kitty](https://sw.kovidgoyal.net/kitty/)
— every hue sampled from five living orchid species.

This is the Kitty port of the
[Orchids VS Code theme](https://github.com/MatteoGuadrini/orchids/tree/main/vscode).

## Install

Copy the theme files into Kitty's user theme directory:

```sh
mkdir -p ~/.config/kitty/themes
cp kitty/themes/*.conf ~/.config/kitty/themes/
```

Then either pick a theme interactively with the themes kitten:

```sh
kitten themes
```

or `include` a theme directly in `~/.config/kitty/kitty.conf`:

```conf
include themes/orchids-dark.conf
# or
include themes/orchids-light.conf
```

The `include` path is resolved relative to `~/.config/kitty/`, so place your
own overrides *after* it if you want them to win. Kitty also supports
switching between light and dark themes automatically when the OS color
scheme changes — select the light and dark variants in `kitten themes` and
choose the save options at the final screen.

You can also `include` the theme files by absolute path without copying
them:

```conf
include /path/to/orchids/kitty/themes/orchids-dark.conf
```

## Themes

- **Orchids Dark** — `orchids-dark.conf`
- **Orchids Light** — `orchids-light.conf`

## Files

- `themes/orchids-dark.conf` — dark theme (generated)
- `themes/orchids-light.conf` — light theme (generated)
- `../tools/convert_vscode_theme.py` — the shared converter at the
  repository root; converts the VS Code theme JSON to Kitty config
  files. Re-run it after editing the VS Code themes (from the repo root):

  ```sh
  python3 tools/convert_vscode_theme.py kitty
  ```

## Packaging

Kitty has no extension registry or build step — the `.conf` files in
`themes/` are the distributable artifacts. Users can copy them into
`~/.config/kitty/themes/`, `include` them by path, or select them via
`kitten themes`. To make the themes available to more users, they can be
contributed to community Kitty theme collections such as
[kovidgoyal/kitty-themes](https://github.com/kovidgoyal/kitty-themes).
