# Security

A VS Code profile can install extensions and change settings. Extensions run code on your computer. Read a profile before you import it, even one from this repository: its files are in `src/<profile-id>/`, and VS Code shows the contents before it creates the profile.

## What the automatic checks cover

Every pull request is checked by [`scripts/validate.py`](scripts/validate.py). It rejects:

- tasks and launch configurations;
- settings for terminal profiles, terminal environment variables, security, updates, telemetry, the network proxy and automatic extension updates;
- settings whose names show that they choose a program or path, or hold a credential;
- keybindings that run a task or send text to a terminal through the commands it knows about;
- user paths, email addresses and text that looks like a credential;
- a downloadable file that does not match its readable source.

## What they do not cover

- The code of the extensions. A profile lists extensions by id, and VS Code installs the version that is current when you import it.
- Whether an extension exists, is trustworthy, or is the one its display name suggests.
- Every setting or command that could be misused. The checks look for known names, and extensions can add their own.
- Changes to the checks themselves. A maintainer has to review those.

A maintainer imports and tries each contributed profile before merging it. That catches visible problems, not hidden ones.

## Reporting a problem

Open an [issue](https://github.com/BinodKafle/vscode-profiles/issues) and name the profile and the setting, keybinding or extension. If publishing the details would put people at risk, leave them out and ask the maintainer for a private way to send them.

Report problems in an extension to its publisher, and problems in VS Code to Microsoft.
