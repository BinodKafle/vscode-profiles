# PyCharm Islands Dark

An unofficial VS Code profile that reproduces the look and everyday behavior of PyCharm 2026.3 with its
default Islands Dark theme. It is not affiliated with or endorsed by JetBrains, and it is a close match rather
than a copy: see [Differences that remain](#differences-that-remain).

<!--
Screenshot: add a real screenshot at docs/pycharm-islands-dark/preview.png, then move the next line out of this comment.
![PyCharm Islands Dark in VS Code](../../docs/pycharm-islands-dark/preview.png)
-->

**Contents:** [What you get](#what-you-get) · [Requirements](#requirements) · [Install](#install) ·
[What changes first](#what-changes-first) · [Keyboard shortcuts](#keyboard-shortcuts) · [Extensions](#extensions) ·
[Settings reference](#settings-reference) · [Colors](#colors) · [Customize](#customize) ·
[Troubleshooting](#troubleshooting) · [Differences that remain](#differences-that-remain) · [Remove](#remove) ·
[How it was built](#how-it-was-built) · [What the file contains](#what-the-file-contains) · [Credits](#credits)

## What you get

- **Look.** The Islands Dark interface and editor colors, taken from PyCharm's own theme files: floating
  rounded panels on a lighter window frame, pill-shaped editor tabs, PyCharm's Python coloring, its terminal
  palette and its Git status colors for file names.
- **Font.** JetBrains Mono 15 with 26 px rows in the editor and 21 px rows in the terminal, without ligatures.
- **Keys.** PyCharm's keyboard shortcuts, including double Shift.
- **Behavior.** Autosave, double-click to open files, no preview tabs, a 10-tab limit, sticky lines, a guide
  at column 120, folded imports, no minimap, no breadcrumb row.
- **Python.** Pylance with type problems shown as warnings, Reformat Code and Optimize Imports at 120 columns,
  run and debug shortcuts for the current file.

## Requirements

- **A recent VS Code with the Modern UI.** The floating panels and pill tabs depend on it. On older versions
  the colors, font, keys and behavior still apply, but the panels are flat.
- **The JetBrains Mono font.** The profile does not include it. Get it from
  <https://www.jetbrains.com/lp/mono/>, or on macOS with Homebrew:

  ```sh
  brew install --cask font-jetbrains-mono
  ```

  Restart VS Code after installing a font. Without it the editor falls back to Menlo, Monaco or Courier New.
- **macOS for the full set of shortcuts.** The profile was built and tested on macOS. The colors, font and
  behavior do not depend on the operating system. On Windows and Linux the keymap extension brings its own
  PyCharm shortcuts, but VS Code may skip the [four extra bindings](#keyboard-shortcuts) because they were
  saved for macOS.

## Install

1. Download the profile. Open [`profiles/pycharm-islands-dark.code-profile`](https://github.com/BinodKafle/vscode-profiles/blob/main/profiles/pycharm-islands-dark.code-profile) on GitHub and use the **Download raw file** button,
   or run this in a terminal:

   ```sh
   curl -LO https://raw.githubusercontent.com/BinodKafle/vscode-profiles/main/profiles/pycharm-islands-dark.code-profile
   ```

2. In VS Code open the Command Palette (`Shift+Cmd+P` on macOS, `Ctrl+Shift+P` elsewhere) and run
   **Profiles: Import Profile…**
3. Choose **Select File…** and pick the downloaded file.
4. VS Code shows what the profile contains. Click **Create**. It installs the [extensions](#extensions) listed
   in the profile.
5. In the list on the left, click the **check mark** on the **PyCharm Islands** row to use it in the current
   window. That is the name the profile has inside VS Code.
6. Tick **Use this profile as the default for new windows** if you want it everywhere.

Each VS Code window keeps its own profile. If a window still looks the way it did before, it is on another
profile: click the gear icon at the bottom left, open **Profile** (or **Profiles**) and pick it.

The import dialog also has a field for a URL. You can try pasting the raw link from the `curl` command there;
if your VS Code version does not accept it, download the file instead.

## What changes first

Three behaviors differ from stock VS Code and are the ones people notice straight away. Each can be turned
off in Settings.

| You will notice | Why | Setting to change it |
|---|---|---|
| Files save themselves when you click elsewhere | PyCharm saves without being asked | `files.autoSave` |
| A single click selects a file; a double click opens it | Same as PyCharm's Project view | `workbench.list.openMode` |
| A tab you have not used for a while closes when you open an eleventh | PyCharm's tab limit is 10 | `workbench.editor.limit.enabled` |

## Keyboard shortcuts

Shortcuts come from the **IntelliJ IDEA Keybindings** extension, which maps PyCharm's keymap onto VS Code
commands. Its Marketplace page lists everything it covers. For example, on macOS the tool-window shortcuts
map like this:

| Shortcut | PyCharm action | In VS Code |
|---|---|---|
| `Cmd+1` | Project tool window | Explorer |
| `Cmd+3` | Find tool window | Search |
| `Cmd+5` | Debug tool window | Run and Debug |
| `Cmd+9` | Git tool window | Source Control |

The profile adds four bindings of its own:

| Shortcut | PyCharm action | In VS Code |
|---|---|---|
| `Shift` `Shift` | Search Everywhere | Quick Open |
| `Ctrl+Shift+R` | Run the current file | Run Python File in Terminal (Python files only) |
| `Ctrl+Shift+D` | Debug the current file | Debug Python File (Python files only) |
| `Alt+Shift+E` | Execute Selection in Python Console | Run Selection in Terminal (Python files only) |

Do not combine this profile with another keymap extension (Vim, Sublime, a second JetBrains keymap); they
compete for the same keys.

## Extensions

Importing the profile installs these 7 extensions from the Marketplace, in this profile only:

| Extension | Id | Used for |
|---|---|---|
| IntelliJ IDEA Keybindings | `k--kato.intellij-idea-keybindings` | PyCharm / IntelliJ keyboard shortcuts |
| Atom Material Icons | `AtomMaterial.a-file-icon-vscode` | File, folder and interface icons |
| Python | `ms-python.python` | Python language support, environments, testing |
| Pylance | `ms-python.vscode-pylance` | Code analysis, completion and semantic coloring for Python |
| Python Debugger | `ms-python.debugpy` | Python debugger |
| autopep8 | `ms-python.autopep8` | Formatter behind Reformat Code |
| isort | `ms-python.isort` | Import sorting behind Optimize Imports |

## Settings reference

The profile sets 133 settings, plus the color tables below. Open a group to see every setting, its
value and what it does. The source is [`settings.jsonc`](settings.jsonc).

<details>
<summary>Appearance</summary>

| Setting | Value | Effect |
|---|---|---|
| `workbench.colorTheme` | `"Visual Studio Dark"` | Built-in base theme the Islands Dark colors sit on. Keep it selected. |
| `workbench.preferredDarkColorTheme` | `"Visual Studio Dark"` | Same base theme if VS Code ever follows the OS appearance. |
| `window.autoDetectColorScheme` | `false` | Does not switch theme with the OS light/dark setting. |
| `workbench.iconTheme` | `"a-file-icon-vscode"` | Atom Material file and folder icons. |
| `workbench.productIconTheme` | `"a-file-icon-vscode-product-icon-theme"` | Atom Material interface icons. |
| `workbench.experimental.modernUI` | `true` | Floating, rounded panels (PyCharm's "islands"). |
| `workbench.experimental.modernUIEditorTabStyle` | `"pill"` | Rounded pill tabs instead of connected tabs. |
| `window.density.layout` | `"default"` | Keeps the gaps between panels. |
| `workbench.modernUIFrostedGlass` | `false` | Opaque popups, as in PyCharm. |
| `window.commandCenter` | `true` | Search box in the title bar. |
| `workbench.activityBar.location` | `"default"` | Tool buttons in a strip on the left edge. |
| `workbench.activityBar.compact` | `true` | Narrow strip, close to PyCharm's width. |
| `workbench.sideBar.location` | `"left"` | Project tree on the left. |
| `workbench.panel.defaultLocation` | `"bottom"` | Terminal and other tool windows at the bottom. |
| `workbench.tree.indent` | `18` | Wider indent per level in trees, as in the Project view. |
| `breadcrumbs.enabled` | `false` | No breadcrumb row above the code. |
| `workbench.navigationControl.enabled` | `false` | No back/forward arrows in the title bar. |
| `workbench.tree.renderIndentGuides` | `"none"` | No indent guide lines in trees. |
| `workbench.editor.decorations.colors` | `true` | Tab titles colored by Git status. |
| `workbench.editor.decorations.badges` | `false` | No status letters on tabs. |
| `explorer.decorations.colors` | `true` | File names colored by Git status. |
| `explorer.decorations.badges` | `false` | No status letters in the file tree. |
| `problems.decorations.enabled` | `false` | File names are not recolored for warnings and errors. |
| `scm.diffDecorationsGutterWidth` | `3` | Thin change markers in the gutter. |

</details>

<details>
<summary>Fonts</summary>

| Setting | Value | Effect |
|---|---|---|
| `editor.fontFamily` | `"'JetBrains Mono', Menlo, Monaco, 'Courier New', monospace"` | JetBrains Mono, with system fallbacks. |
| `editor.fontSize` | `15` | PyCharm's own default is 13. See [Customize](#customize). |
| `editor.lineHeight` | `26` | Row height in pixels: what PyCharm's 1.2 line spacing gives at size 15. |
| `editor.fontLigatures` | `false` | Off, as in PyCharm by default. |
| `editor.fontWeight` | `"normal"` | Regular weight. |
| `editor.letterSpacing` | `0` | No extra letter spacing. |
| `editor.codeLensFontFamily` | `"'JetBrains Mono'"` | Code lens text in the editor font. |
| `editor.inlayHints.fontFamily` | `"'JetBrains Mono'"` | Inlay hints in the editor font. |
| `terminal.integrated.fontFamily` | `"'JetBrains Mono'"` | Terminal font. |
| `terminal.integrated.fontSize` | `15` | Terminal font size. |
| `terminal.integrated.lineHeight` | `1.05` | Gives 21 px terminal rows at size 15. |
| `debug.console.fontFamily` | `"'JetBrains Mono'"` | Debug console matches the editor. |
| `debug.console.fontSize` | `15` | Debug console matches the editor. |
| `debug.console.lineHeight` | `26` | Debug console matches the editor. |
| `scm.inputFontFamily` | `"editor"` | Commit message box uses the editor font. |
| `notebook.output.fontFamily` | `"'JetBrains Mono'"` | Notebook output in the editor font. |
| `chat.editor.fontFamily` | `"'JetBrains Mono'"` | Code in chat in the editor font. |

</details>

<details>
<summary>Editor look</summary>

| Setting | Value | Effect |
|---|---|---|
| `editor.minimap.enabled` | `false` | No minimap. |
| `editor.stickyScroll.enabled` | `true` | Sticky lines: the enclosing class or function stays pinned at the top. |
| `editor.stickyScroll.maxLineCount` | `5` | Up to 5 sticky lines, PyCharm's default. |
| `editor.rulers` | `[120]` | Guide at column 120, PyCharm's right margin. |
| `editor.bracketPairColorization.enabled` | `false` | Brackets are not rainbow-colored. |
| `editor.guides.bracketPairs` | `false` | No bracket-pair guide lines. |
| `editor.guides.indentation` | `true` | Indent guides. |
| `editor.guides.highlightActiveIndentation` | `true` | The current indent guide is highlighted. |
| `editor.matchBrackets` | `"always"` | The matching bracket is highlighted. |
| `editor.renderLineHighlight` | `"all"` | Current line highlighted in the editor and the gutter. |
| `editor.renderWhitespace` | `"none"` | Whitespace characters are hidden. |
| `editor.cursorStyle` | `"line"` | Thin line caret. |
| `editor.cursorWidth` | `2` | Caret width in pixels. |
| `editor.cursorBlinking` | `"blink"` | Plain blinking caret. |
| `editor.cursorSmoothCaretAnimation` | `"off"` | The caret jumps rather than glides. |
| `editor.showFoldingControls` | `"mouseover"` | Fold arrows appear on hover. |
| `editor.foldingImportsByDefault` | `true` | Import blocks start folded. |
| `editor.smoothScrolling` | `true` | Smooth scrolling. |
| `editor.scrollBeyondLastLine` | `true` | Blank space below the last line. |
| `editor.overviewRulerBorder` | `false` | No border beside the scrollbar. |
| `editor.hideCursorInOverviewRuler` | `true` | No caret mark in the scrollbar. |
| `editor.semanticHighlighting.enabled` | `true` | Needed for the Python colors (definitions, built-ins, `self`). |
| `editor.lightbulb.enabled` | `"onCode"` | Quick-fix bulb on lines with code. |

</details>

<details>
<summary>Editor behavior</summary>

| Setting | Value | Effect |
|---|---|---|
| `editor.acceptSuggestionOnCommitCharacter` | `false` | Typing `.` or `(` does not accept a suggestion. |
| `editor.acceptSuggestionOnEnter` | `"on"` | Enter accepts the suggestion. |
| `editor.tabCompletion` | `"on"` | Tab accepts the suggestion. |
| `editor.suggestSelection` | `"first"` | The first suggestion is preselected. |
| `editor.wordBasedSuggestions` | `"off"` | No plain word matches in completion. |
| `editor.suggest.showStatusBar` | `false` | No footer in the completion popup. |
| `editor.parameterHints.enabled` | `true` | Parameter info popup. |
| `editor.hover.delay` | `500` | Documentation popup after 500 ms. |
| `editor.autoSurround` | `"never"` | Typing a quote or bracket over a selection replaces it. |
| `editor.linkedEditing` | `true` | Renaming an HTML tag renames its pair. |
| `editor.multiCursorModifier` | `"alt"` | Alt/Option-click adds a caret; Cmd/Ctrl-click goes to the declaration. |
| `editor.emptySelectionClipboard` | `true` | Copy with nothing selected copies the line. |
| `editor.copyWithSyntaxHighlighting` | `true` | Copies as rich text. |
| `editor.detectIndentation` | `true` | Uses the indentation a file already has. |
| `editor.insertSpaces` | `true` | Spaces, not tabs. |
| `editor.tabSize` | `4` | 4 spaces. |
| `editor.formatOnSave` | `false` | No automatic reformatting on save. |
| `editor.formatOnPaste` | `false` | No automatic reformatting on paste. |
| `editor.mouseWheelZoom` | `false` | Cmd/Ctrl + wheel does not change the font size. |
| `editor.inlineSuggest.enabled` | `true` | Inline suggestions stay available. |

</details>

<details>
<summary>Tabs, file tree and files</summary>

| Setting | Value | Effect |
|---|---|---|
| `workbench.editor.enablePreview` | `false` | Every file opens in its own tab (no preview tab). |
| `workbench.editor.enablePreviewFromQuickOpen` | `false` | Files opened from Quick Open get their own tab too. |
| `workbench.editor.limit.enabled` | `true` | Tab limit on. |
| `workbench.editor.limit.value` | `10` | At most 10 tabs; the least recently used one closes. |
| `workbench.editor.limit.perEditorGroup` | `true` | The limit applies to each editor group separately. |
| `workbench.editor.highlightModifiedTabs` | `false` | No modified marker on tabs. |
| `workbench.editor.tabSizing` | `"fit"` | Tabs keep their full titles. |
| `workbench.editor.wrapTabs` | `false` | Tabs stay on one row. |
| `workbench.editor.showIcons` | `true` | File icons on tabs. |
| `workbench.editor.openPositioning` | `"right"` | New tabs open to the right of the current one. |
| `workbench.list.openMode` | `"doubleClick"` | Double-click opens a file; a single click selects it. |
| `workbench.tree.expandMode` | `"doubleClick"` | Double-click expands a folder. |
| `explorer.autoReveal` | `false` | The tree does not jump to the file you open. |
| `explorer.compactFolders` | `true` | Single-child folders share one row. |
| `explorer.confirmDelete` | `true` | Asks before deleting. |
| `explorer.confirmDragAndDrop` | `true` | Asks before moving by drag and drop. |
| `files.autoSave` | `"onFocusChange"` | Saves when the editor loses focus. |
| `files.exclude` | `__pycache__`, `*.pyc`, `*.pyo`, `.DS_Store` | Hidden from the file tree. |
| `window.restoreWindows` | `"all"` | Reopens the last windows on start. |
| `scm.defaultViewMode` | `"tree"` | Changes are shown as a folder tree. |
| `diffEditor.renderSideBySide` | `true` | Side-by-side diff. |
| `diffEditor.ignoreTrimWhitespace` | `false` | Whitespace changes are shown in diffs. |
| `git.autofetch` | `false` | No background fetch. |

</details>

<details>
<summary>Terminal, Run and Debug</summary>

| Setting | Value | Effect |
|---|---|---|
| `terminal.integrated.cursorBlinking` | `true` | Blinking terminal cursor. |
| `terminal.integrated.cursorStyle` | `"block"` | Block terminal cursor. |
| `terminal.integrated.minimumContrastRatio` | `1` | Terminal colors are shown exactly, without contrast adjustment. |
| `terminal.integrated.defaultLocation` | `"view"` | Terminals open in the bottom panel. |
| `debug.inlineValues` | `"on"` | Variable values shown inline while debugging. |
| `debug.toolBarLocation` | `"commandCenter"` | Debug controls in the title bar. |
| `debug.openDebug` | `"openOnDebugBreak"` | The debug view opens when a breakpoint is hit. |
| `debug.internalConsoleOptions` | `"openOnSessionStart"` | The debug console opens when a session starts. |
| `debug.showInStatusBar` | `"never"` | No debug launcher in the status bar. |

</details>

<details>
<summary>Python</summary>

| Setting | Value | Effect |
|---|---|---|
| `python.languageServer` | `"Pylance"` | Pylance. |
| `python.analysis.typeCheckingMode` | `"basic"` | Type checking on. |
| `python.analysis.autoImportCompletions` | `true` | Completion offers names that need an import and adds it. |
| `python.analysis.completeFunctionParens` | `true` | Completing a function adds the parentheses. |
| `python.analysis.autoFormatStrings` | `true` | Typing `{` inside a string turns it into an f-string. |
| `python.analysis.indexing` | `true` | Indexes the project for completion and auto-import. |
| `python.analysis.autoSearchPaths` | `true` | Finds common source folders such as `src` automatically. |
| `python.analysis.diagnosticMode` | `"openFilesOnly"` | Analyzes open files only. |
| `python.analysis.inlayHints.functionReturnTypes` | `false` | No inlay type hints. |
| `python.analysis.inlayHints.variableTypes` | `false` | No inlay type hints. |
| `python.analysis.inlayHints.callArgumentNames` | `"off"` | No inlay argument names. |
| `python.analysis.diagnosticSeverityOverrides` | 16 rules set to `"warning"` | Type problems are warnings rather than errors. |
| `python.terminal.activateEnvironment` | `true` | Terminals start inside the project's virtual environment. |
| `python.terminal.executeInFileDir` | `false` | Runs files from the project root. |
| `autopep8.args` | `["--max-line-length=120"]` | Reformat Code wraps at 120 columns. |
| `isort.args` | `["--line-length", "120"]` | Optimize Imports wraps at 120 columns. |
| `[python]` | see the profile | autopep8 as the formatter, 4 spaces, guide at 120. |

</details>

## Colors

The interface colors are applied as `workbench.colorCustomizations` (628 color ids), syntax colors as
`editor.tokenColorCustomizations` (53 rules) and `editor.semanticTokenColorCustomizations`
(36 rules), all on top of the built-in **Dark (Visual Studio)** theme. That base theme has to
stay selected: choosing another color theme leaves the customizations in place and mixes the two.

<details>
<summary>Interface</summary>

| Where | Color |
|---|---|
| Window frame, title bar, status bar | `#26282C` |
| Editor, side bar and panel | `#191A1C` |
| Popups and menus | `#26282C` |
| Interface text | `#D1D3D9` |
| Secondary text | `#9FA2A8` |
| Accent (buttons, focus ring) | `#3871E1` |
| Selected row in lists and trees | `#2A4371` |
| Active editor tab | `#233558` |
| Current line | `#1F2024` |
| Text selection in the editor | `#214283` |
| Line numbers | `#4B5059` |
| Error / warning underline | `#FA6675` / `#F2C55C` |

</details>

<details>
<summary>Syntax</summary>

| Token | Color | Style |
|---|---|---|
| Plain text, identifiers, calls | `#BCBEC4` |  |
| Keywords, `True` / `False` / `None` | `#CF8E6D` |  |
| Strings | `#6AAB73` |  |
| Numbers | `#2AACB8` |  |
| Comments | `#7A7E85` |  |
| Docstrings and doc comments | `#5F826B` | italic |
| Function and method definitions | `#56A8F5` |  |
| Decorators and annotations | `#B3AE60` |  |
| Python built-ins (`print`, `int`, `ValueError`) | `#8888C6` |  |
| Python `self` and `cls` | `#94558D` |  |
| Python keyword arguments in calls | `#AA4926` |  |
| Python dunder names (`__init__`) | `#B200B2` |  |
| String escapes and f-string braces | `#CF8E6D` |  |
| Fields, properties, JSON keys | `#C77DBB` |  |
| Type parameters | `#16BAAC` |  |
| HTML / XML tags | `#D5B778` |  |
| TODO in comments | `#8BB33D` | italic |

</details>

<details>
<summary>Git status of files</summary>

| File status | Color |
|---|---|
| Added | `#73BD79` |
| Modified | `#70AEFF` |
| Untracked | `#E88F89` |
| Ignored | `#D69A6B` |
| Deleted | `#6F737A` |
| Conflict | `#DE6A66` |

</details>

## Customize

With the profile active, **Preferences: Open User Settings (JSON)** from the Command Palette opens the settings
of this profile only.

**Font size.** The row height is fixed in pixels, so change both values together. These pairs keep PyCharm's
1.2 line spacing:

| `editor.fontSize` | `editor.lineHeight` |
|---|---|
| 13 (PyCharm's default) | 22 |
| 14 | 24 |
| 15 (this profile) | 26 |
| 16 | 27 |

The terminal has its own `terminal.integrated.fontSize`. To scale everything at once, including the file tree,
use **View → Appearance → Zoom In**.

**Other common changes**

| To get | Change |
|---|---|
| The breadcrumb row back | `"breadcrumbs.enabled": true` |
| Ligatures | `"editor.fontLigatures": true` |
| A different guide column | `"editor.rulers": [100]` |
| No autosave | `"files.autoSave": "off"` |
| Single-click to open | `"workbench.list.openMode": "singleClick"` |
| No tab limit | `"workbench.editor.limit.enabled": false` |
| VS Code's own interface icons | **Preferences: Product Icon Theme** → Default |
| Different file icons | **Preferences: File Icon Theme** |
| Format on save | `"editor.formatOnSave": true` |

A light variant is not included.

## Troubleshooting

| Problem | Fix |
|---|---|
| Nothing changed after importing | The window is on another profile. Click the gear icon at the bottom left, open **Profile** and pick **PyCharm Islands**. Every window has its own profile. |
| The code font did not change | JetBrains Mono is not installed, or VS Code was not restarted after installing it. |
| Panels are flat, with no gaps | The Modern UI is off or the VS Code version is too old. Search Settings for `modernUI` and turn it on. |
| Editor tabs are not rounded pills | Search Settings for `tab style` and choose **pill**. Some window-level settings are not stored per profile. |
| File icons are missing | The icon extension did not install. Install **Atom Material Icons** from the Extensions view, then run **Preferences: File Icon Theme** and pick it. |
| Colors look mixed or wrong | Another color theme is selected. Run **Preferences: Color Theme** and pick **Dark (Visual Studio)**. |
| Shortcuts do unexpected things | A second keymap extension is enabled in this profile. Disable it. |
| Tabs close by themselves | That is the 10-tab limit. See [Customize](#customize). |
| A click on a file does not open it | Double-click, or see [Customize](#customize). |

## Differences that remain

VS Code cannot reproduce these parts of PyCharm:

- The main toolbar with the project, branch and run widgets, and the colored project glow behind it.
- The strip of tool buttons on the right edge of the window.
- The Inter interface font and the slightly taller rows in the project tree.
- Inline "usages" hints next to definitions and the problem counter in the editor's top right corner.
- PyCharm's own inspections, refactorings and debugger. Code analysis here is Pylance's.

Also by design: the selected tool button is a gray chip (PyCharm shows it in blue while that tool window has
focus), and the profile carries PyCharm's dark theme only.

## Remove

Switch the window back to **Default** from the gear icon at the bottom left, under **Profile**. To delete the
profile, open **Profiles** in the same menu, then use the **…** menu on the **PyCharm Islands** row. The
extensions it installed are not enabled in your other profiles, and your Default profile was never changed.

## How it was built

- Colors were read from the Islands Dark interface theme and editor color scheme that ship inside
  PyCharm 2026.3.1, including its Python color settings, and mapped onto VS Code's color ids and syntax
  scopes. Nothing was picked by eye.
- The syntax rules were checked by tokenizing sample Python, TypeScript, JSON, YAML, Markdown, HTML and Dart
  with the same TextMate grammars VS Code uses.
- The interface was compared with a running PyCharm window: the editor background, current-line highlight and
  window frame come out as the same colors in both.
- Row heights follow PyCharm's own calculation for JetBrains Mono at 1.2 line spacing, which gives 26 px at
  size 15.

## What the file contains


- settings (listed [above](#settings-reference)) and colors
- four keyboard shortcuts (listed [above](#keyboard-shortcuts))
- 7 extensions (listed [above](#extensions))
- one layout value, so the bottom panel spans the full window width

It contains no tasks and no snippets, and no setting that points at a program, sets environment variables,
changes terminal profiles, or touches proxy, update, telemetry or security settings.

## Credits

- Colors are derived from the Islands Dark theme and color scheme of the IntelliJ Platform, which JetBrains
  publishes as open source under the Apache License 2.0.
- [JetBrains Mono](https://www.jetbrains.com/lp/mono/) is licensed under the SIL Open Font License 1.1. It is
  not bundled here.
- The extensions listed above belong to their authors and are installed from the Visual Studio Marketplace.
- PyCharm, IntelliJ IDEA and JetBrains are trademarks of JetBrains s.r.o. Visual Studio Code is a trademark of
  Microsoft Corporation. This project is not affiliated with either company.
