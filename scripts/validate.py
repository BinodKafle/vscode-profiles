#!/usr/bin/env python3
"""Check profiles for structural mistakes and unsafe content.

Usage:
    python3 scripts/validate.py                    check every profile
    python3 scripts/validate.py <profile-id>...    check only these profiles

Exits with status 1 if anything fails. Warnings are for the reviewer and do not fail.
"""

import math
import re
import sys
from collections import Counter

from common import (
    DOCS,
    ID_PATTERN,
    KEYBINDINGS_PLATFORMS,
    OUT,
    PLATFORMS,
    SRC,
    ProfileError,
    is_comment,
    load_extensions,
    load_keybindings,
    load_meta,
    load_settings,
    pack,
    profile_ids,
    read_text,
    rel,
)

REQUIRED_FILES = ("profile.json", "settings.jsonc", "extensions.json", "README.md")
ALLOWED_FILES = {*REQUIRED_FILES, "keybindings.jsonc"}
MAX_EXTENSIONS = 15

# Added before screenshots were required. Remove the entry once its preview exists.
PREVIEW_PENDING = {"pycharm-islands-dark"}

EXTENSION_ID = re.compile(r"[a-z0-9][a-z0-9-]*\.[a-z0-9][a-z0-9._-]*", re.IGNORECASE)
GITHUB_HANDLE = re.compile(r"[a-z0-9]+(-[a-z0-9]+)*", re.IGNORECASE)

# Compared in lowercase against the start of a setting's full name.
BLOCKED_PREFIXES = (
    "terminal.integrated.profiles",
    "terminal.integrated.defaultprofile",
    "terminal.integrated.automationprofile",
    "terminal.integrated.env",
    "security.",
    "update.",
    "telemetry.",
    "http.proxy",
    "extensions.autoupdate",
)
BLOCKED_SECTIONS = ("tasks", "launch")
BLOCKED_LAST_SEGMENTS = {
    "path",
    "executable",
    "executablepath",
    "interpreterpath",
    "serverpath",
    "binarypath",
    "command",
}
SECRET_WORDS = ("token", "password", "secret", "apikey")

# "Token" here means a syntax or debug token, not a credential. These exact names are
# the only exceptions to SECRET_WORDS.
TOKEN_COLOR_SETTINGS = {
    "editor.tokenColorCustomizations",
    "editor.semanticTokenColorCustomizations",
}
TOKEN_COLOR_NAMES = {  # allowed only inside workbench.colorCustomizations
    "debugTokenExpression.name",
    "debugTokenExpression.value",
    "debugTokenExpression.string",
    "debugTokenExpression.number",
    "debugTokenExpression.boolean",
    "debugTokenExpression.error",
    "debugTokenExpression.type",
}

# Commands that send text to a terminal or run a task.
BLOCKED_COMMANDS = {
    "workbench.action.terminal.sendSequence",
    "workbench.action.tasks.runTask",
    "workbench.action.tasks.reRunTask",
    "workbench.action.tasks.restartTask",
    "workbench.action.tasks.build",
    "workbench.action.tasks.test",
}

# "[\\/]+" also matches the doubled backslashes of JSON stored inside a string.
USER_PATH = re.compile(r"/Users/|/home/|\b[a-z]:[\\/]+Users[\\/]", re.IGNORECASE)
EMAIL = re.compile(r"[a-z0-9._%+-]+@[a-z0-9-]+(\.[a-z0-9-]+)*\.[a-z]{2,}", re.IGNORECASE)
CREDENTIAL = re.compile(
    r"\bgh[pousr]_[A-Za-z0-9]{20,}"  # GitHub
    r"|\bgithub_pat_[A-Za-z0-9_]{20,}"
    r"|\bglpat-[A-Za-z0-9_-]{16,}"  # GitLab
    r"|\bsk-[A-Za-z0-9_-]{16,}"  # OpenAI, Anthropic
    r"|\b[sr]k_(live|test)_[A-Za-z0-9]{16,}"  # Stripe
    r"|\b(AKIA|ASIA)[0-9A-Z]{16}\b"  # AWS
    r"|\bAIza[A-Za-z0-9_-]{30,}"  # Google
    r"|\bxox[abeoprs]-[A-Za-z0-9-]{10,}"  # Slack
    r"|\bnpm_[A-Za-z0-9]{30,}"
    r"|\beyJ[A-Za-z0-9_-]{10,}\.[A-Za-z0-9_-]{10,}"  # JSON Web Token
    r"|-----BEGIN [A-Z ]*PRIVATE KEY"
    r"|\bBearer\s+[A-Za-z0-9._~+/-]{16,}"
    r"|://[^/\s:@]+:[^/\s@]+@"  # user:password@ in a URL
)
LONG_WORD = re.compile(r"[A-Za-z0-9+_=-]{32,}")


def looks_random(word):
    """True for long strings that mix letters and digits as a generated key does."""
    if not (re.search(r"[A-Za-z]", word) and re.search(r"[0-9]", word)):
        return False
    counts = Counter(word).values()
    return -sum(n / len(word) * math.log2(n / len(word)) for n in counts) >= 3.3


def unsafe_text(text):
    """Return a list of what is wrong with a piece of text."""
    found = []
    if USER_PATH.search(text):
        found.append("contains an absolute user path")
    if EMAIL.search(text):
        found.append("contains an email address")
    if CREDENTIAL.search(text) or any(map(looks_random, LONG_WORD.findall(text))):
        found.append("contains something that looks like a credential")
    return found


def walk(value, path=()):
    """Yield (path, value) for everything nested in value. Object keys extend path."""
    yield path, value
    if isinstance(value, dict):
        for key, child in value.items():
            yield from walk(child, path + (key,))
    elif isinstance(value, list):
        for child in value:
            yield from walk(child, path)


def show(path):
    return " > ".join(path) if path else "top level"


class Report:
    def __init__(self):
        self.errors = []
        self.warnings = []

    def error(self, path, message):
        self.errors.append(f"{rel(path)}: {message}")

    def warn(self, path, message):
        self.warnings.append(f"{rel(path)}: {message}")


def check_text(report, path, value, raw=""):
    """Look for paths, emails and credentials in strings, keys and comment lines."""
    seen = set()
    for where, item in walk(value):
        texts = [item] if isinstance(item, str) else []
        texts += where[-1:]
        for text in texts:
            for problem in unsafe_text(text):
                if (where, problem) not in seen:
                    seen.add((where, problem))
                    report.error(path, f"{show(where)}: {problem}")
    for number, line in enumerate(raw.split("\n"), 1):
        if is_comment(line):
            for problem in unsafe_text(line):
                report.error(path, f"comment on line {number}: {problem}")


def is_token_color(path):
    if len(path) == 1:
        return path[0] in TOKEN_COLOR_SETTINGS
    return path[0] == "workbench.colorCustomizations" and path[-1] in TOKEN_COLOR_NAMES


def check_settings(report, path, settings):
    blocked = set()
    seen = set()
    for where, _ in walk(settings):
        if not where or where in seen:  # list items share their list's path
            continue
        seen.add(where)
        key = where[-1]
        # VS Code also reads {"security": {"x": 1}} as "security.x", and applies
        # settings inside "[python]" blocks, so compare the full dotted name.
        name = ".".join(k for k in where if not re.fullmatch(r"\[.*\]", k)).lower()

        if name.split(".")[0] in BLOCKED_SECTIONS:
            problem = f'"{name.split(".")[0]}" is not allowed in settings'
        elif name.startswith(BLOCKED_PREFIXES):
            problem = "this setting is not allowed in a shared profile"
        else:
            problem = None
        if problem:
            # Report a blocked object once, not once more for each key inside it.
            if not any(where[:n] in blocked for n in range(1, len(where))):
                report.error(path, f"{show(where)}: {problem}")
            blocked.add(where)

        if key.split(".")[-1].lower() in BLOCKED_LAST_SEGMENTS:
            report.error(
                path, f"{show(where)}: settings that choose a program or path are not allowed"
            )
        squeezed = re.sub(r"[-_]", "", key).lower()
        if any(word in squeezed for word in SECRET_WORDS) and not is_token_color(where):
            report.error(path, f"{show(where)}: the name suggests a credential")
        if key.lower().endswith(".args"):
            report.warn(path, f"{show(where)}: passes arguments to a program, check them")


def check_keybindings(report, path, bindings):
    for number, binding in enumerate(bindings, 1):
        if not isinstance(binding, dict) or not isinstance(binding.get("command"), str):
            report.error(path, f'binding {number}: must be an object with a "command"')
            continue
        # Compare every string, which covers commands nested inside runCommands.
        used = {item for _, item in walk(binding) if isinstance(item, str)}
        for command in sorted(used & BLOCKED_COMMANDS):
            key = binding.get("key", "no key")
            report.error(
                path, f"binding {number} ({key}): {command} runs a task or sends text to a terminal"
            )


def check_meta(report, path, profile_id, meta, has_keybindings):
    if meta["id"] != profile_id:
        report.error(path, f'"id" must match the folder name, "{profile_id}"')
    for field in ("name", "description", "author", "requires", "icon"):
        value = meta[field]
        if not isinstance(value, str) or not value.strip():
            report.error(path, f'"{field}" must be text and not empty')
        elif "TODO:" in value:
            report.error(path, f'"{field}" still has a TODO')
        elif field != "requires" and "\n" in value:
            report.error(path, f'"{field}" must be a single line')
        elif field == "author" and not GITHUB_HANDLE.fullmatch(value):
            report.error(path, '"author" must be a GitHub handle, without the @')

    platforms = meta["platforms"]
    allowed = ", ".join(PLATFORMS)
    if not isinstance(platforms, list) or not platforms:
        report.error(path, f'"platforms" must list the systems you tested, from: {allowed}')
    else:
        for platform in platforms:
            if platform not in PLATFORMS:
                report.error(path, f'"platforms" has {platform!r}, allowed values: {allowed}')
        if len({str(p) for p in platforms}) != len(platforms):
            report.error(path, '"platforms" has a duplicate')

    number = meta["keybindingsPlatform"]
    if has_keybindings:
        if type(number) is not int or number not in KEYBINDINGS_PLATFORMS:
            choices = ", ".join(f"{n} ({p})" for n, p in KEYBINDINGS_PLATFORMS.items())
            report.error(path, f'"keybindingsPlatform" must be one of: {choices}')
    elif number is not None:
        report.error(path, '"keybindingsPlatform" must be null without a keybindings.jsonc')

    state = meta["globalState"]
    if state == {}:
        return
    if (
        not isinstance(state, dict)
        or state.keys() != {"storage"}
        or not isinstance(state["storage"], dict)
    ):
        report.error(path, '"globalState" must be {} or an object holding only "storage"')
        return
    for key in state["storage"]:
        if key != "workbench.panel.alignment":
            report.warn(path, f"globalState > storage > {key}: check that this is needed")


def check_extensions(report, path, extensions):
    seen = set()
    for extension in extensions:
        extension_id = extension["id"]
        if not EXTENSION_ID.fullmatch(extension_id):
            report.error(path, f'"{extension_id}" is not in the form publisher.name')
        if extension_id.lower() in seen:
            report.error(path, f'"{extension_id}" is listed twice')
        seen.add(extension_id.lower())
    if len(extensions) > MAX_EXTENSIONS:
        report.warn(path, f"{len(extensions)} extensions, more than {MAX_EXTENSIONS}")


def check_preview(report, profile_id):
    path = DOCS / profile_id / "preview.png"
    if path.is_symlink():
        report.error(path, "must be a regular file, not a link")
    elif path.is_file():
        with open(path, "rb") as f:
            if f.read(8) != b"\x89PNG\r\n\x1a\n":
                report.error(path, "is not a PNG image")
    elif profile_id in PREVIEW_PENDING:
        report.warn(path, "the screenshot is still to be added")
    else:
        report.error(path, "a screenshot is required")


def check_profile(report, profile_id):
    folder = SRC / profile_id
    if not ID_PATTERN.fullmatch(profile_id):
        report.error(folder, "the folder name must be lowercase kebab-case")
    if folder.is_symlink():
        report.error(folder, "must be a regular folder, not a link")
        return
    for item in sorted(folder.iterdir()):
        if item.name == ".DS_Store":
            continue
        if item.name not in ALLOWED_FILES:
            report.error(item, "unexpected file, a profile may not contain this")
        elif item.is_symlink() or not item.is_file():
            report.error(item, "must be a regular file")
            return
    for name in REQUIRED_FILES:
        if not (folder / name).exists():
            report.error(folder / name, "file is missing")
    if (folder / "README.md").exists():
        try:
            if "TODO:" in read_text(folder / "README.md"):
                report.error(folder / "README.md", "still has a TODO")
        except ProfileError as e:
            report.errors.append(str(e))
    check_preview(report, profile_id)

    # Load each file on its own, so one broken file does not hide other problems.
    def load(loader, name):
        try:
            return loader(profile_id)
        except ProfileError as e:
            if (folder / name).exists():  # a missing file is already reported
                report.errors.append(str(e))
            return None

    meta = load(load_meta, "profile.json")
    settings = load(load_settings, "settings.jsonc")
    keybindings = load(load_keybindings, "keybindings.jsonc")
    extensions = load(load_extensions, "extensions.json")

    if meta is not None:
        path = folder / "profile.json"
        check_meta(report, path, profile_id, meta, (folder / "keybindings.jsonc").exists())
        check_text(report, path, meta)
    if settings is not None:
        path = folder / "settings.jsonc"
        check_settings(report, path, settings[1])
        check_text(report, path, settings[1], settings[0])
    if keybindings is not None and keybindings[0] is not None:
        path = folder / "keybindings.jsonc"
        check_keybindings(report, path, keybindings[1])
        check_text(report, path, keybindings[1], keybindings[0])
    if extensions is not None:
        path = folder / "extensions.json"
        check_extensions(report, path, extensions)
        check_text(report, path, extensions)

    if None not in (meta, settings, keybindings, extensions):
        built = OUT / f"{profile_id}.code-profile"
        try:
            if built.is_symlink():
                report.error(built, "must be a regular file, not a link")
            elif read_text(built) != pack(profile_id):
                report.error(built, "does not match src/, run scripts/build.py")
        except ProfileError as e:
            report.errors.append(f"{e}, run scripts/build.py")


def main():
    if sys.argv[1:] in (["-h"], ["--help"]):
        sys.exit(__doc__.strip())
    known = profile_ids()
    chosen = sys.argv[1:] or known
    failed = 0
    for profile_id in chosen:
        report = Report()
        if profile_id in known:
            check_profile(report, profile_id)
        else:
            report.error(SRC / profile_id, "no such profile")
        print(f"{'FAIL' if report.errors else 'ok':4}  {profile_id}")
        for message in report.errors:
            print(f"  error: {message}")
        for message in report.warnings:
            print(f"  warning: {message}")
        failed += bool(report.errors)

    if not sys.argv[1:]:
        # A built file without sources would be downloadable but never checked.
        for path in sorted(OUT.iterdir()) if OUT.is_dir() else []:
            if path.name == ".DS_Store":
                continue
            if path.suffix != ".code-profile" or path.stem not in known:
                print(f"FAIL  {rel(path)}\n  error: no matching folder under src/")
                failed += 1
        if not known:
            print("FAIL  no profiles found under src/")
            failed += 1

    if failed:
        sys.exit(f"\n{failed} failed")
    print(f"\nAll {len(chosen)} passed")


if __name__ == "__main__":
    main()
