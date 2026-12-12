"""i-Haklab: fix typos in subcommands (i-Haklab abot -> i-Haklab about)."""

from thefuck.utils import get_close_matches, replace_argument

# Tried before the other i-Haklab rules: a bad subcommand must win over a
# bad command name (i-haklab abot -> i-Haklab about, not i-Haklab abot).
priority = 700
requires_output = False

TARGET = "i-Haklab"
ALIASES = {"i-haklab", "ihaklab", "i-hacklab"}

# Subcommands shipped in .deb/home/.local/libexec/i-Haklab. Kept here instead
# of read from disk so the rule also works with a stale or partial install.
SUBCOMMANDS = [
    "403bypass.CXC", "4share", "ESmsg", "about", "androforensic",
    "apkactivity", "aptup", "backup", "binchecker", "bruteforce",
    "build-uvc-cam", "chatAI", "desktop", "fakeID.CXC", "handler", "help",
    "msf", "ngroklink", "ngrokssh", "passwd", "payvid.CXC", "pd",
    "phonescan", "qemufy", "ransomux.CXC", "servers4test", "setapikey",
    "setbanner", "setshell", "setuser", "show", "speedtest", "tunnel",
    "txt2media", "usbtest", "version", "weechat.CXC",
]


def _is_ihaklab(parts):
    return bool(parts) and parts[0].rsplit("/", 1)[-1].lower() in ALIASES


def match(command):
    parts = command.script_parts
    if not _is_ihaklab(parts):
        return False
    if len(parts) == 1:
        return True
    return parts[1] not in SUBCOMMANDS


def _suggest(broken, candidates):
    """Fuzzy matches plus prefix matches (what tab-completion would offer)."""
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
    if parts[0] != TARGET:
        # i-haklab / ihaklab -> i-Haklab, keeping the rest of the line
        script = script.replace(parts[0], TARGET, 1)
    if len(parts) == 1:
        return [script + " help"]
    broken = parts[1]
    return [replace_argument(script, broken, sub)
            for sub in _suggest(broken, SUBCOMMANDS)]
