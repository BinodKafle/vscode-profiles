"""Code shared by build.py, unpack.py, new_profile.py and validate.py."""

import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SRC = ROOT / "src"
OUT = ROOT / "profiles"
DOCS = ROOT / "docs"

ID_PATTERN = re.compile(r"[a-z0-9]+(-[a-z0-9]+)*")
PLATFORMS = ("macos", "windows", "linux")
# The numbers VS Code writes into an exported profile's keybindings.
KEYBINDINGS_PLATFORMS = {1: "macos", 2: "linux", 3: "windows"}
META_FIELDS = (
    "id",
    "name",
    "description",
    "author",
    "platforms",
    "requires",
    "icon",
    "keybindingsPlatform",
    "globalState",
)


class ProfileError(Exception):
    """A problem with a profile's files, worded for the person fixing it."""


def rel(path):
    try:
        return path.relative_to(ROOT).as_posix()
    except ValueError:
        return str(path)


def read_text(path):
    # newline="" turns off newline translation, so the text is used unchanged.
    try:
        with open(path, encoding="utf-8", newline="") as f:
            return f.read()
    except FileNotFoundError:
        raise ProfileError(f"{rel(path)}: file is missing") from None
    except UnicodeDecodeError:
        raise ProfileError(f"{rel(path)}: file is not UTF-8 text") from None


def write_text(path, text):
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(text)


def is_comment(line):
    return line.lstrip().startswith("//")


def blank_comment_lines(text):
    """Blank out lines that hold only a // comment.

    Only whole-line comments are touched, so "//" inside a string (a URL, for
    example) survives. Lines are blanked rather than removed so that line numbers
    in JSON errors match the file.
    """
    return "\n".join("" if is_comment(line) else line for line in text.split("\n"))


def _unique_keys(pairs):
    result = {}
    for key, value in pairs:
        if key in result:
            raise ValueError(f'the key "{key}" appears twice in the same object')
        result[key] = value
    return result


def _reject_constant(value):
    raise ValueError(f"{value} is not a JSON value")


def parse(path, text, expected_type, comments=False):
    """Parse JSON strictly, so that these checks and VS Code read it the same way."""
    # VS Code ends a // comment at a lone carriage return. Allowing one here
    # would let a setting hide behind what looks like a comment line.
    if "\r" in text:
        raise ProfileError(f"{rel(path)}: use LF line endings, not CRLF or CR")
    try:
        value = json.loads(
            blank_comment_lines(text) if comments else text,
            object_pairs_hook=_unique_keys,
            parse_constant=_reject_constant,
        )
    except (ValueError, RecursionError) as e:
        raise ProfileError(f"{rel(path)}: not valid JSON: {e}") from None
    if not isinstance(value, expected_type):
        kind = "object" if expected_type is dict else "array"
        raise ProfileError(f"{rel(path)}: must contain a JSON {kind}")
    return value


def load_meta(profile_id):
    path = SRC / profile_id / "profile.json"
    meta = parse(path, read_text(path), dict)
    missing = [field for field in META_FIELDS if field not in meta]
    if missing:
        raise ProfileError(f"{rel(path)}: missing fields: {', '.join(missing)}")
    return meta


def load_settings(profile_id):
    path = SRC / profile_id / "settings.jsonc"
    text = read_text(path)
    return text, parse(path, text, dict, comments=True)


def load_keybindings(profile_id):
    """Return (text, bindings), or (None, []) if the profile has no keybindings."""
    path = SRC / profile_id / "keybindings.jsonc"
    if not path.exists():
        return None, []
    text = read_text(path)
    return text, parse(path, text, list, comments=True)


def load_extensions(profile_id):
    path = SRC / profile_id / "extensions.json"
    extensions = parse(path, read_text(path), list)
    for i, extension in enumerate(extensions, 1):
        if (
            not isinstance(extension, dict)
            or extension.keys() != {"id", "displayName"}
            or not all(isinstance(v, str) and v for v in extension.values())
        ):
            raise ProfileError(
                f"{rel(path)}: entry {i} must have exactly two text fields, "
                '"id" and "displayName"'
            )
    return extensions


def dump(value):
    # Same formatting as a VS Code export: raw Unicode, default separators.
    return json.dumps(value, ensure_ascii=False)


def pretty(value):
    return json.dumps(value, ensure_ascii=False, indent=2) + "\n"


def pack(profile_id):
    """Return the text of profiles/<id>.code-profile, built from src/<id>/."""
    meta = load_meta(profile_id)
    settings, _ = load_settings(profile_id)
    keybindings, _ = load_keybindings(profile_id)
    extensions = load_extensions(profile_id)

    profile = {
        "name": meta["name"],
        "icon": meta["icon"],
        "settings": dump({"settings": settings}),
    }
    if keybindings is not None:
        profile["keybindings"] = dump(
            {"keybindings": keybindings, "platform": meta["keybindingsPlatform"]}
        )
    profile["extensions"] = dump(
        [
            {"identifier": {"id": e["id"]}, "displayName": e["displayName"]}
            for e in extensions
        ]
    )
    if meta["globalState"]:
        profile["globalState"] = dump(meta["globalState"])
    return dump(profile)


def profile_ids():
    if not SRC.is_dir():
        return []
    return sorted(
        p.name for p in SRC.iterdir() if p.is_dir() and not p.name.startswith(".")
    )


def write_export(source, profile_id):
    """Unpack an exported .code-profile's content into src/<id>/.

    Writes the settings, keybindings and extensions. Returns (export, notes):
    the parts of the export that belong in profile.json, and messages about
    anything that was left out or changed.
    """
    notes = []
    try:
        profile = json.loads(Path(source).read_text(encoding="utf-8"))
        sections = {
            key: json.loads(profile[key])
            for key in ("settings", "keybindings", "extensions", "globalState")
            if profile.get(key)
        }
        settings = sections.get("settings", {}).get("settings") or "{}\n"
        keybindings = sections.get("keybindings", {}).get("keybindings")
        platform = sections.get("keybindings", {}).get("platform")
        extensions = []
        for e in sections.get("extensions", []):
            extension_id = e["identifier"]["id"]
            if e.get("disabled"):
                notes.append(f"left out {extension_id}: it is disabled in the export")
                continue
            extensions.append(
                {"id": extension_id, "displayName": e.get("displayName") or extension_id}
            )
        export = {
            "name": profile["name"],
            "icon": profile.get("icon") or "",
            "keybindingsPlatform": platform if keybindings else None,
            "globalState": sections.get("globalState", {}),
        }
    except OSError as e:
        raise ProfileError(f"cannot read {source}: {e.strerror}") from None
    except (ValueError, KeyError, TypeError, AttributeError) as e:
        raise ProfileError(
            f"{source} does not look like a profile exported from VS Code ({e!r})"
        ) from None

    known = {"name", "icon", "settings", "keybindings", "extensions", "globalState"}
    for key in sorted(profile.keys() - known):
        notes.append(f'left out the "{key}" section: this repository does not accept it')

    if "\r" in settings + (keybindings or ""):
        notes.append("converted line endings to LF")
        settings = settings.replace("\r\n", "\n").replace("\r", "\n")
        keybindings = keybindings and keybindings.replace("\r\n", "\n").replace("\r", "\n")

    folder = SRC / profile_id
    folder.mkdir(parents=True, exist_ok=True)
    write_text(folder / "settings.jsonc", settings)
    if keybindings:
        write_text(folder / "keybindings.jsonc", keybindings)
    write_text(folder / "extensions.json", pretty(extensions))
    return export, notes
