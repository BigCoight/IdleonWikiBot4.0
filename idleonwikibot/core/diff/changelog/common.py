"""What the changelog's readers share: its limits and markers, and how one value is written as text."""

from __future__ import annotations

import json
from typing import Any

from idleonwikibot.core.diff.data import MISSING
from idleonwikibot.core.wiki.values import reading

#: How much of one value is shown before it is cut. A description field runs to
#: a paragraph, and a changelog that wraps is a changelog nobody finishes.
VALUE_LIMIT = 70


#: Characters of run-up kept before the first difference when a long value is
#: windowed. Enough for a word or two of context to place the change.
AROUND = 12


#: How many containers deep a value is opened before what is left is printed
#: as it stands. Four path segments: the field, a key inside its value, an
#: element of a list, and that element's own field --
#: `Drops -> Drops [3] -> Item`.
#:
#: **Measured before it was chosen**, over every changed field of four
#: adjacent capture pairs -- 6,570 of them: **6,532 are scalars**, 5 are one
#: container deep, 31 are two, and **2 reach three and nothing goes further**.
#: Both of the two are `EnemyRepo.drops`, a monster's drop table: an object
#: holding a list of drops, each of them an object.
#:
#: So this opens everything the archive holds and refuses the level below it.
#: A container still unopened at the cap keeps its own line and is printed as
#: the value it is. **The alternative is a wall**: arbitrary structure expanded
#: to its leaves turns one changed row into a page, and a changelog nobody
#: finishes reports nothing.
VALUE_DEPTH = 3


#: What separates a field from a field inside it. `Card data -> Display name`.
PATH = " → "


#: What a value that is not there on one side is shown as.
ABSENT = "--"


#: What the game writes in a text column it has nothing to put in. It is the
#: game's space, so a column holding one and nothing else holds no answer --
#: `Special type | _` was written on every enemy that has no special type.
NOTHING = "_"


#: The field every model gives the game's own id for a thing. **Never written on
#: a page.** It is an address rather than a fact: where it is the row's key the
#: heading already carries it, and where it is not, the same object carries the
#: name a reader knows. `GrasslandaTown` under a heading that says Blunder Hills
#: tells a reader nothing they can act on.
INTERNAL_NAME = "internalName"


#: And what a *field* one capture does not have at all is shown as. Not the
#: same thing as an empty value, and the difference is the point: one is the
#: game, the other is this project's models moving between two captures.
NO_FIELD = "(no such field)"


#: Rows or rules listed on one page before the rest become a count. Generous,
#: because the point of splitting a patch into pages is that any one of them
#: can afford to be complete.
PAGE_LIMIT = 400


# ----------------------------------------------------------------------
# the data side


#: Between one numbered element and the next. A middle dot rather than a comma,
#: because the values are often decimals and ``0.28, 0.35`` reads for a moment
#: as one number cut in half.
BETWEEN_ELEMENTS = " \u00b7 "


def _scalars(value: Any) -> bool:
    """Whether a value is a list of things that are each one value.

    A list of objects is a table and is written as one, an entry per element
    with its fields beneath. A list of numbers or names is a sentence.
    """
    return (
        isinstance(value, list)
        and bool(value)
        and not any(isinstance(one, dict | list) for one in value)
    )


def _numbered(elements: list[Any]) -> str:
    """A whole list as one value, its elements numbered from one.

    The position is kept because it is often what an element *means* -- a
    companion's ``chances`` are its five star tiers -- and five bare numbers in
    a row say nothing about which is which. **Numbered from one**: ``[0]`` is an
    array index, and a reader counting through a list starts at the first.

    This is the shape a list takes when a row *has* it. A list that **changed**
    is written an index at a time, because there the index is the news: which
    element moved is the whole of what happened.
    """
    return BETWEEN_ELEMENTS.join(
        f"{at}) {_text(one)}" for at, one in enumerate(elements, start=1)
    )


def _text(value: Any) -> str:
    """One value as a line of text, at whatever length it turns out to be."""
    if value is MISSING:
        return NO_FIELD
    if value is None:
        return ABSENT
    if _scalars(value):
        return _numbered(value)
    if isinstance(value, bool):
        # Before the number check: a bool is an int in Python, and `True`
        # through a number writer is `1`.
        return str(value)
    if isinstance(value, (int, float)):
        # `1e-07` is Python's notation rather than a reading, and
        # `1999999999999999891150461974085632` is the double's rather than the
        # game's -- it wrote `2e33`. Both ends go through one writer.
        return reading(value)
    text = value if isinstance(value, str) else json.dumps(value, ensure_ascii=False)
    return " ".join(text.split())


def _short(value: Any, limit: int | None = VALUE_LIMIT) -> str:
    text = _text(value)
    if limit is None or len(text) <= limit:
        return text
    return text[: limit - 1] + "…"


def _windowed(before: Any, after: Any, limit: int | None = VALUE_LIMIT) -> tuple[str, str]:
    """Two long values, cut around where they differ rather than from the start.

    The common prefix is measured first and the window opens :data:`AROUND`
    characters before it, so the difference is on screen by construction.
    Cutting from the start instead gives two identical 70-character prefixes
    for a list that changed past element ten: the beginning of a forty-element
    list is exactly the part that did not change.
    """
    was, now = _text(before), _text(after)
    if limit is None or (len(was) <= limit and len(now) <= limit):
        return was, now
    common = 0
    while common < min(len(was), len(now)) and was[common] == now[common]:
        common += 1
    start = max(0, common - AROUND)
    return _cut(was, start, limit), _cut(now, start, limit)


def _cut(text: str, start: int, limit: int | None = VALUE_LIMIT) -> str:
    """One value from ``start``, marked at whichever end was cut off."""
    if limit is None:
        return text
    if len(text) <= limit and not start:
        return text
    head = "…" if start else ""
    body = text[start : start + limit - len(head)]
    tail = "…" if start + len(body) < len(text) else ""
    return f"{head}{body[: limit - len(head) - len(tail)]}{tail}"
