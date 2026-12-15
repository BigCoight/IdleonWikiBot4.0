"""What a bonus list would draw wrong of a row: no words, or a mark of its words no field fills."""

from __future__ import annotations

from collections import Counter
from collections.abc import Mapping, Sequence

from idleonwikibot.core.extract.game_values import JsonLike, is_entry

#: What fills each of the game's marks in a row's text, as Module:Bonuses fills them: the fields
#: of the row any one of which writes it.
FILLED_BY: dict[str, tuple[str, ...]] = {
    "{": ("curve", "tiers", "brace", "fixed", "readsSave"),
    "}": ("curve", "secondCurve", "fixed", "readsSave"),
    "$": ("dollarCurve",),
}


def unwritten(entry: Mapping[str, JsonLike]) -> str | None:
    """What a list would draw wrong of one row: ``no text``, a mark no field fills
    (``unfilled``), or None."""
    text = entry.get("text")
    if not isinstance(text, str) or not text:
        return "no text"
    marks = entry.get("marks")
    held: Mapping[str, JsonLike] = marks if is_entry(marks) else {}
    for mark, fields in FILLED_BY.items():
        if mark in text and mark not in held and not any(field in entry for field in fields):
            return "unfilled"
    return None


def unwritten_by_system(entries: Sequence[Mapping[str, JsonLike]]) -> dict[str, Counter[str]]:
    """How many rows of each system :func:`unwritten` finds, by what it finds."""
    found: dict[str, Counter[str]] = {}
    for entry in entries:
        kind = unwritten(entry)
        if kind is not None:
            found.setdefault(str(entry.get("system")), Counter())[kind] += 1
    return found
