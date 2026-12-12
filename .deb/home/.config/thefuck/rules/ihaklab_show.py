"""i-Haklab: fix the argument of `i-Haklab show <arg>`."""

from thefuck.utils import get_close_matches, replace_argument

priority = 720
requires_output = False

ALIASES = {"i-haklab", "ihaklab", "i-hacklab"}
ARGS = ["alltools", "instatools", "books", "tutorials"]


def match(command):
    parts = command.script_parts
    if len(parts) < 2 or parts[1] != "show":
        return False
    if parts[0].rsplit("/", 1)[-1].lower() not in ALIASES:
        return False
    return len(parts) == 2 or parts[2] not in ARGS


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
    return [replace_argument(script, parts[2], arg)
            for arg in _suggest(parts[2], ARGS)]
