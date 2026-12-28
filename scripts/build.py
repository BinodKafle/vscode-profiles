#!/usr/bin/env python3
"""Pack src/<profile>/ into profiles/<profile>.code-profile.

Usage:
    python3 scripts/build.py              build every profile under src/
    python3 scripts/build.py <profile>    build one profile

The files under src/ are the source of truth. The settings and keybindings are
packed exactly as written, comments included, after checking that they parse.
"""

import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SRC = ROOT / "src"
OUT = ROOT / "profiles"


def read_text(path):
    # newline="" turns off newline translation, so the text is packed unchanged.
    with open(path, encoding="utf-8", newline="") as f:
        return f.read()


def blank_comment_lines(text):
    """Blank out lines that hold only a // comment.

    Only whole-line comments are touched, so "//" inside a string (a URL, for
    example) survives. Lines are blanked rather than removed so that line numbers
    in JSON errors match the file.
    """
    return "\n".join(
        "" if line.lstrip().startswith("//") else line for line in text.split("\n")
    )


def parse(path, text, expected_type):
    try:
        value = json.loads(text)
    except json.JSONDecodeError as e:
        sys.exit(f"error: {path.relative_to(ROOT)} is not valid JSON: {e}")
    if not isinstance(value, expected_type):
        sys.exit(
            f"error: {path.relative_to(ROOT)} must contain a JSON "
            f"{'object' if expected_type is dict else 'array'}"
        )
    return value


def dump(value):
    # Same formatting as the original export: default separators, raw Unicode.
    return json.dumps(value, ensure_ascii=False)


def build(name):
    src = SRC / name
    if not src.is_dir():
        sys.exit(f"error: no such profile: {src.relative_to(ROOT)}")

    settings_path = src / "settings.jsonc"
    keybindings_path = src / "keybindings.jsonc"
    extensions_path = src / "extensions.json"
    meta_path = src / "profile.json"

    settings = read_text(settings_path)
    parse(settings_path, blank_comment_lines(settings), dict)
    keybindings = read_text(keybindings_path)
    parse(keybindings_path, blank_comment_lines(keybindings), list)
    extensions = parse(extensions_path, read_text(extensions_path), list)
    meta = parse(meta_path, read_text(meta_path), dict)

    missing = {"name", "icon", "keybindingsPlatform", "globalState"} - meta.keys()
    if missing:
        sys.exit(
            f"error: {meta_path.relative_to(ROOT)} is missing: {', '.join(sorted(missing))}"
        )

    profile = {
        "name": meta["name"],
        "icon": meta["icon"],
        "settings": dump({"settings": settings}),
        "keybindings": dump(
            {"keybindings": keybindings, "platform": meta["keybindingsPlatform"]}
        ),
        "extensions": dump(extensions),
        "globalState": dump(meta["globalState"]),
    }

    OUT.mkdir(exist_ok=True)
    out = OUT / f"{name}.code-profile"
    with open(out, "w", encoding="utf-8", newline="") as f:
        f.write(dump(profile))
    print(f"built {out.relative_to(ROOT)} ({len(extensions)} extensions)")


def main():
    if len(sys.argv) > 2 or sys.argv[1:] in (["-h"], ["--help"]):
        sys.exit(__doc__.strip())
    names = sys.argv[1:] or sorted(p.name for p in SRC.iterdir() if p.is_dir())
    if not names:
        sys.exit("error: no profiles found under src/")
    for name in names:
        build(name)


if __name__ == "__main__":
    main()
