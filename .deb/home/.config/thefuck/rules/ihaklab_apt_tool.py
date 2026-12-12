"""i-Haklab: fix tool names in the apt wrapper (apt install opncode)."""

import os

from thefuck.utils import get_close_matches, replace_argument

priority = 740

VERBS = {"install", "reinstall", "remove", "purge", "uninstall", "search"}
HINTS = (
    "unable to locate package",
    "couldn't find any package",
    "no installation candidate",
)


def _tools():
    path = os.path.expanduser("~/.local/etc/i-Haklab/Tools/listoftools")
    try:
        with open(path, encoding="utf-8") as fh:
            return sorted(line.strip() for line in fh if line.strip())
    except OSError:
        return []


def match(command):
    parts = command.script_parts
    if len(parts) < 3 or os.path.basename(parts[0]) not in {"apt", "apt-get"}:
        return False
    if parts[1] not in VERBS:
        return False
    output = (command.output or "").lower()
    return any(hint in output for hint in HINTS)


def _suggest(broken, candidates):
    low = broken.lower()
    prefix = sorted((c for c in candidates if c.lower().startswith(low)),
                    key=lambda c: (len(c), c.lower()))
    found = [c for c in get_close_matches(broken, candidates,
                                          n=len(candidates), cutoff=0.6)
             if c not in prefix]
    return prefix + found


def get_new_command(command):
    broken = next((part for part in command.script_parts[2:]
                   if not part.startswith("-")), None)
    if not broken:
        return []
    return [replace_argument(command.script, broken, tool)
            for tool in _suggest(broken, _tools()) if tool != broken]
