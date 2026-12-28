#!/usr/bin/env python3
"""Update an existing profile from a new VS Code export.

Usage:
    python3 scripts/unpack.py <exported.code-profile> <profile-id>

Overwrites the settings, keybindings and extensions in src/<profile-id>/, and the
matching fields in profile.json. The id, name, description, author, platforms and
requires fields are kept. To add a new profile, use new_profile.py instead.
"""

import sys

from common import SRC, ProfileError, load_meta, pretty, profile_ids, write_export, write_text


def main():
    if len(sys.argv) != 3:
        sys.exit(__doc__.strip())
    source, profile_id = sys.argv[1:]
    try:
        if profile_id not in profile_ids():
            raise ProfileError(f"no such profile: src/{profile_id} (see new_profile.py)")
        meta = load_meta(profile_id)
        export, notes = write_export(source, profile_id)
    except ProfileError as e:
        sys.exit(f"error: {e}")

    if export["keybindingsPlatform"] is None:
        if (SRC / profile_id / "keybindings.jsonc").exists():
            notes.append("the export has no keybindings: kept the existing keybindings.jsonc")
    else:
        meta["keybindingsPlatform"] = export["keybindingsPlatform"]
    meta["icon"] = export["icon"] or meta["icon"]
    meta["globalState"] = export["globalState"]
    write_text(SRC / profile_id / "profile.json", pretty(meta))

    print(f"updated src/{profile_id}")
    for note in notes:
        print(f"  note: {note}")
    print("Review the changes with git diff, then run scripts/build.py.")


if __name__ == "__main__":
    main()
