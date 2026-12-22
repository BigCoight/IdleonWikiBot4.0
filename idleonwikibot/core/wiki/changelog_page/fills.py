"""A changed row's game text with its marks filled from the row's own curves.

``{`` is the value and ``}`` the multiplier the value makes, or the second curve's value where the row has two
(a talent); both are written in the per-level notation (``{2 per level}``). A row holding a curve for each of its
marks fills each from its own. A ``{`` right before a number is the plus sign the game's font draws there. A mark
the row cannot fill reads ``x``.
"""

from __future__ import annotations

import re
from collections.abc import Iterator

from idleonwikibot.core.extract.game_values import Json, is_entry
from idleonwikibot.core.wiki import curves

#: Fields a row holds its bonus a level in, where it holds no curve.
PER_LEVEL = ("bonusPerLevel", "perLevel")
#: The curves of a row whose text has two, and the curves of a row by the mark each fills.
FIRST, SECOND, BY_MARK = "bonusCurve", "secondCurve", "markCurves"
#: A plus sign as the game writes it: a mark right before a number.
PLUS = re.compile(r"[{}](?=\d)")


def _held(row: dict[str, Json]) -> Iterator[dict[str, Json]]:
    """The row and each object it holds: a curve is on the row, or on the part of it that is a bonus."""
    yield row
    yield from (value for value in row.values() if isinstance(value, dict))


def _built(value: Json) -> curves.PerLevel | None:
    return curves.PerLevel.from_entry(value) if isinstance(value, dict) and value.get("kind") in curves.CURVES else None


def curve_of(row: Json) -> curves.PerLevel | None:
    """The row's one bonus curve, or ``None`` where it has none or several.

    A row with no curve but a bonus a level (``bonusPerLevel``) has the curve that adds it.
    """
    if not isinstance(row, dict):
        return None
    found: list[Json] = []
    for part in _held(row):
        found += [value for value in part.values() if _built(value) is not None and value not in found]
    if not found:
        per = next((value for one in PER_LEVEL if isinstance(value := row.get(one), int | float)), None)
        return None if not isinstance(per, int | float) or isinstance(per, bool) else curves.curve("add", per=per)
    return _built(found[0]) if len(found) == 1 else None


def _marks(row: dict[str, Json]) -> dict[str, str] | None:
    """What each mark of the row's texts reads, or ``None`` where the row says nothing of them."""
    by_mark = row.get(BY_MARK)
    if isinstance(by_mark, dict) and by_mark:
        return {mark: curves.curve_text(one) for mark, value in by_mark.items() if (one := _built(value)) is not None}
    for part in _held(row):
        first, second = _built(part.get(FIRST)), _built(part.get(SECOND))
        if first is not None and second is not None:
            return {"{": curves.curve_text(first), "}": curves.curve_text(second)}
    one = curve_of(row)
    return None if one is None else {"{": curves.curve_text(one), "}": curves.curve_text(one, "multi")}


def marked(text: str) -> bool:
    """Whether a text has a mark to fill, wiki templates and plus signs aside."""
    return "{{" not in text and any(char in PLUS.sub("+", text) for char in "{}")


def filled(text: str, row: Json) -> str:
    """A game text with every mark filled from the row; one with none is as it was."""
    if "{" not in text and "}" not in text or "{{" in text:
        return text
    text = PLUS.sub("+", text)
    if not marked(text) or text.startswith(("{", "[")) and text.endswith(("}", "]")):
        return text
    try:
        said = _marks(row) if is_entry(row) else None
    except (KeyError, ValueError):
        said = None
    return "".join((said or {}).get(char, "x" if char in "{}" else char) for char in text)


def entry_of(row: Json, name: str) -> Json:
    """The entry of one of the row's lists that ``name`` heads (a tab's talent), or the row: a list entry's
    texts are filled from its own curves."""
    for value in row.values() if isinstance(row, dict) else ():
        for one in value if isinstance(value, list) else ():
            if isinstance(one, dict) and name in (one.get("name"), one.get("displayName")):
                return one
    return row
