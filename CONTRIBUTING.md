# Contributing

New profiles and improvements to existing ones are both welcome. All changes go through pull requests, the maintainers' included. Keep each pull request to one profile. The scripts need Python 3 and nothing else.

Contributions are licensed under this repository's [MIT License](LICENSE). Only submit work you have the right to share, and credit any theme or project it is based on in the profile's README.

## Add a profile

1. Fork this repository, clone your fork and create a branch.
2. In VS Code, run **Preferences: Open Profiles (UI)** from the Command Palette. Use the **…** menu on your profile, choose **Export…** and save it as a local file.
3. Unpack it, choosing an id for it:

   ```sh
   python3 scripts/new_profile.py path/to/exported.code-profile --id my-dark-setup
   ```

4. Clean it up in `src/my-dark-setup/`:
   - Fill in every `TODO` in `profile.json` and `README.md`.
   - Remove settings that only make sense on your computer.
   - Remove extensions the profile does not need.
   - Put each `//` comment on its own line, and remove trailing commas and `/* */` comments.
5. Add a real screenshot at `docs/my-dark-setup/preview.png`. Check it for private file names, project names and messages.
6. Build and check:

   ```sh
   python3 scripts/build.py
   python3 scripts/validate.py
   ```

7. Import `profiles/my-dark-setup.code-profile` into VS Code and check that it works.
8. Commit everything, including the built file and the updated `README.md`, and open a pull request.

### What goes in profile.json

| Field | Value |
| --- | --- |
| `id` | The same as the folder name |
| `name` | The name shown in VS Code |
| `description` | One sentence |
| `author` | Your GitHub handle, without the `@` |
| `platforms` | The systems you actually tested: `macos`, `windows`, `linux` |
| `requires` | VS Code version or features, and fonts |
| `icon` | The icon id from the export |
| `keybindingsPlatform` | From the export: 1 is macOS, 2 is Linux, 3 is Windows. `null` without a `keybindings.jsonc` |
| `globalState` | From the export, or `{}`. Keep only layout state the profile needs |

`keybindings.jsonc` is optional. Delete it if the profile has no keybindings of its own, and set `keybindingsPlatform` to `null`.

## Change an existing profile

1. Edit the files in `src/<profile-id>/`. If you made the change in VS Code instead, export the profile and run:

   ```sh
   python3 scripts/unpack.py path/to/exported.code-profile <profile-id>
   ```

   This overwrites the settings, keybindings and extensions, so check `git diff` for anything you did not mean to change.
2. Update the profile's README, and its screenshot if the look has changed.
3. Run `build.py` and `validate.py` as above, and open a pull request that describes the visible change, with a before and after screenshot.

Do not edit files in `profiles/` or the profile table in the main README by hand. `build.py` generates both.

## Naming

- The id is lowercase kebab-case, such as `my-dark-setup`: letters, digits and single hyphens.
- Name the profile after its look or purpose, not after yourself.
- If it imitates another product, say in its README that it is unofficial.

## What is not accepted

`validate.py` rejects a profile that contains any of these:

- Tasks or launch configurations.
- Settings for terminal profiles, terminal environment variables, security, updates, telemetry, the network proxy or automatic extension updates.
- Settings that choose which program to run or where it is, such as names ending in `path`, `executable` or `command`.
- Settings whose name suggests a credential: `token`, `password`, `secret` or `apikey`. The only exceptions are a few syntax and debug color names listed in `validate.py`.
- Paths inside a user's home folder, email addresses, or anything that looks like a password or key, including in comments.
- Keybindings that run a task or send text to a terminal.
- Files other than the five that make up a profile.

It also prints warnings for the reviewer about settings ending in `.args`, unusual saved UI state, and more than 15 extensions. Explain these in the pull request.

Reviewers also turn down extensions that are not on the VS Code Marketplace or have no stated reason, and bundled fonts, icons or other files that you do not have the right to share.

If a rule blocks something you think is harmless, say so in the pull request. Do not change the rule in the same pull request.

## How review works

1. The `validate` check runs on your pull request. It must pass.
2. A maintainer reads the changes, imports the built profile and tries it.
3. The maintainer merges it or asks for changes.

Please follow the [code of conduct](CODE_OF_CONDUCT.md).
