# PyCharm Islands Dark for VS Code

A VS Code profile that makes the editor look and behave much like PyCharm 2026.3 with the Islands Dark theme. It bundles colors, font settings, a PyCharm-style keymap, editor behavior and Python tooling into one file you can import.

This is an unofficial project and is not affiliated with JetBrains. PyCharm and JetBrains are trademarks of JetBrains s.r.o.

## Preview

![VS Code with the PyCharm Islands Dark profile](docs/preview.png)

*The screenshot is still to be added, so the image above does not load yet.*

## Requirements

- **A recent VS Code with the Modern UI.** On older versions the colors still apply, but the floating panels and pill-shaped tabs do not.
- **The JetBrains Mono font, installed on your system.** Download it from <https://www.jetbrains.com/lp/mono/>, or on macOS run `brew install --cask font-jetbrains-mono`. Restart VS Code after installing it.
- **macOS for the four extra keybindings.** They were written for macOS. On Windows and Linux the keymap extension still works, but VS Code may skip the four extra bindings.

## Install

**From a file**

1. Open [`profiles/pycharm-islands-dark.code-profile`](https://github.com/BinodKafle/vscode-profiles/blob/main/profiles/pycharm-islands-dark.code-profile) on GitHub and download it with the "Download raw file" button.
2. In VS Code, open the Command Palette and run **Profiles: Import Profile...**
3. Choose **Select File...** and pick the downloaded file.
4. Review what will be imported, then create the profile.

**From the URL**

1. Open the Command Palette and run **Profiles: Import Profile...**
2. Paste this URL and press Enter:

   ```text
   https://raw.githubusercontent.com/BinodKafle/vscode-profiles/main/profiles/pycharm-islands-dark.code-profile
   ```

3. Review what will be imported, then create the profile.

The profile is named **PyCharm Islands** in VS Code.

## After importing

- In the Profiles editor, click the check mark on the profile's row to use it in the current window.
- To use it everywhere from now on, tick **Use this profile as the default for new windows**.
- Each open window keeps its own profile, so windows that are already open do not switch by themselves.

## What it changes

Three behavior changes are the ones people notice first:

- **Files save themselves** when the editor loses focus.
- **Files open on double-click**, not single-click. This applies to other lists and trees too.
- **At most 10 tabs stay open** in each editor group. Opening another closes an older one.

### Look

- Colors from PyCharm's Islands Dark interface theme and editor color scheme, applied on top of the built-in "Dark (Visual Studio)" theme.
- VS Code's Modern UI, with floating rounded panels and pill-shaped editor tabs.
- File and interface icons from the Atom Material Icons extension.
- A guide at column 120, sticky lines at the top of the editor, and a highlighted caret row.
- No minimap, breadcrumbs or rainbow brackets.

### Font

- JetBrains Mono 15 with a 26 px line height in the editor, without ligatures.
- JetBrains Mono 15 in the terminal and debug console.

### Keys

The IntelliJ IDEA Keybindings extension provides the keymap. The profile adds four bindings:

| Keys (macOS) | Action |
| --- | --- |
| Shift, Shift | Open Quick Open, in place of Search Everywhere |
| Control+Shift+R | Run the current Python file in the terminal |
| Control+Shift+D | Debug the current Python file in the terminal |
| Option+Shift+E | Run the selected Python code in the terminal |

### Behavior

- Autosave on focus change, double-click to open files, and the 10-tab limit, as described above.
- No preview tabs: every file you open gets its own tab.
- Import blocks are folded when a file opens.
- Selecting text and typing a quote or bracket replaces the selection instead of surrounding it.
- `__pycache__`, `.pyc`, `.pyo` and `.DS_Store` files are hidden in the Explorer.
- Format on save is off.

### Python

- Pylance with basic type checking. Many type problems are shown as warnings instead of errors.
- autopep8 as the formatter and isort for imports, both set to 120 columns.
- Python Debugger for running and debugging.

## Extensions it installs

| Name | ID |
| --- | --- |
| IntelliJ IDEA Keybindings | `k--kato.intellij-idea-keybindings` |
| Atom Material Icons | `AtomMaterial.a-file-icon-vscode` |
| Python | `ms-python.python` |
| Pylance | `ms-python.vscode-pylance` |
| Python Debugger | `ms-python.debugpy` |
| autopep8 | `ms-python.autopep8` |
| isort | `ms-python.isort` |

## Customizing

With the profile active, run **Preferences: Open User Settings (JSON)** from the Command Palette and edit the values there.

To change the editor font size, change `editor.fontSize` and `editor.lineHeight` together, because the line height is fixed in pixels:

| `editor.fontSize` | `editor.lineHeight` |
| --- | --- |
| 13 | 22 |
| 14 | 24 |
| 15 (default) | 26 |
| 16 | 27 |

The terminal has its own setting, `terminal.integrated.fontSize`.

A light variant is not included.

## Known differences from PyCharm

VS Code cannot reproduce these parts of PyCharm:

- The project, branch and run widgets in the top toolbar.
- The strip of tool buttons on the right edge.
- The Inter font in the interface.
- The taller rows in the project tree.
- The inline "usages" hints.

If the editor tabs are not pill-shaped after importing, search Settings for "tab style" and choose **pill**. Some window-level settings are not stored per profile.

## Reverting

Switch back to the **Default** profile, or delete this profile in the Profiles editor. Importing never changes the Default profile.

## Development

The files under `src/` are the source of truth, and the file under `profiles/` is generated from them.

```text
src/pycharm-islands-dark/
  settings.jsonc      settings, with comments
  keybindings.jsonc   the four extra keybindings
  extensions.json     extensions to install
  profile.json        name, icon, keybindings platform and UI state
```

After editing a file under `src/`, rebuild with Python 3. There is nothing to install.

```sh
python3 scripts/build.py
```

The build stops with an error if the settings or keybindings are not valid JSON once comment lines are removed. Keep each `//` comment on a line of its own, and do not use trailing commas.

To go the other way and unpack an exported profile into `src/`, overwriting the files there:

```sh
python3 scripts/unpack.py path/to/exported.code-profile pycharm-islands-dark
```

## Credits

- The colors are derived from the Islands Dark theme of the IntelliJ Platform, which is licensed under the Apache License 2.0.
- JetBrains Mono is licensed under the SIL Open Font License. It is not bundled here.

The rest of this repository is available under the [MIT License](LICENSE).
