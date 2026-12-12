"""i-Haklab: fix the tool name passed to `i-Haklab about <tool>`."""

import os

from thefuck.utils import get_close_matches, replace_argument

priority = 730
requires_output = False


def _readme_dir():
    return os.path.expanduser("~/.local/etc/i-Haklab/Tools/Readme")


def _tools():
    try:
        files = os.listdir(_readme_dir())
    except OSError:
        return []
    return sorted(name[:-3] for name in files if name.endswith(".md"))


def match(command):
    parts = command.script_parts
    if len(parts) < 2 or parts[1] != "about":
        return False
    if parts[0].rsplit("/", 1)[-1].lower() not in {"i-haklab", "ihaklab", "i-hacklab"}:
        return False
    if len(parts) == 2:
        return True
    return not os.path.isfile(os.path.join(_readme_dir(), parts[2] + ".md"))


def _suggest(broken, candidates):
    low = broken.lower()
    prefix = sorted((c for c in candidates if c.lower().startswith(low)),
                    key=lambda c: (len(c), c.lower()))
    found = [c for c in get_close_matches(broken, candidates,
                                          n=len(candidates), cutoff=0.6)
             if c not in prefix]
    return prefix + found


def get_new_command(command):
    parts = command.script_parts
    script = command.script
    if parts[0] != "i-Haklab":
        script = script.replace(parts[0], "i-Haklab", 1)
    if len(parts) == 2:
        return ["i-Haklab show alltools"]
    return [replace_argument(script, parts[2], tool)
            for tool in _suggest(parts[2], _tools())]
