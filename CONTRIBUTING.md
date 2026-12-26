# Contributing to Less Noise

## Local development

1. Clone the repository.
2. Generate both themes: `python3 scripts/build-themes.py`.
3. Open the project in VS Code and launch an Extension Development Host (F5).
4. Test **Less Noise Dark** and **Less Noise Light** with a sample project.

The palette and role mapping live in `scripts/build-themes.py`; change the source, regenerate the themes, and verify both variants. Keep the extension identifier and the legacy dark settings identifier intact.

## Before submitting a change

Check editor syntax, settings, keyboard focus, the command palette, terminal ANSI colors, search, Git diffs and diagnostics, including focused and inactive states. Attach relevant before/after screenshots and avoid unrelated edits.

Build a local package with `npx --yes --package @vscode/vsce vsce package --no-dependencies`. Install the generated VSIX in a test profile, not a production release.

Please open a focused pull request. See [CODE_OF_CONDUCT.md](CODE_OF_CONDUCT.md) and [LICENSE.md](LICENSE.md).
