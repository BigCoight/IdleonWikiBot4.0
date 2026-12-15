"""A row's field by path, and a pattern filled from a row: how an override names a row's field.

An override says which field holds a row's name, curve or picture, never the value:
``{displayName}``, ``bonuses[].lvl1``, ``{cauldron}Bubble{index+1}.png``. The bonus
repositories and the picture index read their rows here, as the export writes them.
"""

from __future__ import annotations

from collections.abc import Mapping

from idleonwikibot.core.extract.game_values import Json
from idleonwikibot.models._core.types import spaced

#: The game's blank in a text column: nothing is written there.
BLANK = "_"


def field_at(row: Json, path: str, slot: int | None = None) -> Json:
    """The value at ``path`` in an exported row; ``[]`` takes the slot's entry,
    ``[n]`` entry ``n`` (a building's ``bonusIncrement[0]``)."""
    value = row
    for part in path.split("."):
        name, _, index = part.partition("[")
        if not isinstance(value, dict) or name not in value:
            return None
        value = value[name]
        if index:
            at = slot if index == "]" else int(index.rstrip("]"))
            if not isinstance(value, list) or at is None or at >= len(value):
                return None
            value = value[at]
    return value



def number_at(row: Json, path: str) -> float | None:
    """The number at ``path`` in an exported row (:func:`field_at`); None where it holds no number."""
    value = field_at(row, path)
    return value if isinstance(value, int | float) and not isinstance(value, bool) else None


#: The game's abbreviations, which a name keeps in capitals: ``VALUE_GMO`` is "Value GMO".
ABBREVIATIONS = frozenset({"AFK", "DNA", "EXP", "GMO", "HP", "MP", "OG", "XP"})


def cased(text: str, keep: frozenset[str] = frozenset()) -> str:
    """The game's capitals and underscores as the wiki writes a name; the words in ``keep``
    stay in capitals (a bonus's name keeps :data:`ABBREVIATIONS`, a file name none)."""
    return " ".join(word.capitalize() if word.isupper() and len(word) > 1 and word not in keep else word
                    for word in spaced(text).split())


def blanks(pattern: str, row: Mapping[str, Json], slot: int | None = None) -> list[str]:
    """The fields ``pattern`` names that the row leaves without a value: a name
    filled without them is not the row's name."""
    names = [part.partition("}")[0].removesuffix("+1") for part in pattern.split("{")[1:]]
    return [name for name in names if not name.startswith("#") and not filled(f"{{{name}}}", row, 0, slot)]


def filled(pattern: str, row: Mapping[str, Json], place: int, slot: int | None = None,
           words: Mapping[str, Mapping[str, str]] | None = None) -> str:
    """``pattern`` with ``{field}`` from the row (``[]`` the slot's entry; a
    ``words`` mapping applied; ``+1`` its number plus one), ``{#i}``/``{#n}``
    its place, and ``{#a}`` the amount's mark."""
    held: Json = dict(row)

    def fill(part: str) -> str:
        field, _, rest = part.partition("}")
        if field == "#i":
            return str(place) + rest
        if field == "#n":
            return str(place + 1) + rest
        if field == "#a":
            return "{" + rest
        name = field.removesuffix("+1")
        plus = name != field
        value = field_at(held, name, slot)
        if value is None or value == BLANK:
            return rest
        if plus and isinstance(value, (int, float, str)):
            return str(int(float(value)) + 1) + rest
        return (words or {}).get(name, {}).get(str(value), str(value)) + rest

    pieces = pattern.split("{")
    return pieces[0] + "".join(fill(one) for one in pieces[1:])
