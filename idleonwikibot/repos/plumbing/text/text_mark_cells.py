"""A readout's cells: its entries, a cell's text, a resolved mark and a count."""

from __future__ import annotations

from idleonwikibot.core.extract.game_values import Json
from idleonwikibot.models.plumbing.text.text_mark_readout import (
    MarkVerdict,
    TextMarkReading,
)

#: Verdicts that leave the character where it was found. `Presentation` is the
#: page's to write, as ``{`` always is; `NotAMark` was never a substitution.
KEPT = (MarkVerdict.Presentation, MarkVerdict.NotAMark)


def entries(held: Json) -> list[tuple[str, Json]]:
    """One level of a section, as ``(address, value)``.

    An array is addressed by position and an object by its own key, which is
    what the game gives it. A section that is neither has no rows to address and
    comes back empty rather than raising: the reading that named it is refused
    above, where the message can say which section and which entry.
    """
    if isinstance(held, dict):
        return [(str(key), value) for key, value in held.items()]
    if isinstance(held, list):
        return [(str(at), value) for at, value in enumerate(held)]
    return []


def cell(row: Json, column: int) -> str:
    """The text of one row, whether or not the row has columns.

    Most of the game's sections are rows of columns and the text is one of them.
    A few are not: `Research` holds a separate list at every index and each
    entry of that list is a whole sentence, so the row **is** the text and there
    is no column to pick. Asking for one anyway would index a character.
    """
    if not isinstance(row, list):
        return str(row)
    return str(row[column]) if column < len(row) else ""


def resolved(reading: TextMarkReading, at: int) -> dict[tuple[str, int], str]:
    """One reading as the substitution it makes, or nothing where it makes none."""
    if reading.verdict is MarkVerdict.Says:
        return {(reading.mark, at): reading.value}
    if reading.verdict in KEPT:
        return {(reading.mark, at): reading.mark}
    return {}


def mark_count(reading: TextMarkReading, counted: int) -> TextMarkReading:
    """A column or purpose reading as this capture holds it.

    The declaration's `covers` is the newest capture's count and a ceiling on
    every other; what a held reading carries is how many rows *this* capture
    has, so an older capture does not claim rows it never shipped.
    """
    return reading.model_copy(update={"covers": counted})
