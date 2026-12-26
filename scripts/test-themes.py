"""Release invariants for the declarative Less Noise color themes."""
import json
import re
from pathlib import Path
root = Path(__file__).resolve().parents[1]
manifest = json.loads((root / 'package.json').read_text())
assert manifest['name'] == 'codethread-black'
assert manifest['publisher'] == 'jayantrohila'
assert manifest['displayName'] == 'Less Noise Theme'
assert manifest['contributes']['themes'][0]['id'] == 'Codethread Black'
assert [t['label'] for t in manifest['contributes']['themes']] == ['Less Noise Dark', 'Less Noise Light']
assert not manifest.get('main') and not manifest.get('activationEvents')
for t in manifest['contributes']['themes']:
    theme = json.loads((root / t['path']).read_text())
    c = theme['colors']
    assert len(c) >= 450 and len(theme['tokenColors']) >= 250
    assert all(re.fullmatch(r'#[0-9a-fA-F]{6}(?:[0-9a-fA-F]{2})?', v) for v in c.values())
    for key in ('sideBar.border','editorGroup.border','input.border','tab.border','modernSash.gripForeground','scrollbarSlider.background'):
        assert c[key] == '#00000000', key
    assert c['tab.inactiveBackground'] == c['editorGroupHeader.tabsBackground'] == c['editorGroupHeader.connectedTabsBackground']
    assert c['tab.activeBackground'] == c['editor.background']
    assert c['focusBorder'] != '#00000000'
    assert len({c[f'editorBracketHighlight.foreground{i}'] for i in range(1, 7)}) == 1
    assert all(c[f'editor{k}.foreground'] != '#00000000' for k in ('Error','Warning','Info','Hint'))
    assert len({c[f'editor{k}.foreground'] for k in ('Error','Warning','Info','Hint')}) == 4
    assert len(c['minimapSlider.hoverBackground']) == 9
    assert theme['semanticTokenColors']['decorator']['foreground'] != theme['semanticTokenColors']['type']['foreground']
    print(t['label'], len(c), 'workbench colors;', len(theme['tokenColors']), 'syntax rules')
print('All theme release invariants passed.')
