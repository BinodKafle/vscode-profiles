#!/usr/bin/env python3
"""Start a new profile from one exported from VS Code.

Usage:
    python3 scripts/new_profile.py <exported.code-profile> --id <profile-id>

Unpacks the export into src/<profile-id>/ and writes a profile.json and README.md
with TODO entries to fill in. <profile-id> is lowercase kebab-case, for example
"my-dark-setup".
"""

import argparse
import sys

from common import (
    DOCS,
    ID_PATTERN,
    SRC,
    ProfileError,
    pretty,
    write_export,
    write_text,
)

README = """\
# {name}

TODO: Say what this profile is in a sentence or two.

![{name}](../../docs/{id}/preview.png)

## Requirements

TODO: VS Code version, fonts and anything else it needs.

## What it changes

TODO: Describe the look, keys and behavior, starting with what people notice first.
"""


def main():
    parser = argparse.ArgumentParser(
        description="Start a new profile from one exported from VS Code."
    )
    parser.add_argument("export", help="the .code-profile file exported from VS Code")
    parser.add_argument("--id", required=True, help="folder name, in lowercase kebab-case")
    args = parser.parse_args()

    if not ID_PATTERN.fullmatch(args.id):
        sys.exit(f'error: "{args.id}" is not lowercase kebab-case, like "my-dark-setup"')
    folder = SRC / args.id
    if folder.exists():
        sys.exit(f"error: src/{args.id} already exists (use unpack.py to update it)")
    try:
        export, notes = write_export(args.export, args.id)
    except ProfileError as e:
        sys.exit(f"error: {e}")

    meta = {
        "id": args.id,
        "name": export["name"],
        "description": "TODO: one sentence about this profile.",
        "author": "TODO: your GitHub handle",
        "platforms": [],
        "requires": "TODO: VS Code version or features, and fonts.",
        "icon": export["icon"],
        "keybindingsPlatform": export["keybindingsPlatform"],
        "globalState": export["globalState"],
    }
    write_text(folder / "profile.json", pretty(meta))
    write_text(folder / "README.md", README.format(id=args.id, name=export["name"]))
    (DOCS / args.id).mkdir(parents=True, exist_ok=True)

    print(f"created src/{args.id}")
    for note in notes:
        print(f"  note: {note}")
    print(
        f"""
Next:
  1. Fill in the TODO entries in src/{args.id}/profile.json and README.md.
  2. Remove personal settings and extensions the profile does not need.
  3. Save a screenshot as docs/{args.id}/preview.png.
  4. Run scripts/build.py, then scripts/validate.py."""
    )


if __name__ == "__main__":
    main()
