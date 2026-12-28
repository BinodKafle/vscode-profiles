#!/usr/bin/env python3
"""Unpack a .code-profile into src/<profile>/. The reverse of build.py.

Usage:
    python3 scripts/unpack.py <file.code-profile> [<profile>]

<profile> is the folder name to use under src/. It defaults to the file name
without its extension. Existing files in that folder are overwritten.
"""

import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SRC = ROOT / "src"
KEYS = {"name", "icon", "settings", "keybindings", "extensions", "globalState"}


def write_text(path, text):
    # newline="" turns off newline translation, so the text is written unchanged.
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(text)


def pretty(value):
    return json.dumps(value, ensure_ascii=False, indent=2) + "\n"


def main():
    if len(sys.argv) not in (2, 3) or sys.argv[1] in ("-h", "--help"):
        sys.exit(__doc__.strip())
    source = Path(sys.argv[1])
    name = sys.argv[2] if len(sys.argv) == 3 else source.stem
    if name in ("", ".", "..") or "/" in name or "\\" in name:
        sys.exit(f"error: not a valid profile folder name: {name!r}")

    profile = json.loads(source.read_text(encoding="utf-8"))
    if profile.keys() != KEYS:
        # Refuse rather than silently drop or invent a section.
        sys.exit(
            f"error: expected the keys {sorted(KEYS)}, found {sorted(profile.keys())}"
        )

    settings = json.loads(profile["settings"])
    keybindings = json.loads(profile["keybindings"])
    extensions = json.loads(profile["extensions"])
    meta = {
        "name": profile["name"],
        "icon": profile["icon"],
        "keybindingsPlatform": keybindings["platform"],
        "globalState": json.loads(profile["globalState"]),
    }

    out = SRC / name
    out.mkdir(parents=True, exist_ok=True)
    write_text(out / "settings.jsonc", settings["settings"])
    write_text(out / "keybindings.jsonc", keybindings["keybindings"])
    write_text(out / "extensions.json", pretty(extensions))
    write_text(out / "profile.json", pretty(meta))
    print(f"unpacked {source.name} into {out.relative_to(ROOT)}")


if __name__ == "__main__":
    main()
