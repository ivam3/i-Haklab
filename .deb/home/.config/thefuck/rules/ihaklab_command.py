"""i-Haklab: fix the command name (i-haklab/ihaklab -> i-Haklab)."""

import os

priority = 800

TARGET = "i-Haklab"
ALIASES = {"i-haklab", "ihaklab", "i-hacklab"}
UNKNOWN_HINTS = (
    "command not found",
    "unknown command",
    "not found",
    "no such file",
)


def _name(command):
    return os.path.basename(command.script_parts[0]) if command.script_parts else ""


def _unknown(output):
    text = (output or "").lower()
    return any(hint in text for hint in UNKNOWN_HINTS)


def match(command):
    name = _name(command)
    return (name != TARGET
            and name.lower().replace("_", "-") in ALIASES
            and _unknown(command.output))


def get_new_command(command):
    original = command.script_parts[0]
    directory = os.path.dirname(original)
    fixed = os.path.join(directory, TARGET) if directory else TARGET
    return command.script.replace(original, fixed, 1)
