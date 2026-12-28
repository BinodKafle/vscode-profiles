# VS Code Profiles

Importable profiles for Visual Studio Code. A profile bundles settings, keyboard shortcuts and a list of
extensions. Importing one adds it next to your current setup; your Default profile is not changed.

<!-- profiles:start -->
| Name | Description | Tested on | Author | Details | Download |
| --- | --- | --- | --- | --- | --- |
| PyCharm Islands | Looks and behaves much like PyCharm 2026.3 with the Islands Dark theme. | macOS | [BinodKafle](https://github.com/BinodKafle) | [README](src/pycharm-islands-dark/README.md) | [Raw file](https://raw.githubusercontent.com/BinodKafle/vscode-profiles/main/profiles/pycharm-islands-dark.code-profile) |
<!-- profiles:end -->

**Contents:** [Install](#install) · [Remove](#remove) · [Safety](#is-it-safe-to-import) ·
[Repository layout](#repository-layout) · [Development](#development) · [Contributing](#contributing) ·
[License](#license)

"Tested on" lists the systems the author has tried the profile on. Each profile's README says what it needs, such
as fonts, and what it changes. Read it before importing.

## Install

1. Download the profile. Open it in the [`profiles/`](profiles) folder on GitHub and use the **Download raw file**
   button, or save the "Raw file" link from the table above.
2. In VS Code open the Command Palette (`Shift+Cmd+P` on macOS, `Ctrl+Shift+P` elsewhere) and run
   **Profiles: Import Profile…**
3. Choose **Select File…** and pick the downloaded file.
4. VS Code shows what the profile contains. Click **Create**. It installs the extensions listed in the profile.
5. In the list on the left, click the **check mark** on the profile's row to use it in the current window.
6. Tick **Use this profile as the default for new windows** if you want it everywhere.

Each VS Code window keeps its own profile. If a window still looks the way it did before, it is on another
profile: click the gear icon at the bottom left, open **Profile** (or **Profiles**) and pick it.

The import dialog also has a field for a URL. You can try pasting a "Raw file" link there; if your VS Code version
does not accept it, download the file instead.

## Remove

Switch the window back to **Default** from the gear icon at the bottom left, under **Profile**. To delete a
profile, open **Profiles** in the same menu, then use the **…** menu on its row. Your Default profile is never
changed by importing one.

## Is it safe to import?

A profile can install extensions, change settings and add keyboard shortcuts, and some profiles also carry
tasks that run commands. Read a profile before importing it, from this repository or anywhere else. A
`.code-profile` file is JSON, and VS Code shows its contents before you click **Create**. The readable version of
each profile here is in its folder under [`src/`](src).

Automatic checks reject profiles with tasks, settings known to choose which program runs, and keybindings known to
run tasks or send text to a terminal. A maintainer also imports each contributed profile before merging it. Neither
step reviews the code of the extensions a profile installs, and neither can promise that a profile is harmless.

[SECURITY.md](SECURITY.md) lists what the checks cover, what they do not, and how to report a problem.

## Repository layout

```text
src/<profile-id>/
  README.md             what the profile is and what it changes
  profile.json          name, description, author, tested systems and layout state
  settings.jsonc        settings and colors, with comments
  keybindings.jsonc     extra keybindings (optional)
  extensions.json       extensions the profile installs
docs/<profile-id>/
  preview.png           screenshot
profiles/
  <profile-id>.code-profile   the file people import; generated, do not edit by hand
scripts/                build, check and unpack profiles
```

The files under `src/` are the source of truth. The files under `profiles/` are generated from them and are
committed so that they can be downloaded directly. The table at the top of this page is generated too.

## Development

The scripts need Python 3 and nothing else.

| Command | What it does |
| --- | --- |
| `python3 scripts/build.py [<profile-id>]` | Builds every profile, or one, and updates the table above |
| `python3 scripts/validate.py [<profile-id>...]` | Checks profiles for mistakes and unsafe content |
| `python3 scripts/new_profile.py <file> --id <profile-id>` | Starts a new profile from a VS Code export |
| `python3 scripts/unpack.py <file> <profile-id>` | Updates an existing profile from a VS Code export |

The build stops with an error if the settings or keybindings are not valid JSON once comment lines are
removed. Keep each `//` comment on a line of its own and do not use trailing commas.

To try a change, rebuild, import the built file into VS Code under a different profile name, and switch a
window to it.

## Contributing

New profiles and improvements to existing ones are both welcome, through pull requests.
[CONTRIBUTING.md](CONTRIBUTING.md) explains how to prepare one and what is not accepted.

## License

This repository is available under the [MIT License](LICENSE), except for the work listed under Credits in each
profile's README.
