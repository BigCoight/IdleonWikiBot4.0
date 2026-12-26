"""English the bot writes into pages: lists of names, days, spans and a shop's names.

Game text goes through :func:`idleonwikibot.models._core.types.spaced`; this is for the
bot's own sentences.
"""

from __future__ import annotations

import string
from collections.abc import Collection, Iterable, Sequence
from typing import Protocol

from idleonwikibot.core.text import continued
from idleonwikibot.overrides.constants import bot_parameter


def listed(names: Iterable[str]) -> str:
    """``a``, ``a and b``, ``a, b and c``."""
    items = list(names)
    if len(items) < 2:  # noqa: PLR2004 -- one name stands alone
        return "".join(items)
    return ", ".join(items[:-1]) + " and " + items[-1]


def among(given: Collection[str], everyone: Sequence[str]) -> str:
    """Which of ``everyone`` are ``given``, by the shorter list: ``All``, ``All but c and d``, ``a and b``; a lone one by its name."""
    left = [one for one in everyone if one not in given]
    if not left and len(everyone) > 1:
        return "All"
    return f"All but {listed(left)}" if 0 < len(left) < len(given) else listed(given)


def name_key(name: str) -> str:
    """A name in a form a Cargo query can carry: its apostrophes removed, not escaped.

    Cargo strips backslashes before building SQL, so an apostrophe cannot be escaped into a query, and two are
    italic markup. Removing them gives no collisions across the game's talent and companion names, and a page
    never has to do it on the wiki, where the value may arrive HTML-escaped.
    """
    return name.replace("'", "")


#: How a screen marks a text it cuts and the line that finishes it.
CUT = "..."


def screen_text(text: str, second: str | None) -> str | None:
    """A text the screen cuts over two lines, as one text (:func:`core.text.continued`); None where it shows
    the text whole."""
    return continued(text, second) if second else None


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


def available(start: str | None, first: str, end: str | None, last: str, current: bool) -> str:
    """The days something was in the game, ``December 13, 2026 &ndash; Current``: from the day its first build
    was published to the day of the first build without it, each a build's name (:func:`dated`) where the day is unknown."""
    return span(dated(start, first), "Current" if current else dated(end, last))


def capitalised(name: object) -> str:
    """The game's words as the wiki writes a name of them, each capitalised once: a purchase's, a talent's."""
    return string.capwords(str(name).lower())


def yes_no(held: bool) -> str:
    """A flag as a table cell says it: ``Yes`` or ``No``."""
    return "Yes" if held else "No"


def blank_if_none(text: str | None) -> str:
    """``text``, or the empty text a page tests for where there is none."""
    return "" if text is None else text


def with_added(text: str, added: str | None, label: str, no_text: str) -> str:
    """``text``, then ``label`` and ``added`` on a line of their own; ``label`` and ``added`` alone where
    ``text`` is ``no_text`` (a placeholder, not text); ``text`` where nothing is added."""
    if added is None:
        return text
    if text == no_text:
        return label + added
    return f"{text}<br>{label}{added}"


#: An ordinal's suffix by its last digit, ``th`` for every other; and the last two digits that take
#: ``th`` whatever the last (11th, 12th, 13th).
ORDINAL_SUFFIXES = bot_parameter({1: "st", 2: "nd", 3: "rd"}, why="an English ordinal's suffix by its last digit")
TEENTHS = bot_parameter(frozenset({11, 12, 13}), why="the last two digits of an English ordinal that take th")
DECIMAL, HUNDRED = bot_parameter((10, 100), why="the bases an English ordinal's last digit and last two digits are read in")


def ordinal(n: int) -> str:
    """An ordinal: 1st, 2nd, 3rd, 9th, 26th."""
    suffix = "th" if n % HUNDRED in TEENTHS else ORDINAL_SUFFIXES.get(n % DECIMAL, "th")
    return f"{n}{suffix}"


def after_or_never(count: int | None, what: str) -> str:
    """``what`` after the ``count``-th (``A miss after the 10th scoring hit``); ``Never`` with no count."""
    return "Never" if count is None else what.format(nth=ordinal(count))


def off_straight(degrees: float, straight: float) -> tuple[float | None, str]:
    """An angle as its size off ``straight`` and which way (``° up`` below it, ``° down`` above); none
    and no words where it is straight."""
    if degrees == straight:
        return None, ""
    return abs(degrees - straight), "° " + ("up" if degrees < straight else "down")
