"""Find the list of one family for a 6 digit NAICS code. Free, no key."""

import re

from specstream_lists import find_lists


def naics_list(family: str, code: str, prefix: str) -> str:
    """The broadest list of `family` for NAICS `code` whose path starts with `prefix`, or '' when none exists."""
    if not re.fullmatch(r"\d{6}", code):
        raise SystemExit("Give a 6 digit NAICS code, such as 541512.")
    found = [f for f in find_lists(code, family=family, limit=50) if f["page"].startswith(prefix)]
    found.sort(key=lambda f: (f["page"].count("/"), -f["rows"]))
    return found[0]["page"] if found else ""
