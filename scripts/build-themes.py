"""Generate the Less Noise dark and light color themes from a single role mapping."""
from pathlib import Path
import json, copy
ROOT=Path(__file__).resolve().parents[1]
SOURCE=ROOT/'themes/syntax-source.json'
# COSS neutral role mapping. Stronger text/focus/selection signals where editor interaction requires them.
PALETTES={
'dark':dict(bg='#161616',fg='#F5F5F5',sidebar='#111111',surface='#1B1B1B',muted='#202020',secondary='#262626',hover='#292929',selection='#363636',border='#FFFFFF08',control='#6B6B6B',subtle='#A3A3A3',disabled='#777777',ring='#737373',primary='#F5F5F5',onprimary='#262626',primaryhover='#E5E5E5',error='#FF6464',warning='#FFE247',info='#59A5FF',success='#37E892',blue='#93C5FD',teal='#5EEAD4',violet='#C4B5FD',syntax='#D4D4D4',comment='#A3A3A3',black='#A3A3A3',white='#F5F5F5',brightblack='#D4D4D4',added='#17392D',removed='#432323',changed='#283951',search='#50421D',searchborder='#FBBF24',shadow='#00000066',scroll='#525252',scrollhover='#737373'),
'light':dict(bg='#FFFFFF',fg='#262626',sidebar='#FAFAFA',surface='#FFFFFF',muted='#F5F5F5',secondary='#F5F5F5',hover='#F0F0F0',selection='#E5E5E5',border='#0000000A',control='#8A8A8A',subtle='#595959',disabled='#767676',ring='#737373',primary='#262626',onprimary='#FAFAFA',primaryhover='#404040',error='#B91C1C',warning='#92400E',info='#1D4ED8',success='#047857',blue='#1D4ED8',teal='#0F766E',violet='#6D28D9',syntax='#404040',comment='#595959',black='#262626',white='#595959',brightblack='#404040',added='#D8F3E6',removed='#FCE3E4',changed='#E2EDFC',search='#FDE8AE',searchborder='#92400E',shadow='#00000024',scroll='#B5B5B5',scrollhover='#8C8C8C')
}
# Explicit workbench roles rather than generic "invert everything".
GROUPS={
'bg': 'editor.background editorGutter.background editorGroup.emptyBackground editorStickyScroll.background breadcrumb.background minimap.background agents.background walkThrough.embeddedEditorBackground',
'sidebar': 'activityBar.background sideBar.background sideBarSectionHeader.background titleBar.activeBackground titleBar.inactiveBackground statusBar.background statusBar.noFolderBackground statusBar.inactiveBackground panel.background editorGroupHeader.tabsBackground tab.inactiveBackground tab.unfocusedInactiveBackground terminal.background agentsPanel.background surface.background',
'surface':'menu.background dropdown.listBackground editorWidget.background editorSuggestWidget.background editorHoverWidget.background peekViewEditor.background peekViewEditorGutter.background peekViewResult.background peekViewTitle.background notifications.background notificationCenterHeader.background debugToolBar.background debugExceptionWidget.background editorMarkerNavigation.background listFilterWidget.background quickInput.background quickInputTitle.background breadcrumbPicker.background agentsChatInput.background',
'fg':'foreground activityBar.foreground sideBar.foreground sideBarTitle.foreground sideBarSectionHeader.foreground list.inactiveSelectionForeground list.hoverForeground list.activeSelectionForeground list.focusForeground statusBar.foreground statusBar.noFolderForeground titleBar.activeForeground menubar.selectionForeground menu.foreground menu.selectionForeground input.foreground inputOption.activeForeground editor.foreground editorCursor.foreground editorLineNumber.activeForeground editorLink.activeForeground panelTitle.activeForeground terminal.foreground terminalCursor.foreground editorWidget.foreground pickerGroup.foreground notifications.foreground notificationCenterHeader.foreground editorSuggestWidget.foreground editorHoverWidget.foreground peekViewResult.fileForeground peekViewResult.lineForeground peekViewResult.selectionForeground peekViewTitleLabel.foreground checkbox.foreground dropdown.foreground settings.headerForeground breadcrumb.focusForeground breadcrumb.activeSelectionForeground tab.activeForeground tab.hoverForeground quickInput.foreground quickInputList.focusForeground quickInputList.focusIconForeground quickInputList.focusHighlightForeground editorSuggestWidget.selectedForeground commandCenter.foreground commandCenter.activeForeground agentsPanel.foreground agentsChatInput.foreground agentsNewSessionButton.foreground surface.foreground settings.textInputForeground settings.numberInputForeground settings.dropdownForeground settings.checkboxForeground inputValidation.errorForeground inputValidation.infoForeground inputValidation.warningForeground',
'subtle':'activityBar.inactiveForeground titleBar.inactiveForeground editorLineNumber.foreground editorCodeLens.foreground panelTitle.inactiveForeground breadcrumb.foreground tab.inactiveForeground tab.unfocusedActiveForeground tab.unfocusedInactiveForeground peekViewTitleDescription.foreground icon.foreground input.placeholderForeground descriptionForeground editorInlayHint.foreground editor.placeholder.foreground agentsChatInput.placeholderForeground gitDecoration.ignoredResourceForeground',
'disabled':'disabledForeground list.invalidItemForeground',
'primary':'button.background badge.background activityBarBadge.background extensionButton.prominentBackground agentsBadge.background agentsUnreadBadge.background progressBar.background statusBarItem.prominentBackground',
'onprimary':'button.foreground badge.foreground activityBarBadge.foreground extensionButton.prominentForeground agentsBadge.foreground agentsUnreadBadge.foreground statusBarItem.prominentForeground',
'primaryhover':'button.hoverBackground extensionButton.prominentHoverBackground statusBarItem.prominentHoverBackground',
'secondary':'button.secondaryBackground input.background checkbox.background dropdown.background settings.textInputBackground settings.numberInputBackground settings.dropdownBackground settings.checkboxBackground commandCenter.background editorInlayHint.background',
'muted':'editor.lineHighlightBackground editor.findRangeHighlightBackground editor.rangeHighlightBackground editor.hoverHighlightBackground editor.foldBackground editorStickyScrollHover.background editorGroupHeader.connectedTabsBackground settings.focusedRowBackground chat.requestBubbleBackground',
'hover':'activityBar.activeBackground list.hoverBackground menu.selectionBackground menubar.selectionBackground tab.hoverBackground statusBarItem.hoverBackground button.secondaryHoverBackground toolbar.hoverBackground commandCenter.activeBackground chat.requestBubbleHoverBackground agentsNewSessionButton.hoverBackground',
'selection':'selection.background list.activeSelectionBackground list.inactiveSelectionBackground list.dropBackground list.focusBackground inputOption.activeBackground editor.selectionBackground editor.inactiveSelectionBackground editor.selectionHighlightBackground editor.wordHighlightBackground editor.wordHighlightStrongBackground editorBracketMatch.background terminal.selectionBackground terminal.inactiveSelectionBackground editorSuggestWidget.selectedBackground peekViewResult.selectionBackground sideBar.dropBackground statusBarItem.activeBackground quickInputList.focusBackground toolbar.activeBackground minimap.selectionHighlight',
'border':'activityBar.border sideBar.border sideBarSectionHeader.border statusBar.border statusBar.noFolderBorder titleBar.border menu.separatorBackground menu.border editorGroup.border panel.border terminal.border editorGroupHeader.border editorGroupHeader.tabsBorder tab.border tab.lastPinnedBorder editorWidget.border editorWidget.resizeBorder pickerGroup.border debugToolBar.border notificationToast.border notificationCenter.border notifications.border editorSuggestWidget.border editorHoverWidget.border peekView.border panelSection.border panelSectionHeader.border debugExceptionWidget.border editorOverviewRuler.border editorIndentGuide.background editorIndentGuide.background1 tree.indentGuidesStroke editorRuler.foreground widget.border editorStickyScroll.border agentsPanel.border surface.border button.secondaryBorder',
'control':'input.border checkbox.border dropdown.border button.border settings.textInputBorder settings.numberInputBorder settings.dropdownBorder settings.checkboxBorder commandCenter.border commandCenter.activeBorder agentsChatInput.border agentsNewSessionButton.border editorIndentGuide.activeBackground editorIndentGuide.activeBackground1 tree.inactiveIndentGuidesStroke editorWhitespace.foreground',
'ring':'focusBorder inputOption.activeBorder list.focusOutline listFilterWidget.outline editorBracketMatch.border editor.wordHighlightBorder editor.wordHighlightStrongBorder editor.selectionHighlightBorder editor.findRangeHighlightBorder editor.rangeHighlightBorder editor.lineHighlightBorder editorOverviewRuler.findMatchForeground activityBar.activeFocusBorder statusBar.focusBorder statusBarItem.focusBorder editorSuggestWidget.focusOutline agentsChatInput.focusBorder settings.focusedRowBorder peekViewEditor.matchHighlightBorder',
'info':'textLink.foreground textLink.activeForeground editorInfo.foreground editorGutter.modifiedBackground minimapGutter.modifiedBackground notificationsInfoIcon.foreground editorMarkerNavigationInfo.background list.highlightForeground editorSuggestWidget.highlightForeground gitDecoration.modifiedResourceForeground gitDecoration.stageModifiedResourceForeground gitDecoration.submoduleResourceForeground listFilterWidget.outline notificationLink.foreground editorOverviewRuler.modifiedForeground editorOverviewRuler.infoForeground debugIcon.breakpointCurrentStackframeForeground',
'success':'editorGutter.addedBackground minimapGutter.addedBackground gitDecoration.addedResourceForeground gitDecoration.untrackedResourceForeground editorOverviewRuler.addedForeground testing.iconPassed',
'warning':'editorWarning.foreground minimap.warningHighlight notificationsWarningIcon.foreground editorMarkerNavigationWarning.background editorOverviewRuler.warningForeground list.warningForeground gitDecoration.conflictingResourceForeground testing.iconQueued',
'error':'errorForeground editorError.foreground minimap.errorHighlight listFilterWidget.noMatchesOutline notificationsErrorIcon.foreground editorMarkerNavigationError.background gitDecoration.deletedResourceForeground gitDecoration.stageDeletedResourceForeground editorOverviewRuler.deletedForeground editorOverviewRuler.errorForeground editorGutter.deletedBackground minimapGutter.deletedBackground list.errorForeground debugIcon.breakpointForeground testing.iconFailed testing.iconErrored',
'added':'diffEditor.insertedTextBackground diffEditor.insertedLineBackground diffEditor.insertedTextBorder merge.currentHeaderBackground merge.currentContentBackground',
'removed':'diffEditor.removedTextBackground diffEditor.removedLineBackground diffEditor.removedTextBorder',
'changed':'merge.incomingHeaderBackground merge.incomingContentBackground statusBar.debuggingBackground statusBarItem.remoteBackground editorInfo.background inputValidation.infoBackground',
'search':'editor.findMatchBackground editor.findMatchHighlightBackground minimap.findMatchHighlight peekViewEditor.matchHighlightBackground peekViewResult.matchHighlightBackground merge.commonHeaderBackground merge.commonContentBackground editorWarning.background inputValidation.warningBackground',
'searchborder':'editor.findMatchBorder editor.findMatchHighlightBorder inputValidation.warningBorder',
'shadow':'scrollbar.shadow widget.shadow',
'scroll':'scrollbarSlider.background minimapSlider.background',
'scrollhover':'scrollbarSlider.hoverBackground scrollbarSlider.activeBackground minimapSlider.hoverBackground minimapSlider.activeBackground',
}
def make(mode,p):
    colors={}
    for role,keys in GROUPS.items():
        colors.update((k,p[role]) for k in keys.split())
    for k in ('tab.activeBackground','tab.unfocusedActiveBackground','activityBar.activeBorder','activityBarTop.activeBorder','tab.activeBorderTop','panelTitle.activeBorder','terminal.tab.activeBorder'):
        colors[k]=p['bg'] if 'Background' in k else p['ring']
    for k in ('tab.activeBorder','tab.hoverBorder','menu.selectionBorder','menubar.selectionBorder','statusBar.debuggingBorder','diffEditor.border','editorOverviewRuler.background','editorError.border','editorWarning.border','editorInfo.border'):
        colors[k]='#00000000'
    for k in ('button.secondaryForeground','statusBar.debuggingForeground','statusBarItem.remoteForeground','editorGutter.foldingControlForeground','editorGutter.commentRangeForeground','terminalCursor.background'):
        colors[k]=p['bg'] if k=='terminalCursor.background' else p['fg']
    colors['editorError.background']=p['removed'];colors['inputValidation.errorBackground']=p['removed'];colors['inputValidation.errorBorder']=p['error'];colors['inputValidation.infoBorder']=p['info']
    colors['terminal.selectionForeground']=p['fg']
    # Match COSS ordinary/sidebar border alpha; control and focus boundaries are deliberately stronger.
    for key in ('sideBar.border','sideBarSectionHeader.border','activityBar.border'):
        colors[key]='#FFFFFF06' if mode=='dark' else '#00000008'
    colors['editorCursor.background']=p['bg']
    for k in ('editor.lineHighlightBorder','editor.rangeHighlightBorder','editor.findRangeHighlightBorder'):
        colors[k]='#00000000'
    ansi={'Black':'black','Red':'error','Green':'success','Yellow':'warning','Blue':'info','Magenta':'violet','Cyan':'teal','White':'white','BrightBlack':'brightblack','BrightRed':'error','BrightGreen':'success','BrightYellow':'warning','BrightBlue':'blue','BrightMagenta':'violet','BrightCyan':'teal','BrightWhite':'fg'}
    for name,role in ansi.items(): colors['terminal.ansi'+name]=p[role]
    colors['editorOverviewRuler.background']='#00000000'
    # Retain all 16 independently readable terminal colors. ANSI black/white are intentionally adaptive.
    bright = {'dark': {'White':'#D4D4D4','BrightWhite':'#FFFFFF','BrightBlack':'#B5B5B5','BrightRed':'#FCA5A5','BrightGreen':'#6EE7B7','BrightYellow':'#FDE68A','BrightBlue':'#93C5FD','BrightMagenta':'#DDD6FE','BrightCyan':'#99F6E4'},'light':{'BrightWhite':'#404040','BrightBlack':'#4B4B4B','BrightRed':'#991B1B','BrightGreen':'#065F46','BrightYellow':'#78350F','BrightBlue':'#1E40AF','BrightMagenta':'#5B21B6','BrightCyan':'#115E59'}}[mode]
    for key,value in bright.items(): colors['terminal.ansi'+key]=value
    # Existing scopes preserved; changed to coordinated readable ink and subdued syntax colors.
    src=json.loads(SOURCE.read_text())
    remap={'#b4b4b8':p['syntax'],'#ffffff':p['fg'],'#6e819f':p['blue'],'#76abae':p['teal'],'#6e9c9f':p['teal'],'#303841':p['comment'],'#f44747':p['error']}
    tokens=copy.deepcopy(src['tokenColors'])
    for token in tokens:
        s=token.get('settings',{}); old=s.get('foreground')
        if old in remap:s['foreground']=remap[old]
    semantic=copy.deepcopy(src['semanticTokenColors'])
    for s in semantic.values():
        if isinstance(s,dict) and s.get('foreground') in remap:s['foreground']=remap[s['foreground']]
    semantic.update({'comment':{'foreground':p['comment']},'string':{'foreground':p['teal']},'keyword':{'foreground':p['blue']},'number':{'foreground':p['violet']},'type':{'foreground':p['blue']},'function':{'foreground':p['fg']},'variable':{'foreground':p['syntax']},'parameter':{'foreground':p['syntax']}})
    if mode=='dark':
        # Reduce foreground distance from the editor surface by 25%. Preserve readable contrast.
        def rgb(value): return tuple(int(value[i:i+2],16) for i in (1,3,5))
        def lum(value):
            vals=[v/255 for v in rgb(value)]
            vals=[v/12.92 if v<=.04045 else ((v+.055)/1.055)**2.4 for v in vals]
            return sum(x*y for x,y in zip(vals,(.2126,.7152,.0722)))
        def ratio(a,b):
            x,y=sorted((lum(a),lum(b)))
            return (y+.05)/(x+.05)
        def tone(value,bg):
            for amount in range(25,-1,-1):
                v='#'+''.join(f'{round(x*(1-amount/100)+y*amount/100):02X}' for x,y in zip(rgb(value),rgb(bg)))
                if ratio(v,bg)>=4.5:return v
            return value
        for key in ('editor.foreground','editorLineNumber.foreground','editorLineNumber.activeForeground','editorCodeLens.foreground','editorLink.activeForeground','editor.placeholder.foreground'):
            colors[key]=tone(colors[key],p['bg'])
        colors['editorInlayHint.foreground']=tone(colors['editorInlayHint.foreground'],colors['editorInlayHint.background'])
        for token in tokens:
            settings=token.get('settings',{})
            if settings.get('foreground') and settings['foreground'] not in {p['info'],p['success'],p['warning'],p['error']}: settings['foreground']=tone(settings['foreground'],p['bg'])
        for settings in semantic.values():
            if isinstance(settings,dict) and settings.get('foreground') and settings['foreground'] not in {p['info'],p['success'],p['warning'],p['error']}: settings['foreground']=tone(settings['foreground'],p['bg'])
    # Less Noise hierarchy: all ordinary syntax is neutral; values carry more ink than keys.
    # Only actual status/diagnostic tokens use semantic color.
    value_ink='#F5F5F5' if mode=='dark' else '#171717'
    key_ink='#A3A3A3' if mode=='dark' else '#666666'
    ordinary_ink=colors['editor.foreground']
    bracket_ink='#D4D4D4' if mode=='dark' else '#404040'
    for i in range(1,7):
        colors[f'editorBracketHighlight.foreground{i}']=bracket_ink
        colors[f'editorBracketPairGuide.background{i}']=p['border']
        colors[f'editorBracketPairGuide.activeBackground{i}']=p['control']
    colors['editorBracketHighlight.unexpectedBracket.foreground']=p['error']
    for token in tokens:
        settings=token.get('settings',{})
        if 'foreground' not in settings: continue
        scope=token.get('scope','')
        scope=','.join(scope) if isinstance(scope,list) else scope
        lower=scope.lower()
        if any(x in lower for x in ('invalid','message.error','error-token','markup.deleted')):
            ink=p['error']
        elif any(x in lower for x in ('markup.inserted','success-token')):
            ink=p['success']
        elif any(x in lower for x in ('warn-token','markup.changed')):
            ink=p['warning']
        elif 'info-token' in lower:
            ink=p['info']
        elif any(x in lower for x in ('property-name','object-literal.key','property.object','dictionary.json > string.quoted.json','variable.other.property','support.variable.property')):
            ink=key_ink
        elif any(x in lower for x in ('punctuation','comment','bracket')):
            ink=colors['editorCodeLens.foreground'] if 'comment' in lower else bracket_ink
        elif any(x in lower for x in ('string','constant.numeric','constant.language','property-value','constant.character','constant.other')):
            ink=value_ink
        else:
            ink=ordinary_ink if settings['foreground']!=p['comment'] else colors['editorCodeLens.foreground']
        settings['foreground']=ink
    tokens.extend([
        {'scope':['meta.object-literal.key','meta.object-literal.key string','support.type.property-name.json','support.type.property-name','meta.property-name','variable.other.property','support.variable.property'], 'settings':{'foreground':key_ink}},
        {'scope':['string','constant.numeric','constant.language.boolean','constant.language.null','constant.language.undefined','source.json meta.structure.dictionary.json > value.json > string.quoted.json','source.json meta.structure.array.json > value.json > string.quoted.json'], 'settings':{'foreground':value_ink}},
        {'scope':['punctuation.section.brackets','punctuation.section.block','punctuation.definition.tag.begin','punctuation.definition.tag.end','punctuation.definition.tag','meta.brace','punctuation.definition.block','punctuation.definition.string.begin','punctuation.definition.string.end','punctuation.separator'], 'settings':{'foreground':bracket_ink}}
    ])
    # A single gentle accent for module paths and JSX/HTML attribute values.
    # Other strings and object values remain neutral. Delimiters are separately muted.
    accent_ink='#91B4E0' if mode=='dark' else '#245A9D'
    tokens.append({'name':'Selective module and attribute accent','scope':[
        'meta.import.ts string.quoted','meta.import.tsx string.quoted','meta.import.js string.quoted','meta.import.jsx string.quoted',
        'meta.import-equals.external.ts string.quoted','meta.import-equals.external.tsx string.quoted',
        'meta.export.ts string.quoted','meta.export.tsx string.quoted',
        'meta.tag.attributes.tsx string.quoted','meta.tag.attributes.jsx string.quoted',
        'meta.tag string.quoted.double.html','meta.tag string.quoted.single.html'
    ],'settings':{'foreground':accent_ink}})
    tokens.append({'name':'Muted punctuation in accented contexts','scope':[
        'meta.import.ts string.quoted punctuation.definition.string',
        'meta.import.tsx string.quoted punctuation.definition.string',
        'meta.import.js string.quoted punctuation.definition.string',
        'meta.import.jsx string.quoted punctuation.definition.string',
        'meta.import-equals.external.ts string.quoted punctuation.definition.string',
        'meta.import-equals.external.tsx string.quoted punctuation.definition.string',
        'meta.export.ts string.quoted punctuation.definition.string',
        'meta.export.tsx string.quoted punctuation.definition.string',
        'meta.tag.attributes.tsx string.quoted punctuation.definition.string',
        'meta.tag.attributes.jsx string.quoted punctuation.definition.string',
        'meta.tag string.quoted punctuation.definition.string'
    ],'settings':{'foreground':bracket_ink}})
    # Imported binding names are bright; grammar-specific import/type/from/as tokens stay quiet.
    tokens.extend([
        {'name':'Bright imported identifiers','scope':[
            f'meta.import.{lang} variable.other.readwrite' for lang in ('ts','tsx','js','jsx')
        ]+[f'meta.import.{lang} variable.other.readwrite.alias' for lang in ('ts','tsx','js','jsx')]+[
            'meta.import-equals.external.ts variable.other.readwrite.alias',
            'meta.import-equals.external.tsx variable.other.readwrite.alias',
            'meta.import-equals.internal.ts variable.other.readwrite.alias',
            'meta.import-equals.internal.tsx variable.other.readwrite.alias',
            'meta.import entity.name.type.module'
        ],'settings':{'foreground':value_ink}},
        {'name':'Quiet import grammar','scope':[
            f'meta.import.{lang} keyword.control.{keyword}' for lang in ('ts','tsx','js','jsx') for keyword in ('import','type','from','as','default')
        ],'settings':{'foreground':ordinary_ink}}
    ])
    # Dim only string delimiters; their contents retain the high-ink value color.
    quote_ink=bracket_ink
    tokens.append({'name':'Quiet string quotation marks', 'scope':[
        'punctuation.definition.string','punctuation.definition.string.begin','punctuation.definition.string.end',
        'punctuation.definition.string.template.begin','punctuation.definition.string.template.end',
        'punctuation.string','string.quoted punctuation.definition.string',
        'source.json meta.structure.dictionary.json > string.quoted.json > punctuation.string',
        'source.json meta.structure.dictionary.json > value.json > string.quoted.json > punctuation.definition.string',
        'support.type.property-name.json punctuation','support.type.property-name.json punctuation.definition.string',
        'meta.object-literal.key punctuation.definition.string','string.quoted.single punctuation.definition.string',
        'string.quoted.double punctuation.definition.string','string.template punctuation.definition.string',
        'punctuation.definition.string.begin.html','punctuation.definition.string.end.html'
    ], 'settings':{'foreground':quote_ink}})
    semantic.update({k:{'foreground':value_ink} for k in ('number','boolean','enumMember','variable.constant')})
    semantic.pop('string',None)
    semantic.update({k:{'foreground':key_ink} for k in ('property','parameter','variable','variable.defaultLibrary','property.readonly')})
    semantic.update({k:{'foreground':ordinary_ink} for k in ('keyword','type','class','interface','namespace','function','method','operator','typeParameter')})
    # Declaration names stand out against muted declaration keywords.
    declaration_ink='#E0E0E0' if mode=='dark' else '#262626'
    tokens.append({'name':'Clear declaration names','scope':[
        'entity.name.type.alias','entity.name.type.class','entity.name.type.interface','entity.name.type.enum',
        'entity.name.type.module','entity.name.function',
        'meta.definition.variable variable.other.readwrite','meta.definition.variable variable.other.constant',
        'meta.definition.variable entity.name.function',
        'meta.definition.function entity.name.function','meta.definition.method entity.name.function'
    ], 'settings':{'foreground':declaration_ink}})
    semantic.update({f'{kind}.declaration':{'foreground':declaration_ink} for kind in (
        'type','class','interface','enum','struct','variable','parameter','function','method','namespace','typeParameter'
    )})
    # Member access: brighten the accessed member, not the receiving object or literal key.
    member_ink=declaration_ink
    tokens.append({'name':'Clear accessed member names','scope':[
        'variable.other.property','variable.other.object.property','variable.other.constant.object.property',
        'variable.other.constant.property','support.variable.property','variable.object.property',
        'meta.function-call entity.name.function','meta.function-call support.function',
        'meta.property.object variable.other.property'
    ],'settings':{'foreground':member_ink}})
    tokens.append({'name':'Quiet object keys and receiver identifiers','scope':[
        'meta.object-literal.key','meta.object-literal.key string','support.type.property-name.json',
        'variable.other.object','variable.other.constant.object'
    ],'settings':{'foreground':key_ink}})
    semantic.update({'property':{'foreground':member_ink},'property.readonly':{'foreground':member_ink},
        'property.declaration':{'foreground':key_ink},'property.declaration.readonly':{'foreground':key_ink},
        'method':{'foreground':member_ink}})
    # Give commentary its own quieter neutral role instead of borrowing code-lens ink.
    comment_ink='#7B7B7B' if mode=='dark' else '#707070'
    tokens.append({'name':'Quiet comments','scope':['comment','comment.line','comment.block','comment.block.documentation','punctuation.definition.comment','punctuation.definition.comment.begin','punctuation.definition.comment.end','string.comment'],'settings':{'foreground':comment_ink}})
    semantic['comment']={'foreground':comment_ink}
    # Border hierarchy: structural separators, selected-state cues, keyboard focus, and semantic errors.
    # Distinct backgrounds already signal ordinary selections; perimeter lines should not dominate.
    for k in ('tab.activeBorderTop','activityBar.activeBorder','activityBarTop.activeBorder',
              'panelTitle.activeBorder','terminal.tab.activeBorder'):
        colors[k]='#525252' if mode=='dark' else '#A3A3A3'
    for k in ('editor.selectionHighlightBorder','editor.wordHighlightBorder','editor.wordHighlightStrongBorder',
              'editorBracketMatch.border','peekViewEditor.matchHighlightBorder','tab.unfocusedActiveBorder',
              'tab.unfocusedActiveBorderTop','tab.unfocusedHoverBorder','contrastBorder','contrastActiveBorder'):
        colors[k]='#00000000'
    for k in ('button.border','button.secondaryBorder','commandCenter.border','commandCenter.activeBorder',
              'agentsNewSessionButton.border','textBlockQuote.border','sideBarStickyScroll.border',
              'editorGroup.focusedEmptyBorder','editorGroup.dropIntoPromptBorder',
              'panelInput.border','panelSectionHeader.border','inlineChat.border','chat.requestBorder',
              'chat.inputBorder','notebook.cellBorderColor','notebook.inactiveFocusedCellBorder',
              'notebook.inactiveSelectedCellBorder','notebook.outputContainerBorderColor'):
        colors[k]=p['border']
    colors['chat.inputWorkingBorderColor1']=p['ring']
    colors['chat.inputWorkingBorderColor2']=p['ring']
    for k in ('notebook.focusedCellBorder','notebook.focusedEditorBorder','chat.inputFocusBorder','terminal.focusBorder'):
        colors[k]=p['ring']
    # Copilot's onboarding/notice cards use input.border directly, including severity-info.
    # Follow COSS input alpha rather than using the higher-contrast focus outline for idle surfaces.
    input_edge='#FFFFFF0A' if mode=='dark' else '#0000000D'
    for k in ('input.border','dropdown.border','agentsChatInput.border','settings.textInputBorder',
              'settings.numberInputBorder','settings.dropdownBorder','commandCenter.border','panelInput.border'):
        colors[k]=input_edge
    # Explorer: distinguish selection by background, not repeated bright row outlines.
    colors['list.inactiveFocusOutline']='#00000000'
    colors['list.focusAndSelectionOutline']=p['ring']
    colors['tree.inactiveIndentGuidesStroke']=p['border']
    colors['tree.indentGuidesStroke']='#FFFFFF19' if mode=='dark' else '#00000019'
    colors['list.dropBetweenBackground']=p['ring']
    # Explorer hierarchy follows COSS sidebar foreground (foreground mixed over sidebar).
    colors['sideBar.foreground']='#636363' if mode=='dark' else '#929292'
    colors['sideBarSectionHeader.foreground']=colors['sideBar.foreground']
    colors['list.hoverForeground']='#D4D4D4' if mode=='dark' else '#404040'
    colors['list.activeSelectionForeground']=p['fg']
    colors['list.inactiveSelectionForeground']=p['fg']
    colors['list.focusForeground']=p['fg']
    colors['list.deemphasizedForeground']=colors['sideBar.foreground']
    # Less Noise workbench chrome: inactive UI recedes, active controls and semantic status remain clear.
    inactive_ink=colors['sideBar.foreground']
    base_ink='#BDBDBD' if mode=='dark' else '#404040'
    for k in ('activityBar.inactiveForeground','activityBarTop.inactiveForeground','icon.foreground',
              'tab.inactiveForeground','tab.unfocusedInactiveForeground','panelTitle.inactiveForeground',
              'titleBar.inactiveForeground','breadcrumb.foreground','statusBar.foreground','statusBar.noFolderForeground',
              'descriptionForeground','sideBarSectionHeader.foreground','commandCenter.inactiveForeground',
              'agentsNewSessionButton.foreground','tab.unfocusedActiveForeground'):
        colors[k]=inactive_ink
    for k in ('foreground','titleBar.activeForeground','sideBarTitle.foreground','commandCenter.foreground',
              'menu.foreground','notificationCenterHeader.foreground','quickInput.foreground'):
        colors[k]=base_ink
    for k in ('activityBar.foreground','activityBarTop.foreground','tab.activeForeground','panelTitle.activeForeground',
              'breadcrumb.focusForeground','breadcrumb.activeSelectionForeground','commandCenter.activeForeground',
              'list.activeSelectionForeground','list.focusForeground','list.inactiveSelectionForeground','tab.hoverForeground'):
        colors[k]=p['fg']
    # The final 15% reduction targets inactive icon ink; textual labels retain distinct contrast.
    idle_icon='#636363' if mode=='dark' else '#B3B3B3'
    for k in ('activityBar.inactiveForeground','activityBarTop.inactiveForeground','icon.foreground'):
        colors[k]=idle_icon
    # Errors in code must be immediately visible, without turning ordinary diff surfaces bright red.
    colors['editorError.background']='#C12A32' if mode=='dark' else '#FECACA'
    colors['editorError.foreground']=p['error']
    colors['editorError.border']='#00000000'
    # Same-hue status pairs: native validation/messages and optional Error Lens decorations.
    pairs={
        'dark': {'error':('#C12A32','#FFF0F0'),'info':('#174DB2','#E6F1FF'),
                 'warning':('#93630A','#FFF7CC'),'success':('#087A4F','#E2FFEE')},
        'light':{'error':('#FCA5A5','#991B1B'),'info':('#93C5FD','#1E3A8A'),
                 'warning':('#FDE047','#78350F'),'success':('#86EFAC','#065F46')}
    }[mode]
    for status,(tint,ink) in pairs.items():
        if status!='success':
            colors[f'inputValidation.{status}Background']=tint
            colors[f'inputValidation.{status}Foreground']=ink
            skill={'error':'Error','info':'Info','warning':'Warning'}[status]
            colors[f'editor{skill}.background']=tint
            colors[f'editor{skill}.foreground']=p[status]
        lens='hint' if status=='success' else status
        # Keep whole-line overlays translucent so current line and selections remain visible.
        colors[f'errorLens.{lens}Background']=tint+'35'
        colors[f'errorLens.{lens}MessageBackground']=tint
        colors[f'errorLens.{lens}RangeBackground']=tint+'90'
        colors[f'errorLens.{lens}Foreground']=ink
        if mode=='light':
            colors[f'errorLens.{lens}BackgroundLight']=tint+'35'
            colors[f'errorLens.{lens}ForegroundLight']=ink
    colors['editorHint.foreground']=p['success']
    colors['debugConsole.errorForeground']=p['error']
    colors['debugConsole.infoForeground']=p['info']
    colors['debugConsole.warningForeground']=p['warning']
    # Typographic contrast is part of the theme, independent from its color hierarchy.
    # Avoid italicizing delimiters or regular string/number values.
    tokens.extend([
        {'name':'Italic structural syntax','scope':['keyword.control','keyword.other','storage.type',
            'storage.modifier','comment','comment.line','comment.block','comment.block.documentation',
            'entity.name.type','support.type','support.class','entity.name.function','variable.parameter',
            'meta.import keyword.control','meta.export keyword.control'],
         'settings':{'fontStyle':'italic'}},
        {'name':'Bold declaration and imported binding names','scope':[
            'entity.name.type.alias','entity.name.type.class','entity.name.type.interface','entity.name.type.enum',
            'meta.definition.variable variable.other.readwrite','meta.definition.variable variable.other.constant',
            'meta.definition.function entity.name.function','meta.definition.method entity.name.function',
            'meta.import variable.other.readwrite','meta.import variable.other.readwrite.alias'
        ],'settings':{'fontStyle':'bold italic'}},
        {'name':'Upright literal values and punctuation','scope':['string','constant.numeric','constant.language.boolean',
            'constant.language.null','punctuation','meta.brace','punctuation.definition.string',
            'meta.object-literal.key','support.type.property-name.json'],'settings':{'fontStyle':''}}
    ])
    for k,v in semantic.items():
        if not isinstance(v,dict): continue
        kind=k.split('.')[0]
        if kind in ('comment','keyword','type','class','interface','enum','struct','namespace','typeParameter','function','method','parameter'):
            v['italic']=True
        if '.declaration' in k and kind in ('type','class','interface','enum','struct','namespace','typeParameter','function','method','variable'):
            v['bold']=True
            v['italic']=True
        if kind in ('string','number','boolean','operator','property'):
            v['italic']=False
            v['bold']=False
    # Strong word/range highlights; ordinary entire-line diff tints remain restrained.
    colors['diffEditor.insertedTextBackground']=pairs['success'][0]+'A0'
    colors['diffEditor.removedTextBackground']=pairs['error'][0]+'A0'
    for status in ('error','warning'):
        tint,ink=pairs[status]
        colors[f'statusBarItem.{status}Background']=tint
        colors[f'statusBarItem.{status}Foreground']=ink
    colors['editorWarning.foreground']=p['warning']
    colors['editorInfo.foreground']=p['info']
    colors['editorHint.foreground']=p['success']
    # A restrained blue family only inside syntax. Use three related shades with distinct meanings.
    type_ink='#93A9C4' if mode=='dark' else '#426085'
    call_ink='#B5CDF0' if mode=='dark' else '#275C97'
    tag_ink='#91B4E0' if mode=='dark' else '#245A9D'
    tokens.extend([
        {'name':'Muted slate blue type references','scope':['entity.name.type','support.type','support.class','storage.type.primitive','support.type.primitive'],'settings':{'foreground':type_ink,'fontStyle':'italic'}},
        {'name':'Soft blue invoked functions and methods','scope':['meta.function-call entity.name.function','meta.function-call support.function','meta.function-call variable.other.property'],'settings':{'foreground':call_ink,'fontStyle':'italic'}},
        {'name':'Soft blue markup tag names','scope':['entity.name.tag','support.class.component'],'settings':{'foreground':tag_ink}},
        {'name':'Preserve bright type and function declaration ink','scope':['entity.name.type.alias','entity.name.type.class','entity.name.type.interface','entity.name.type.enum','entity.name.type.module','meta.definition.function entity.name.function','meta.definition.method entity.name.function'],'settings':{'foreground':declaration_ink,'fontStyle':'bold italic'}},
        {'name':'Preserve neutral key ink','scope':['support.type.property-name','support.type.property-name.json','meta.object-literal.key','meta.object-literal.key string'],'settings':{'foreground':key_ink,'fontStyle':''}}
    ])
    for kind in ('type','class','interface','enum','struct','typeParameter'):
        semantic[kind]={'foreground':type_ink,'italic':True}
    semantic['method']={'foreground':call_ink,'italic':True}
    semantic['function']={'foreground':call_ink,'italic':True}
    # Component/tag identities take a deeper denim blue; no extra teal or green syntax.
    component_ink='#7295C6' if mode=='dark' else '#1A3E72'
    tokens.append({'name':'Deep blue component names','scope':[
        'support.class.component','support.class.component.tsx','support.class.component.jsx',
        'entity.name.tag.tsx','entity.name.tag.jsx'
    ],'settings':{'foreground':component_ink}})
    # Violet is a quiet syntax accent, reserved for annotations and generic type parameters.
    violet_ink='#B3A0CD' if mode=='dark' else '#73538F'
    tokens.append({'name':'Muted violet annotations and type parameters','scope':[
        'meta.decorator entity.name.function','meta.decorator variable.other.readwrite',
        'meta.annotation entity.name.type','storage.type.annotation','entity.name.type.parameter',
        'entity.name.type.type-parameter','meta.type.parameters entity.name.type'
    ],'settings':{'foreground':violet_ink,'fontStyle':'italic'}})
    semantic['decorator']={'foreground':violet_ink,'italic':True}
    semantic['typeParameter']={'foreground':violet_ink,'italic':True}
    # A borderless workbench: retain focus rings, semantic diagnostics and active indicators.
    for k,v in list(colors.items()):
        if not any(t in k.lower() for t in ('border','separator','indentguidesstroke','outline')):
            continue
        if v[:7].upper() in ('#FFFFFF','#000000') and len(v)==9:
            colors[k]='#00000000'
    for k in ('checkbox.border','settings.checkboxBorder'):
        colors[k]='#00000000'
    # Resize grips and scrollbar thumbs should be invisible until interaction.
    colors['modernSash.gripForeground']='#00000000'
    colors['sash.hoverBorder']='#FFFFFF38' if mode=='dark' else '#00000038'
    colors['scrollbarSlider.background']='#00000000'
    colors['scrollbarSlider.hoverBackground']='#FFFFFF26' if mode=='dark' else '#00000026'
    colors['scrollbarSlider.activeBackground']='#FFFFFF40' if mode=='dark' else '#00000040'
    # Minimap viewport stays a translucent neutral overlay; never mask the code preview.
    colors['minimapSlider.background']='#FFFFFF08' if mode=='dark' else '#00000008'
    colors['minimapSlider.hoverBackground']='#FFFFFF14' if mode=='dark' else '#00000014'
    colors['minimapSlider.activeBackground']='#FFFFFF24' if mode=='dark' else '#00000024'
    # Barely visible neutral sidebar surface, without an enclosing border.
    sidebar_surface='#101010' if mode=='dark' else '#F7F7F7'
    for k in ('sideBar.background','sideBarSectionHeader.background','sideBarStickyScroll.background'):
        colors[k]=sidebar_surface
    # Inactive tabs blend into the surrounding inactive workbench surface.
    tab_surface=colors['sideBar.background']
    for k in ('editorGroupHeader.tabsBackground','editorGroupHeader.connectedTabsBackground',
              'tab.inactiveBackground','tab.unfocusedInactiveBackground','tab.unfocusedActiveBackground'):
        colors[k]=tab_surface
    colors['tab.activeBackground']=colors['editor.background']
    colors['tab.hoverBackground']='#141414' if mode=='dark' else '#FBFBFB'
    colors['tab.unfocusedHoverBackground']=colors['tab.hoverBackground']
    return {'$schema':'vscode://schemas/color-theme','name':'Less Noise '+mode.title(),'type':mode,'semanticHighlighting':True,'colors':dict(sorted(colors.items())),'tokenColors':tokens,'semanticTokenColors':semantic}
for mode,p in PALETTES.items():
    data=make(mode,p); out=ROOT/'themes'/('codethread-black.json' if mode=='dark' else 'less-noise-light.json')
    out.write_text(json.dumps(data,indent=2)+'\n')
    print(mode,len(data['colors']),len(data['tokenColors']))
