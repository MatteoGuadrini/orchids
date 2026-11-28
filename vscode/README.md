# Orchids Theme for VS Code

A light & dark color theme for VS Code — every hue sampled from five living orchid species.

![Orchids Theme](https://img.shields.io/badge/VS%20Code-Orchids%20Theme-pink?style=for-the-badge)

## Overview

Orchids is a meticulously crafted color theme that draws its palette from the natural beauty of five orchid species:

- **Phalaenopsis** — Delicate pinks and magentas
- **Vanda** — Rich purples and violets
- **Cattleya** — Vibrant fuchsias
- **Paphiopedilum** — Earthy greens and browns
- **Oncidium** — Golden yellows and oranges

Each color in this theme is carefully sampled from these remarkable flowers, creating a harmonious and natural coding environment that's easy on the eyes throughout long coding sessions.

## Features

- **Two Variants**: Light and dark themes to suit your preference and environment
- **14 Syntax Roles**: Comprehensive syntax highlighting for all major programming languages
- **16 ANSI Colors**: Full terminal color support
- **Carefully Balanced Colors**: Optimized contrast ratios for readability
- **Natural Aesthetics**: Colors inspired by nature, not arbitrary selections

## Screenshots

### Orchids Dark
![Orchids Dark Screenshot](https://via.placeholder.com/800x500/1A1322/EFE7F6?text=Orchids+Dark+Preview)

### Orchids Light
![Orchids Light Screenshot](https://via.placeholder.com/800x500/FBF7F1/372542?text=Orchids+Light+Preview)

## Installation

### Via VS Code Marketplace
1. Open VS Code
2. Go to Extensions (Ctrl+Shift+X)
3. Search for "Orchids"
4. Click "Install"

### Manual Installation
1. Download the latest release from the [Releases](https://github.com/your-username/orchids-vscode/releases) page
2. Extract the downloaded zip file
3. In VS Code, go to Extensions (Ctrl+Shift+X)
4. Click the "..." menu in the Extensions view
5. Select "Install from VSIX..."
6. Navigate to the extracted folder and select the `.vsix` file

## Activation

After installation, activate the theme by:

1. Opening the Command Palette (Ctrl+Shift+P or Cmd+Shift+P)
2. Typing "Preferences: Color Theme"
3. Selecting "Orchids Dark" or "Orchids Light"

Or add this to your settings.json:

```json
{
  "workbench.colorTheme": "Orchids Dark"
}
```

## Language Support

Orchids provides optimized syntax highlighting for a wide range of programming languages and file types:

- JavaScript / TypeScript
- Python
- Java
- C / C++
- C#
- Go
- Rust
- Ruby
- PHP
- Swift
- Kotlin
- Scala
- HTML / CSS / SCSS
- JSON / YAML / TOML
- Markdown
- Shell scripts
- SQL
- And many more...

## Customization

You can customize the theme further by overriding specific colors in your VS Code settings. For example:

```json
{
  "workbench.colorCustomizations": {
    "[Orchids Dark]": {
      "editor.background": "#1A1322",
      "editor.foreground": "#EFE7F6"
    }
  }
}
```

## Color Palette

### Orchids Dark
- Background: `#1A1322`
- Panel: `#211831`
- Foreground: `#EFE7F6`
- Keywords: `#B79CF5`
- Functions: `#FA8FC5`
- Types: `#8FB2FF`
- Strings: `#A9CC7E`
- Numbers: `#F2C566`
- Comments: `#7E6F96`

### Orchids Light
- Background: `#FBF7F1`
- Panel: `#F4EDE3`
- Foreground: `#372542`
- Keywords: `#6D48D6`
- Functions: `#C0347E`
- Types: `#315BC4`
- Strings: `#5E7C2B`
- Numbers: `#9E650F`
- Comments: `#8B7A99`

## Contributing

Contributions are welcome! If you'd like to improve the theme:

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Submit a pull request

Please ensure that any color changes maintain the natural aesthetic and proper contrast ratios.

## Reporting Issues

If you encounter any issues or have suggestions:

1. Check existing [Issues](https://github.com/your-username/orchids-vscode/issues)
2. Create a new issue with:
   - A clear description of the problem
   - Screenshots if applicable
   - Your VS Code version
   - The language/file type where the issue occurs

## Packaging

To build the installable `.vsix` package:

```sh
npm install -g @vscode/vsce   # once
vsce package                   # → orchids-theme-<version>.vsix
```

The resulting `.vsix` can be installed via **Extensions → ⋯ → Install from
VSIX...**, or published to the VS Code Marketplace with `vsce publish`.
Full publishing steps (publisher account, token, screenshots, versioning)
are in [PUBLISHING.md](PUBLISHING.md).

## Development

To develop the theme locally:

1. Clone the repository
2. Open the folder in VS Code
3. Press F5 to launch a new VS Code window with the extension loaded
4. Make changes to the theme files
5. Reload the window to see changes

## Credits

This theme is inspired by the natural beauty of orchids and the species that donate their colors to the palette.

- **Phalaenopsis amabilis** — Moon Orchid
- **Vanda sanderiana** — Waling-waling
- **Cattleya** — Queen of Orchids
- **Paphiopedilum** — Lady's Slipper
- **Oncidium** — Dancing Lady Orchid

## License

MIT License - see [LICENSE](LICENSE) file for details

## Other Platforms

Orchids is also available for:
- Zed
- IntelliJ
- iTerm2
- Alacritty
- Ghostty
- Kitty
- Windows Terminal

Visit the [main project page](https://your-website.com) for downloads and installation instructions.

## Changelog

### Version 1.0.0
- Initial release
- Orchids Dark theme
- Orchids Light theme
- Comprehensive syntax highlighting
- Terminal color support

## Support

If you enjoy this theme, please consider:
- ⭐ Starring the repository
- Rating the extension on the VS Code Marketplace
- Sharing it with your colleagues

Thank you for using Orchids! 🌸
