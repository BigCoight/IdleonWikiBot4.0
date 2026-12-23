"""The spawns shape: what a score must pass to spawn each chest, read from the
comparisons that spawn them.

Each comparison ``score > needed`` whose branch creates one ``"Chest?"`` is one
chest kind, inside a loop counted ``N > counter``; ``needed`` is a base score
from a list, read at the screen's number, times a power of the counter. The
record keeps the comparison as written and names the screen's number and the
counter by the names a caller binds (:func:`core.logic.term_names.term_name`).
"""

from __future__ import annotations

from dataclasses import dataclass

from tree_sitter import Node

from idleonwikibot.core.extract.code_literals import (
    holds_token,
    matches,
    text_of,
    unwrapped,
)
from idleonwikibot.core.extract.evaluate_values import parse_number
from idleonwikibot.core.extract.facts import FactNotFound, Record
from idleonwikibot.core.extract.game_values import Json
from idleonwikibot.core.logic.term_names import term_name


@dataclass(frozen=True, eq=False)
class ScoreSpawns:
    """``{"chests": [{"chest", "count", "expression", "colosseum", "counter"}]}``
    for every chest spawned by comparing ``score`` with a base from ``info``.
    Compared and hashed as itself.

    Raises:
        FactNotFound: If a chest kind is compared more than once, or a
            comparison is not in a counted loop.
    """

    score: str
    info: str

    def __call__(self, node: Node, source: bytes) -> Record:
        return _read(node, source, self.score, self.info)


def _read(root: Node, source: bytes, score: str, info: str) -> Record:
    """The chests, by kind."""
    found: dict[str, dict[str, Json]] = {}
    for one in matches(
        root,
        '((binary_expression left: (_) @score operator: ">" right: (_) @needed) @compared)',
    ):
        if not holds_token(one["needed"], source, info) or score not in text_of(one["score"], source):
            continue
        chest = _chest(one["compared"], source)
        if chest is None:
            continue
        if chest in found:
            raise FactNotFound(f"{chest} is compared with the score twice")
        found[chest] = {
            "chest": chest,
            "count": _count(one["compared"], source),
            "expression": text_of(one["needed"], source),
            **_terms(one["needed"], source, info),
        }
    if not found:
        raise FactNotFound("no chest is spawned against the colosseum's score")
    chests: list[Json] = [found[key] for key in sorted(found)]
    return {"chests": chests}


def _chest_kind(said: str) -> bool:
    """Whether a string, quotes and all, is a chest kind: ``"ChestA"``."""
    return len(said) == 8 and said[1:6] == "Chest" and "A" <= said[6] <= "Z"


def _chest(compared: Node, source: bytes) -> str | None:
    """The chest kind the comparison spawns: the ``"Chest?"`` its branch creates."""
    node = compared.parent
    while node is not None and node.type not in {"binary_expression", "if_statement"}:
        node = node.parent
    if node is None:
        return None
    named = {
        text_of(one["kind"], source).strip('"')
        for one in matches(node, "((string) @kind)")
        if _chest_kind(text_of(one["kind"], source))
    }
    return named.pop() if len(named) == 1 else None


def _count(compared: Node, source: bytes) -> int:
    """How many times the loop around the comparison runs: ``N > counter``."""
    node = compared.parent
    while node is not None and node.type != "for_statement":
        node = node.parent
    condition = node.child_by_field_name("condition") if node is not None else None
    if condition is None:
        raise FactNotFound(f"`{text_of(compared, source)[:60]}` is not in a counted loop")
    for one in matches(condition, '(binary_expression left: (number) @most operator: ">")'):
        return int(parse_number(text_of(one["most"], source)))
    raise FactNotFound(f"the loop `{text_of(condition, source)}` is not counted")


def _terms(needed: Node, source: bytes, info: str) -> dict[str, str]:
    """The colosseum's number and the counter, by the names a caller binds."""
    numbers = [
        term_name(unwrapped(number))
        for one in matches(needed, "(subscript_expression object: (_) @list index: (_) @at)")
        if text_of(one["list"], source).endswith(info)
        for number in [_converted(one["at"], source)]
        if number is not None
    ]
    powers = [
        unwrapped(one["base"])
        for one in matches(
            needed,
            "(call_expression function: (member_expression object: (identifier) @math"
            ' property: (property_identifier) @pow) arguments: (arguments (_) @base (_))'
            ' (#eq? @math "Math") (#eq? @pow "pow"))',
        )
    ]
    if len(set(numbers)) != 1 or numbers[0] is None or len(powers) != 1:
        raise FactNotFound(f"`{text_of(needed, source)[:80]}` is not a base score times a power")
    base = powers[0]
    counter = base.child_by_field_name("left") if base.type == "binary_expression" else base
    name = term_name(unwrapped(counter)) if counter is not None else None
    if name is None:
        raise FactNotFound(f"`{text_of(base, source)}` counts no term")
    return {"colosseum": numbers[0], "counter": name}


def _converted(index: Node, source: bytes) -> Node | None:
    """``X`` of ``Math.round(c.asNumber(X) - 1)``: the first converted argument."""
    for one in matches(
        index,
        "(call_expression function: (member_expression property: (property_identifier) @m)"
        ' arguments: (arguments (_) @value) (#eq? @m "asNumber"))',
    ):
        return one["value"]
    return None
