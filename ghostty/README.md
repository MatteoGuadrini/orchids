# Orchids for Ghostty

A light & dark terminal color theme for [Ghostty](https://ghostty.org) —
every hue sampled from five living orchid species.

This is the Ghostty port of the
[Orchids VS Code theme](https://github.com/MatteoGuadrini/orchids/tree/main/vscode).

## Install

Copy the theme files into Ghostty's user theme directory:

```sh
mkdir -p ~/.config/ghostty/themes
cp ghostty/themes/*.conf ~/.config/ghostty/themes/
```

Then set the theme in `~/.config/ghostty/config`:

```ini
theme = dark:orchids-dark.conf,light:orchids-light.conf
```

Or use a single variant:

```ini
theme = orchids-dark.conf
```

Ghostty uses the theme filename as the theme name, so keep the `.conf`
extension. Run `ghostty +list-themes` to verify the installed names, then
reload Ghostty with `ctrl+shift+,`.

You can also point `theme` at an absolute path instead of copying the files:

```ini
theme = /path/to/orchids/ghostty/themes/orchids-dark.conf
```

## Themes

- **Orchids Dark** — `orchids-dark.conf`
- **Orchids Light** — `orchids-light.conf`

## Files

- `themes/orchids-dark.conf` — dark theme (generated)
- `themes/orchids-light.conf` — light theme (generated)
- `../tools/convert_vscode_theme.py` — the shared converter at the
  repository root; converts the VS Code theme JSON to Ghostty config
  files. Re-run it after editing the VS Code themes (from the repo root):

  ```sh
  python3 tools/convert_vscode_theme.py ghostty
  ```

## Packaging

Ghostty has no extension registry or build step — the `.conf` files in
`themes/` are the distributable artifacts. Users can copy them into
`~/.config/ghostty/themes/` or reference them by absolute path. To make the
themes available to more users, they can also be contributed to community
Ghostty theme collections or converted into the iTerm2-color-schemes format
that Ghostty uses for its built-in theme set.
