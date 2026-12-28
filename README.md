<p align="center"><img src=".github/brand/readme-banner.png" alt="Less Noise — Less distraction. More code." width="100%" /></p>

# Less Noise Theme

**Less distraction. More code.**

Less Noise is a minimal, focus-first color theme for Visual Studio Code and compatible editors, with a near-black dark theme and clean light theme. Its understated workbench keeps your attention on the editor, while deliberately visible controls and semantic colors help you navigate, edit, and debug.

## Two appearances

| Less Noise Dark | Less Noise Light |
| --- | --- |
| Deep neutral surfaces, light ink, and restrained syntax colors. | Clean white surfaces, dark ink, and restrained syntax colors. |
| <img src=".github/brand/logo-mark-dark.png" alt="Dark logo" width="80" /> | <img src=".github/brand/logo-mark-light.png" alt="Light logo" width="80" /> |

## Screenshots

| Dark | Light |
| --- | --- |
| ![React and TypeScript in Dark](images/screenshots/dark-tsx.png) | ![React and TypeScript in Light](images/screenshots/light-tsx.png) |
| ![JSON configuration in Dark](images/screenshots/dark-json.png) | ![JSON configuration in Light](images/screenshots/light-json.png) |
| ![Python in Dark](images/screenshots/dark-python.png) | ![Python in Light](images/screenshots/light-python.png) |
| ![CSS in Dark](images/screenshots/dark-css.png) | ![CSS in Light](images/screenshots/light-css.png) |
| ![Deliberate diagnostic in Dark](images/screenshots/dark-diagnostics.png) | ![Deliberate diagnostic in Light](images/screenshots/light-diagnostics.png) |

Captures from Visual Studio Code using original example files. The optional [Material Icon Theme](https://marketplace.visualstudio.com/items?itemName=PKief.material-icon-theme) supplies the file icons shown; Less Noise does not bundle or require it.

## Features

- **Code-first hierarchy:** Neutral editor, sidebar, panel and tab surfaces reduce competing visual emphasis.
- **Coordinated palettes:** Dark and light appearances use the same semantic roles, inspired by the [coss ui color system](https://coss.com/ui/docs/styling).
- **Borderless workspace:** Barely tinted sidebar surfaces, muted inactive tabs and controls, and scroll handles that appear only during interaction. Active controls and keyboard focus remain distinct.
- **Readable source:** Neutral syntax places brighter literal values above quieter keys, identifiers and punctuation. Bracket pairs use neutral gray. Selective italic syntax and bold declarations reinforce the same visual hierarchy. A restrained blue family plus a small violet accent distinguishes imports, attribute values, type references, calls and annotations; vivid colors are reserved for meaningful status signals.
- **Terminal:** Dedicated foreground, selection, cursor, and 16 adaptive ANSI colors for both appearances.
- **Everyday workbench:** Explicit colors for settings, command palette, suggestions, notifications, search matches, diagnostics, Git changes, diffs, and debugging.
- **Lightweight:** A declarative theme collection with no activation code or runtime configuration.

## Installation

1. Open Extensions in Visual Studio Code.
2. Search for **Less Noise Theme**.
3. Install the extension, then open **Preferences: Color Theme**.
4. Choose **Less Noise Dark** or **Less Noise Light**.

[Visit the Less Noise website](https://jayantrohila57.github.io/less-noise-theme/) · [View on the Visual Studio Marketplace](https://marketplace.visualstudio.com/items?itemName=JayantRohila.codethread-black) · [View on Open VSX](https://open-vsx.org/extension/jayantrohila/codethread-black)

```sh
code --install-extension JayantRohila.codethread-black
```

### Other VS Code-compatible editors

For Cursor, VSCodium, Windsurf, Kiro, Eclipse Theia, code-server and OpenVSCode Server, use the [Open VSX listing](https://open-vsx.org/extension/jayantrohila/codethread-black) when the editor is configured for Open VSX. VS Code for the Web and GitHub Codespaces use the Marketplace. See the [editor support matrix](https://jayantrohila57.github.io/less-noise-theme/editor-support.md) for the installation routes, source documentation and verification status.

[Download the official standalone VSIX](https://jayantrohila57.github.io/less-noise-theme/downloads/less-noise-2.3.0.vsix) for Cursor, VSCodium, Grok Build, Windsurf / Devin Desktop, Antigravity, Code OSS and code-server. Use **Extensions: Install from VSIX** in the compatible editor. In VSCodium or code-server, the corresponding CLI also supports `--install-extension path/to/file.vsix`.

Installation has been verified in VS Code and Grok Build (isolated profile); other individual editor visual checks are pending. Open VSX publication is live: [Less Noise Theme on Open VSX](https://open-vsx.org/extension/jayantrohila/codethread-black). See the [editor compatibility guide](https://jayantrohila57.github.io/less-noise-theme/#compatibility) for details.

### Existing installations

Less Noise was formerly Codethread Black. The published extension identifier remains `jayantrohila.codethread-black`, and the dark appearance retains its historical settings identifier to preserve existing theme selections and customizations.

## Design

Our goal is a quiet editor that emphasizes code over surrounding interface chrome. Inactive UI is intentionally low-contrast; Less Noise is not a high-contrast accessibility theme. The UI uses a neutral hierarchy, avoids decorative accent colors, and reserves distinct colors for meaningful states and syntax. The COSS UI semantic roles are adapted to VS Code's workbench and terminal rather than copying web CSS verbatim.

<img src=".github/brand/palette.png" alt="Less Noise light and dark palette reference" width="100%" />

The icon's six vertical bars gradually diminish, representing the reduction of visual noise. Both approved SVG variants are in [the brand kit](.github/brand).

## Development and feedback

See [CONTRIBUTING.md](CONTRIBUTING.md) for building and testing both themes. Report visibility and contrast issues through [GitHub Issues](https://github.com/jayantrohila57/less-noise-theme/issues), including the appearance, editor and version, affected area and a screenshot if possible.

[Changelog](CHANGELOG.md) · [Apache-2.0 license](LICENSE.md) · [Sponsor](https://github.com/sponsors/jayantrohila57)

Created by Jayant Rohila.


## Project completion

**MVP: 100% (4/4)** · **Overall: 67% (6/9)** — milestone-based estimate, 2026-12-28.

The MVP includes both theme variants, packaged and tested in VS Code, published marketplace installation, and installation documentation. Overall milestones completed: dark theme, light theme, package, Visual Studio Marketplace publication, Open VSX publication, and website/support documentation. Remaining: full visual testing in additional editors, the 2.3.1 listing/SEO release, and configured website click analytics. Registry compatibility is not equivalent to a tested installation.
