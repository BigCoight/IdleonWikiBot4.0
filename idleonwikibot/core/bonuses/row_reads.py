"""How a term's row is read from the row as its export writes it: the field paths ``bonus_terms.toml``
still names (``match``, ``text``, ``where``), and how a key is compared. A row whose model answers for
itself (`KeyedTerm`, `WordedTerm`) is read by its model instead; these leave as the models take over.
"""

from __future__ import annotations

import re
from collections.abc import Callable, Mapping, Sequence

from idleonwikibot.core.extract.game_values import JsonLike
from idleonwikibot.models._core.types import spaced

#: How a key is compared with the field it indexes. Numbers are compared as the
#: game writes them, so 10 and "10" are one key.
NUMBER = re.compile(r"^-?\d+(\.0+)?$")


def same_key(value: object) -> str:
    text = str(value)
    return str(int(float(text))) if NUMBER.match(text) else text


def dispatches(dispatch: str, args: Sequence[object]) -> bool:
    """Whether a term's leading arguments are ``dispatch``: one value per argument, joined with ``,``, each a
    choice joined with ``|``, compared as keys. ``"BasketUpgQTY,1|99"`` is ``FarmingStuffs("BasketUpgQTY", 99, i)``,
    the market's second page."""
    wanted = dispatch.split(",")
    return len(args) >= len(wanted) and all(
        same_key(arg) in {same_key(one) for one in choice.split("|")} for arg, choice in zip(args, wanted, strict=False))


def misc_text(value: object) -> str:
    """An item's misc stat as the game keys it: the text without its number.

    ``"10% Mining Efficincy"`` is ``"% MINING EFFICINCY"``, the key
    ``IDforETCbonus`` holds for bonus 10.
    """
    text = re.sub(r"^\s*[-+]?\d+(\.\d+)?", "", str(value))
    return " ".join(spaced(text).upper().split())


#: The comparisons a source may ask for, by name.
NORMALISE: dict[str, Callable[[object], str]] = {"same": same_key, "misc": misc_text}


def keeps(where: str, row: Mapping[str, JsonLike]) -> bool:
    """Whether ``row`` meets every condition of ``where``: ``path=a|b``, or
    ``path!=a|b`` for all but those, conditions joined with ``&``."""
    for condition in filter(None, (one.strip() for one in where.split("&"))):
        negate = "!=" in condition
        path, _, value = condition.partition("!=" if negate else "=")
        held = {same_key(one) for one, _ in values_at(row, path.strip())}
        if any(one.strip() in held for one in value.split("|")) == negate:
            return False
    return True


#: A repository's rows, ``key -> the row as its export writes it``.
Rows = Mapping[str, Mapping[str, JsonLike]]


def values_at(row: JsonLike, path: str) -> list[tuple[JsonLike, int | None]]:
    """The values at ``path`` in a row, each with its list index if it is in one. Paths joined with ``:`` are one
    value, theirs joined (``group:position`` is ``"2:5"``)."""
    if ":" in path:
        parts = [values_at(row, one) for one in path.split(":")]
        return [(":".join(same_key(found[0][0]) for found in parts), None)] if all(parts) else []
    if path == "":
        return [(row, None)]
    head, _, rest = path.partition(".")
    if head.endswith("[]"):
        items = row.get(head[:-2]) if isinstance(row, Mapping) else None
        if not isinstance(items, Sequence) or isinstance(items, str):
            return []
        found: list[tuple[JsonLike, int | None]] = []
        for index, item in enumerate(items):
            found.extend((value, index) for value, _ in values_at(item, rest))
        return found
    if not isinstance(row, Mapping) or head not in row:
        return []
    return values_at(row[head], rest)
