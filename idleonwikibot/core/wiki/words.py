"""English the bot writes into pages: lists of names.

Game text goes through :func:`idleonwikibot.models._core.types.spaced`; this is for the
bot's own sentences.
"""

from __future__ import annotations

from collections.abc import Iterable


def listed(names: Iterable[str]) -> str:
    """``a``, ``a and b``, ``a, b and c``."""
    items = list(names)
    if len(items) < 2:  # noqa: PLR2004 -- one name stands alone
        return "".join(items)
    return ", ".join(items[:-1]) + " and " + items[-1]


def name_key(name: str) -> str:
    """A name in a form a Cargo query can carry: its apostrophes removed, not escaped.

    Cargo strips backslashes before building SQL, so an apostrophe cannot be escaped into a query, and two are
    italic markup. Removing them gives no collisions across the game's talent and companion names, and a page
    never has to do it on the wiki, where the value may arrive HTML-escaped.
    """
    return name.replace("'", "")
