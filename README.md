# Orchids

A light & dark code color theme for **VS Code**, **Zed**, **IntelliJ-based
IDEs**, **iTerm2**, **Alacritty**, **Ghostty**, **Kitty**, **Obsidian**,
and **Windows Terminal** — every hue sampled from five living orchid
species.

![Orchids](https://img.shields.io/badge/Orchids-light%20%26%20dark-pink?style=for-the-badge)

## The palette

Orchids is a meticulously crafted color theme drawn from the natural beauty
of five orchid species:

- **Phalaenopsis** — delicate pinks and magentas
- **Vanda** — rich purples and violets
- **Cattleya** — vibrant fuchsias
- **Paphiopedilum** — earthy greens and browns
- **Oncidium** — golden yellows and oranges

Each color in the theme is sampled from these flowers, creating a harmonious,
natural coding environment that's easy on the eyes during long sessions.

## Themes

Two variants in each editor:

- **Orchids Dark**
- **Orchids Light**

## Repository layout

```
.
├── index.html            # Showcase site: palette, previews, and theme downloads
├── vscode/               # VS Code extension (themes, icons, screenshots)
│   └── themes/           # orchids-{dark,light}-color-theme.json
├── zed/                  # Zed extension
│   └── themes/orchids.json   # Generated Zed theme family
├── intellij/             # IntelliJ themes
│   ├── themes/           # .icls editor schemes + .theme.json UI descriptors
│   ├── plugin/           # Generated JetBrains theme plugin package
│   └── dist/             # Installable plugin ZIP
├── iterm2/               # iTerm2 color presets
│   └── themes/           # Orchids-{Dark,Light}.itermcolors (generated)
├── alacritty/            # Alacritty themes
│   └── themes/           # orchids-{dark,light}.toml (generated)
├── ghostty/              # Ghostty themes
│   └── themes/           # orchids-{dark,light}.conf (generated)
├── kitty/                # Kitty themes
│   └── themes/           # orchids-{dark,light}.conf (generated)
├── obsidian/             # Obsidian theme
│   ├── theme.css         # .theme-dark/.theme-light variables (generated)
│   └── manifest.json     # Community-directory manifest (generated)
├── windows-terminal/     # Windows Terminal color schemes
│   └── themes/           # orchids-{dark,light}.json (generated)
└── tools/                # VS Code → all flavors theme converter
    └── convert_vscode_theme.py
```

## Installation

Each editor folder ships its own installable theme. Pick yours:

### VS Code — `vscode/`

1. Open VS Code and go to **Extensions** (`Ctrl+Shift+X`).
2. Search for **Orchids** and click **Install** — or download a release
   `.vsix` and use **Install from VSIX...**.
3. Open the Command Palette (`Ctrl+Shift+P`) → **Preferences: Color Theme**
   and choose **Orchids Dark** or **Orchids Light**.

Manual alternative: copy `vscode/themes/orchids-{dark,light}-color-theme.json`
into your VS Code user themes directory and select the theme as above.
Full details: [`vscode/README.md`](vscode/README.md).

### Zed — `zed/`

1. Open the command palette and run `zed: extensions`.
2. Search for **Orchids** and install it — or copy
   `zed/themes/orchids.json` into `~/.config/zed/themes/`.
3. Pick **Orchids Dark** or **Orchids Light** from the theme selector.

Full details: [`zed/README.md`](zed/README.md).

### IntelliJ-based IDEs — `intellij/`

1. Build the plugin archive if needed:

   ```sh
   python3 tools/convert_vscode_theme.py intellij
   ```

   This produces `intellij/dist/Orchids-IntelliJ-Plugin.zip`.
2. In IntelliJ IDEA (or another JetBrains IDE), open
   **Settings → Plugins**, click the gear icon, and choose
   **Install Plugin from Disk**. Select the ZIP and restart the IDE.
3. Open **Settings → Appearance & Behavior → Appearance → Theme** and pick
   **Orchids Dark** / **Orchids Light** (New UI) or **Orchids Islands
   Dark** / **Orchids Islands Light** (Islands UI).

Editor schemes only: import `intellij/themes/Orchids-{Dark,Light}.icls` via
**Settings → Editor → Color Scheme → ⚙ → Import Scheme**. Full details:
[`intellij/README.md`](intellij/README.md).

### iTerm2 — `iterm2/`

1. In iTerm2, open **Settings → Profiles → Colors → Color Presets →
   Import…** and select `iterm2/themes/Orchids-Dark.itermcolors` or
   `iterm2/themes/Orchids-Light.itermcolors`.
2. Pick **Orchids Dark** or **Orchids Light** from the **Color Presets**
   dropdown.

Alternatively, copy the `.itermcolors` files into
`~/Library/Application Support/iTerm2/ColorPresets/` and restart iTerm2.
Full details: [`iterm2/README.md`](iterm2/README.md).

### Alacritty — `alacritty/`

1. Add an `import` directive to your `alacritty.toml` pointing at one of the
   theme files:

   ```toml
   import = ["/path/to/alacritty/themes/orchids-dark.toml"]
   ```

   Or copy `alacritty/themes/*.toml` into `~/.config/alacritty/themes/` and
   import them by name.
2. Restart Alacritty — no further setup needed.

Full details: [`alacritty/README.md`](alacritty/README.md).

### Ghostty — `ghostty/`

1. Copy the theme files into Ghostty's user theme directory:

   ```sh
   mkdir -p ~/.config/ghostty/themes
   cp ghostty/themes/*.conf ~/.config/ghostty/themes/
   ```

2. Set the theme in `~/.config/ghostty/config`:

   ```ini
   theme = dark:orchids-dark.conf,light:orchids-light.conf
   ```

3. Reload Ghostty with `ctrl+shift+,`.

Full details: [`ghostty/README.md`](ghostty/README.md).

### Kitty — `kitty/`

1. Copy the theme files into Kitty's user theme directory:

   ```sh
   mkdir -p ~/.config/kitty/themes
   cp kitty/themes/*.conf ~/.config/kitty/themes/
   ```

2. Either run `kitten themes` and pick **Orchids Dark** or
   **Orchids Light**, or add an `include` directive to
   `~/.config/kitty/kitty.conf`:

   ```conf
   include themes/orchids-dark.conf
   ```

Full details: [`kitty/README.md`](kitty/README.md).

### Windows Terminal — `windows-terminal/`

1. Open Windows Terminal's `settings.json` (**Settings** from the title-bar
   menu, or `Ctrl+Shift+,`).
2. Copy the contents of `windows-terminal/themes/orchids-dark.json` or
   `orchids-light.json` into the `"schemes"` array, then set
   `"colorScheme": "Orchids Dark"` (or `"Orchids Light"`) on a profile or
   in `"defaults"`.

Full details: [`windows-terminal/README.md`](windows-terminal/README.md).

### Obsidian — `obsidian/`

1. Copy `obsidian/manifest.json`, `obsidian/versions.json`, and
   `obsidian/theme.css` into `<vault>/.obsidian/themes/Orchids/` (the
   folder name must match the `name` in `manifest.json`).
2. Open **Settings → Appearance → Themes** and pick **Orchids**.

`theme.css` defines both `.theme-dark` and `.theme-light` variable blocks,
so Obsidian switches schemes automatically with the **Base color scheme**
setting. The file also works as a CSS snippet under
`.obsidian/snippets/`. Full details:
[`obsidian/README.md`](obsidian/README.md).

## Packaging

Each flavor produces (or publishes) a distributable artifact differently.
All generated flavors (Zed, IntelliJ, iTerm2, Alacritty, Ghostty, Kitty,
Obsidian, Windows Terminal) are rebuilt from the VS Code themes by the
shared converter:

```sh
python3 tools/convert_vscode_theme.py          # every flavor
python3 tools/convert_vscode_theme.py kitty    # just one flavor
```

### VS Code — `.vsix` extension

```sh
cd vscode
npm install -g @vscode/vsce   # once
vsce package                   # → orchids-theme-<version>.vsix
```

Then either share the `.vsix` (install via **Extensions → ⋯ → Install from
VSIX...**) or run `vsce publish` to ship it to the Marketplace. Requires a
publisher name and Personal Access Token — see
[`vscode/PUBLISHING.md`](vscode/PUBLISHING.md).

### Zed — extension registry entry

Zed has no build step or packaged archive: the extension *is* the `zed/`
directory in this repo. Publishing means opening a PR that adds this repo as
a submodule to [`zed-industries/extensions`](https://github.com/zed-industries/extensions)
— see [`zed/PUBLISHING.md`](zed/PUBLISHING.md). To try it locally, copy
`zed/themes/orchids.json` into `~/.config/zed/themes/`.

### IntelliJ — plugin ZIP

```sh
python3 tools/convert_vscode_theme.py intellij
```

This regenerates the `.icls` schemes and `.theme.json` descriptors, builds
the plugin under `intellij/plugin/`, and produces the installable archive
`intellij/dist/Orchids-IntelliJ-Plugin.zip`. Users install it via
**Settings → Plugins → ⚙ → Install Plugin from Disk**. Standalone theme
files (`Orchids-{Dark,Light}.icls`, `*.theme.json`) are also in
`intellij/themes/` for manual import.

### iTerm2 — `.itermcolors` presets

```sh
python3 tools/convert_vscode_theme.py iterm2
```

This regenerates `iterm2/themes/Orchids-{Dark,Light}.itermcolors` from the
VS Code themes. There is no build step or archive — the JSON preset files are
the artifacts users import. To distribute them broadly, contribute them to
the community [iTerm2-Color-Schemes](https://github.com/mbadolato/iTerm2-Color-Schemes)
collection — see [`iterm2/PUBLISHING.md`](iterm2/PUBLISHING.md).

### Alacritty — `.toml` theme files

```sh
python3 tools/convert_vscode_theme.py alacritty
```

This regenerates `alacritty/themes/orchids-{dark,light}.toml` from the VS
Code themes. Like iTerm2, the TOML files are the artifacts — there is no
build step. Distribution means contributing them to community theme
collections.

### Ghostty — `.conf` theme files

```sh
python3 tools/convert_vscode_theme.py ghostty
```

This regenerates `ghostty/themes/orchids-{dark,light}.conf` from the VS
Code themes. Like Alacritty, the `.conf` files are the artifacts — there is
no build step. Distribution means sharing the files directly or contributing
them to community Ghostty theme collections.

### Kitty — `.conf` theme files

```sh
python3 tools/convert_vscode_theme.py kitty
```

This regenerates `kitty/themes/orchids-{dark,light}.conf` from the VS
Code themes. Like Ghostty, the `.conf` files are the artifacts — there is
no build step. Distribution means sharing the files directly, contributing
them to community Kitty theme collections, or submitting them to
[kovidgoyal/kitty-themes](https://github.com/kovidgoyal/kitty-themes).

### Obsidian — community theme files

```sh
python3 tools/convert_vscode_theme.py obsidian
```

This regenerates `obsidian/theme.css`, `obsidian/manifest.json`, and
`obsidian/versions.json` from the VS Code themes. The three files are the
distributable artifacts — there is no build step. Users copy them into
`<vault>/.obsidian/themes/Orchids/`; distribution to everyone else means
submitting the repository to the
[Obsidian community directory](https://community.obsidian.md/themes) —
see [`obsidian/README.md`](obsidian/README.md).

### Windows Terminal — scheme JSON files

```sh
python3 tools/convert_vscode_theme.py windows-terminal
```

This regenerates `windows-terminal/themes/orchids-{dark,light}.json` from
the VS Code themes. Like Kitty, the `.json` files are the artifacts — there
is no build step. Users paste a scheme into the `"schemes"` array of
Windows Terminal's `settings.json`; distribution means contributing the
themes to community Windows Terminal theme collections.

## VS Code

See [`vscode/README.md`](vscode/README.md) for installation, customization,
and publishing instructions. The VS Code themes are the source of truth —
edit them first.

## Zed

See [`zed/README.md`](zed/README.md). The Zed theme is generated from the
VS Code themes. After editing `vscode/themes/`, regenerate it with:

```sh
python3 tools/convert_vscode_theme.py zed
```

See [`zed/PUBLISHING.md`](zed/PUBLISHING.md) for how to submit the extension
to the Zed registry.

## IntelliJ

See [`intellij/README.md`](intellij/README.md). The IntelliJ port includes
generated editor color schemes (`.icls`) plus full UI theme descriptors
(`.theme.json`) for JetBrains' New UI and Islands UI, packaged as an
installable plugin in `intellij/dist/`. After editing `vscode/themes/`,
regenerate everything with:

```sh
python3 tools/convert_vscode_theme.py intellij
```

## Showcase site

`index.html` is a self-contained page (no build step) that presents the
theme: the species behind each color, syntax previews, and ready-to-download
theme files for VS Code, Zed, IntelliJ, iTerm2, Alacritty, Ghostty, Kitty,
and Windows Terminal — all generated client-side from the color tokens
embedded in the page. Open it directly in a browser.

## Open source
_Orchids_ is an open source project. Any contribute, It's welcome.

**A great thanks**.

For donations, press this

For me

[![paypal](https://www.paypalobjects.com/en_US/i/btn/btn_donateCC_LG.gif)](https://www.paypal.me/guos)

For [Telethon](http://www.telethon.it/)

The Telethon Foundation is a non-profit organization recognized by the Ministry of University and Scientific and Technological Research.
They were born in 1990 to respond to the appeal of patients suffering from rare diseases.
Come today, we are organized to dare to listen to them and answers, every day of the year.

[Adopt the future](https://www.ioadottoilfuturo.it/)