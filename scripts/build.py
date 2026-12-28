#!/usr/bin/env python3
"""Pack src/<profile-id>/ into profiles/<profile-id>.code-profile.

Usage:
    python3 scripts/build.py                 build every profile
    python3 scripts/build.py <profile-id>    build one profile

Also regenerates the profile index in the root README.md. The files under src/ are
the source of truth. Settings and keybindings are packed exactly as written, comments
included, after checking that they parse.
"""

import sys

from common import (
    OUT,
    ROOT,
    SRC,
    ProfileError,
    load_meta,
    pack,
    profile_ids,
    read_text,
    rel,
    write_text,
)

# Fixed rather than read from the git remote, so that builds in a fork match.
REPO = "BinodKafle/vscode-profiles"
BRANCH = "main"
START = "<!-- profiles:start -->"
END = "<!-- profiles:end -->"
PLATFORM_NAMES = {"macos": "macOS", "windows": "Windows", "linux": "Linux"}


def cell(text):
    text = " ".join(str(text).split())
    for char, escaped in (("&", "&amp;"), ("<", "&lt;"), ("|", "\\|"), ("[", "\\[")):
        text = text.replace(char, escaped)
    return text


def index_table():
    rows = [
        "| Name | Description | Tested on | Author | Details | Download |",
        "| --- | --- | --- | --- | --- | --- |",
    ]
    for profile_id in profile_ids():
        meta = load_meta(profile_id)
        author = cell(meta["author"])
        platforms = ", ".join(PLATFORM_NAMES.get(p, cell(p)) for p in meta["platforms"])
        raw = (
            f"https://raw.githubusercontent.com/{REPO}/{BRANCH}"
            f"/profiles/{profile_id}.code-profile"
        )
        rows.append(
            f"| {cell(meta['name'])} | {cell(meta['description'])} | {platforms} "
            f"| [{author}](https://github.com/{author}) "
            f"| [README](src/{profile_id}/README.md) | [Raw file]({raw}) |"
        )
    return "\n".join(rows)


def update_index():
    path = ROOT / "README.md"
    text = read_text(path)
    if text.count(START) != 1 or text.count(END) != 1 or text.index(START) > text.index(END):
        raise ProfileError(f"README.md: needs one {START} followed by one {END}")
    before, rest = text.split(START)
    after = rest.split(END)[1]
    write_text(path, f"{before}{START}\n{index_table()}\n{END}{after}")
    print("updated the profile index in README.md")


def main():
    if len(sys.argv) > 2 or sys.argv[1:] in (["-h"], ["--help"]):
        sys.exit(__doc__.strip())
    known = profile_ids()
    names = sys.argv[1:] or known
    try:
        for name in names:
            if name not in known:
                raise ProfileError(f"no such profile: {rel(SRC / name)}")
            text = pack(name)
            OUT.mkdir(exist_ok=True)
            write_text(OUT / f"{name}.code-profile", text)
            print(f"built profiles/{name}.code-profile")
        update_index()
    except ProfileError as e:
        sys.exit(f"error: {e}")


if __name__ == "__main__":
    main()
