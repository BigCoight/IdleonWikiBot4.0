"""English the bot writes into pages: lists of names, days, spans and a shop's names.

Game text goes through :func:`idleonwikibot.models._core.types.spaced`; this is for the
bot's own sentences.
"""

from __future__ import annotations

import string
from collections.abc import Iterable
from typing import Protocol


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


#: How a screen marks a text it cuts and the line that finishes it.
CUT = "..."


def screen_text(text: str, continued: str | None) -> str | None:
    """A text the screen cuts, joined to its second line with one ``...`` as the screen shows them in turn; None
    where it shows the text whole."""
    if not continued:
        return None
    return f"{text.removesuffix(CUT).rstrip()}{CUT} {continued.removeprefix(CUT).lstrip()}"


class Scored(Protocol):
    """A player's place: their name and score."""

    @property
    def name(self) -> str: ...

    @property
    def score(self) -> float: ...


def with_score(place: Scored | None) -> str:
    """``Bo (1,234)``: a player and their score, whole and with commas; blank where nobody held the place."""
    if place is None:
        return ""
    return f"{place.name} ({place.score:,.0f})"


def with_commas(values: Iterable[object]) -> str | None:
    """``5, 6, 7``: each value written out, between commas; None for none."""
    return ", ".join(f"{one}" for one in values) or None


def counted(count: int, word: str | None) -> str | None:
    """``1 tool``, ``2 tools``: so many of a word; None for a thing that stands alone (no word)."""
    if word is None:
        return None
    return f"{count} {word}{'' if count == 1 else 's'}"


MONTHS = ("January", "February", "March", "April", "May", "June", "July", "August", "September", "October",
          "November", "December")


def long_day(iso: str) -> str:
    """``2026-09-18`` as ``September 18, 2026``."""
    year, month, date = iso.split("-")
    return f"{MONTHS[int(month) - 1]} {int(date)}, {year}"


def dated(iso: str | None, build: str) -> str:
    """A day as :func:`long_day` writes it, or the build (``Version 1.02``) where it is not known."""
    return long_day(iso) if iso else f"Version {build}"


def span(start: str, end: str) -> str:
    """From ``start`` to ``end``, with an en dash: ``March 17, 2026 &ndash; Current``."""
    return f"{start} &ndash; {end}"


def shop_name(name: str) -> str:
    """A shop's name for a purchase as the wiki writes it: the game's words, each capitalised once."""
    return string.capwords(name.lower())
