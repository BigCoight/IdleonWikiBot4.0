"""The Gallery's slot grades and nametag bonuses, read from ``_customBlock_Gallery``.

**Slot grades**, branch ``"InitializeTrophyBonuses"``: every slot's multiplier
starts at a default (``GalleryDN2 = .3``); from a first podium slot
(``48 <= slot``) it is the value of the first podium level that covers the slot
-- ``PodiumsOwned_Lv4 > slot - 48 ? 2.5 : PodiumsOwned_Lv3 > ... ? 2 : ...`` --
and the chain's last value where none does.

**Nametag bonuses**, branch ``"InitializeNametagBonuses"``: a literal list,
``"1,1.6,2,2.3,2.5"``, indexed by ``min(4, count - 1)`` for a nametag deposited
``count`` times.
"""

from __future__ import annotations

from typing import Any

from tree_sitter import Node

from idleonwikibot.core.extract.code_literals import (
    holds_token,
    literal,
    matches,
    text_of,
    unwrapped,
    written,
)
from idleonwikibot.core.extract.evaluate_values import parse_number
from idleonwikibot.core.extract.facts import Block, Fact, FactNotFound, Record
from idleonwikibot.core.extract.rule_expressions import branch_node
from idleonwikibot.models._core.base import Model

#: What a podium level's test calls.
PODIUM = "PodiumsOwned_Lv"


def read_gallery_bonuses(body: Node, source: bytes) -> Record:
    """``{"default", "first_podium_slot", "podiums": [{"level", "multiplier"}], "otherwise", "nametags"}``.

    Raises:
        FactNotFound: If either branch is not the shape above.
    """
    trophies = branch_node(body, source, "InitializeTrophyBonuses")
    defaults = {
        float(parse_number(text_of(one["value"], source)))
        for one in matches(
            trophies,
            "((assignment_expression left: (member_expression property: (property_identifier) @field)"
            ' right: (number) @value) (#eq? @field "GalleryDN2"))',
        )
    }
    chain, first = _podium_chain(trophies, source)
    podiums, otherwise = _steps(chain, source)
    defaults -= {one["multiplier"] for one in podiums} | {otherwise}
    if len(defaults) != 1:
        raise FactNotFound(f"a slot's default grade is {sorted(defaults)}, not one value")
    nametags = branch_node(body, source, "InitializeNametagBonuses")
    lists = _nametag_list(nametags, source)
    return {
        "default": defaults.pop(),
        "first_podium_slot": first,
        "podiums": podiums,
        "otherwise": otherwise,
        "nametags": [float(one) for one in lists.split(",")],
    }


def _nametag_list(node: Node, source: bytes) -> str:
    """The ``GalleryDT`` list set last before it is split by a nametag's count.

    The branch sets ``GalleryDT`` to other lists too (the stats a nametag
    raises); the multipliers are the one indexed by ``Spelunk[17]``, the counts.
    """
    splits = [
        one["read"].start_byte
        for one in matches(
            node,
            "((subscript_expression object: (_) @split index: (_) @index) @read)",
        )
        if written(one["split"], source, ("GalleryDT",), ("split",))
        and written(one["index"], source, ("Spelunk", '"', ")", "[", "17"))
    ]
    if len(splits) != 1:
        raise FactNotFound(f"the nametag list is split by the count {len(splits)} times, not once")
    sets = [
        (one["list"].start_byte, str(literal(one["list"], source)))
        for one in matches(
            node,
            "((assignment_expression left: (member_expression property: (property_identifier) @field)"
            ' right: (string) @list) (#eq? @field "GalleryDT"))',
        )
        if one["list"].start_byte < splits[0]
    ]
    if not sets:
        raise FactNotFound("the nametag list is split before it is set")
    return max(sets)[1]


def _podium_chain(node: Node, source: bytes) -> tuple[Node, int]:
    """The podium chain, and the ``n`` of the ``n <= slot`` guarding it."""
    found = [
        (one["chain"], int(parse_number(text_of(one["first"], source))))
        for one in matches(
            node,
            "((binary_expression left: (binary_expression left: (number) @first) right: (_) @chain))",
        )
        if holds_token(one["chain"], source, PODIUM)
    ]
    if len(found) != 1:
        raise FactNotFound(f"the podium chain is guarded {len(found)} times, not once")
    return unwrapped(found[0][0]), found[0][1]


def _podium_level(said: str) -> bool:
    """Whether a string names a podium level: ``PodiumsOwned_Lv`` and one digit."""
    return said.startswith(PODIUM) and len(said) == len(PODIUM) + 1 and said[-1].isdigit()


def _steps(chain: Node, source: bytes) -> tuple[list[dict[str, Any]], float]:
    steps = []
    node = chain
    while node.type == "ternary_expression":
        condition = node.child_by_field_name("condition")
        levels = [
            int(text_of(one["name"], source)[len(PODIUM) :])
            for one in matches(condition, "((string (string_fragment) @name))")
            if _podium_level(text_of(one["name"], source))
        ] if condition is not None else []
        then, rest = node.child_by_field_name("consequence"), node.child_by_field_name("alternative")
        if len(levels) != 1 or then is None or rest is None:
            raise FactNotFound("a podium arm does not test one podium level")
        steps.append({"level": levels[0], "multiplier": _assigned(then, source)})
        node = unwrapped(rest)
    return steps, _assigned(node, source)


def _assigned(node: Node, source: bytes) -> float:
    node = unwrapped(node)
    right = node.child_by_field_name("right") if node.type == "assignment_expression" else None
    if right is None or right.type != "number":
        raise FactNotFound(f"`{text_of(node, source)[:60]}` assigns no number")
    return float(parse_number(text_of(right, source)))


class Podium(Model):
    """One of ``GalleryBonusesRecord.podiums``."""

    level: int
    multiplier: float


class GalleryBonusesRecord(Model):
    """The ``gallery_bonuses`` record."""

    default: float
    first_podium_slot: int
    podiums: list[Podium]
    otherwise: float
    nametags: list[float]


GALLERY_BONUSES = Fact(
    name="gallery_bonuses",
    at=Block("Gallery"),
    about="the Gallery's slot grades by podium, and its nametag multipliers by count",
    read=read_gallery_bonuses,
    gives=GalleryBonusesRecord,
)
