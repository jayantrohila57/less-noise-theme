# Less Noise Theme editor support

Less Noise is a free, declarative, minimal near-black dark and clean light theme for Visual Studio Code-compatible editors. It is published to two registries under the stable identifier `jayantrohila.codethread-black`.

| Editor or environment | Installation source | Verification |
| --- | --- | --- |
| Visual Studio Code desktop | [Microsoft Marketplace](https://marketplace.visualstudio.com/items?itemName=JayantRohila.codethread-black) | Install and both themes visually tested |
| VS Code for the Web | [Marketplace](https://marketplace.visualstudio.com/items?itemName=JayantRohila.codethread-black) ([web extension guide](https://code.visualstudio.com/api/extension-guides/web-extensions)) | Theme rendering not tested |
| GitHub Codespaces | [Marketplace](https://marketplace.visualstudio.com/items?itemName=JayantRohila.codethread-black) ([Codespaces guide](https://docs.github.com/en/codespaces/quickstart)) | Theme rendering not tested |
| Cursor | [Open VSX](https://open-vsx.org/extension/jayantrohila/codethread-black) ([registry transition](https://forum.cursor.com/t/extension-marketplace-changes-transition-to-openvsx/109138/1)) | Registry availability verified; rendering not tested |
| VSCodium | [Open VSX](https://open-vsx.org/extension/jayantrohila/codethread-black) ([extensions documentation](https://github.com/VSCodium/vscodium/blob/master/docs/extensions.md)) | Registry availability verified; rendering not tested |
| Windsurf | [Open VSX](https://open-vsx.org/extension/jayantrohila/codethread-black) ([Windsurf marketplace](https://marketplace.windsurf.com/)) | Registry availability verified; rendering not tested |
| Kiro | [Open VSX](https://open-vsx.org/extension/jayantrohila/codethread-black) ([migration guide](https://kiro.dev/docs/guides/migrating-from-vscode/)) | Registry availability verified; rendering not tested |
| Eclipse Theia | [Open VSX](https://open-vsx.org/extension/jayantrohila/codethread-black) ([extensions guide](https://theia-ide.org/docs/user_install_vscode_extensions/)) | Distribution configuration may vary; rendering not tested |
| code-server | [Open VSX](https://open-vsx.org/extension/jayantrohila/codethread-black) ([docs](https://coder.com/docs/workspaces/workspace-access/code-server)) | Registry configuration may vary; rendering not tested |
| OpenVSCode Server | [Open VSX](https://open-vsx.org/extension/jayantrohila/codethread-black) ([registry configuration](https://github.com/gitpod-io/openvscode-server/blob/main/product.json)) | Registry availability verified; rendering not tested |
| Grok Build | Standalone VSIX | Installation tested in an isolated profile; rendering not tested |
| Code OSS, Devin Desktop, Google Antigravity | Standalone VSIX where supported | Installation/rendering not independently tested |
| TRAE | Standalone VSIX ([extension guide](https://docs.trae.cn/ide_manage-extensions)) | Installation/rendering not independently tested |

Registry availability means the package exists in the registry; it is not a promise that every editor was visually tested. Search for **Less Noise Theme** in the editor's Extensions panel. Select Less Noise Dark or Less Noise Light in the color-theme picker. The underlying VS Code color format is not a native JetBrains or Zed theme; those editors would require separate ports.

Manual fallback: [download VSIX](downloads/less-noise-2.3.0.vsix), verify against [SHA-256](downloads/SHA256SUMS), then use your editor’s supported Install from VSIX command. Never change other preferences to install the theme.

[Website](./) · [Agent instructions](agent-install.md) · [Report a compatibility issue](https://github.com/jayantrohila57/less-noise-theme/issues)
