# Publishing the Orchids iTerm2 theme

iTerm2 does not have a first-party theme registry. Presets are plain
`.itermcolors` JSON files that users import manually. The de-facto community
collection is
[mbadolato/iTerm2-Color-Schemes](https://github.com/mbadolato/iTerm2-Color-Schemes),
whose schemes are also browsable inside iTerm2 itself.

## Before submitting

1. Make sure the generated files are up to date:

   ```sh
   python3 iterm2/tools/convert_vscode_theme.py
   ```

2. Sanity-check both presets in iTerm2
   (**Settings → Profiles → Colors → Color Presets → Import…**) — verify the
   ANSI palette, cursor, and selection colors look right in both dark and
   light modes.

## Submit to the community collection

1. Fork [mbadolato/iTerm2-Color-Schemes](https://github.com/mbadolato/iTerm2-Color-Schemes).
2. Copy `themes/Orchids-Dark.itermcolors` and `themes/Orchids-Light.itermcolors`
   into `schemes/` and add a preview screenshot under `screenshots/`.
3. Open a pull request describing the theme and linking back to this
   repository.

## Alternative distribution

- Attach the `.itermcolors` files to GitHub releases of this repository.
- Link them from the showcase site (`index.html`), which can already generate
  iTerm2 presets client-side.

## Notes

- `.itermcolors` is JSON — there is no versioning or manifest to maintain.
- Keep file names unique inside `schemes/`; `Orchids-Dark.itermcolors` and
  `Orchids-Light.itermcolors` do not collide with existing entries.
