"""The Talent Book Library's highest book level: its base and what adds to it.

``"maxBookLv" == e ? Math.round(125 + Sailing("ArtifactBonus", 21, 0) + Summoning("WinBonus", 19, 0)
+ 10 * Math.min(Atoms[7], 1) + (Math.min(5, Math.max(0, 5 * AchieveStatus(145))) + SaltLick(4)
+ TaskShopDesc[2][2][11] * Tasks[2][2][2])) : ...`` -- a sum, read term by term:

- a number: the base;
- ``Sailing("ArtifactBonus", n, 0)``: sailing artifact ``n``'s main bonus;
- ``Summoning("WinBonus", n, 0)``: summoning win bonus ``n``, which grows with wins;
- ``k * Math.min(Atoms[n], 1)``: ``k`` once atom ``n`` has a level;
- ``Math.min(m, Math.max(0, k * AchieveStatus(n)))``: up to ``m`` for achievement ``n``;
- ``SaltLick(n)``: Salt Lick upgrade ``n``'s bonus;
- ``TaskShopDesc[s][r][11] * Tasks[2][s][r]``: merit row ``r`` of shop ``s``, its amount per level times its level.
"""

from __future__ import annotations

import re

from tree_sitter import Node

from idleonwikibot.core.extract.code_literals import strings_equal_to, text_of, unwrapped
from idleonwikibot.core.extract.facts import WHOLE_FILE, Fact, FactNotFound, Record
from idleonwikibot.models.base import Model

#: The branch that gives the highest book level.
BRANCH = "maxBookLv"

TERMS: tuple[tuple[str, re.Pattern[str]], ...] = (
    ("base", re.compile(r"^(\d+)$")),
    ("artifact", re.compile(r'^\w+\._customBlock_Sailing\("ArtifactBonus",\s*(\d+),\s*0\)$')),
    ("win_bonus", re.compile(r'^\w+\._customBlock_Summoning\("WinBonus",\s*(\d+),\s*0\)$')),
    ("atom", re.compile(r'^(\d+)\s*\*\s*Math\.min\(c\.asNumber\(a\.engine\.getGameAttribute\("Atoms"\)\[(\d+)\]\),\s*1\)$')),
    ("achievement", re.compile(r"^Math\.min\((\d+),\s*Math\.max\(0,\s*(\d+)\s*\*\s*\w+\._customBlock_AchieveStatus\((\d+)\)\)\)$")),
    ("salt_lick", re.compile(r"^\w+\._customBlock_SaltLick\((\d+)\)$")),
    ("merit", re.compile(r'^c\.asNumber\(a\.engine\.getGameAttribute\("CustomLists"\)\.h\.TaskShopDesc\[(\d+)\]\[(\d+)\]\[11\]\)'
                         r'\s*\*\s*c\.asNumber\(a\.engine\.getGameAttribute\("Tasks"\)\[2\]\[\d+\]\[\d+\]\)$')),
)


def read_library_book_max(root: Node, source: bytes) -> Record:
    """The base, and each term with what it reads.

    Raises:
        FactNotFound: If the branch is not found once, or a term is none of the known kinds.
    """
    found = [one for one in strings_equal_to(root, BRANCH)
             if one.parent is not None and one.parent.type == "binary_expression"
             and one.parent.parent is not None and one.parent.parent.type == "ternary_expression"]
    if len(found) != 1:
        raise FactNotFound(f'`"{BRANCH}" == e ? ...` is in {len(found)} places, not one')
    test = found[0].parent
    branch = test.parent if test is not None else None
    if branch is None:
        raise FactNotFound(f"the {BRANCH} test is in no conditional")
    value = unwrapped(_field(branch, "consequence"))
    if value.type == "call_expression" and text_of(_field(value, "function"), source) == "Math.round":
        value = unwrapped(_field(value, "arguments").named_children[0])
    base: int | None = None
    terms: list[dict[str, int | str]] = []
    for term in _summed(value, source):
        said = text_of(term, source)
        kind, groups = next(((name, m.groups()) for name, pattern in TERMS if (m := pattern.match(said))), (None, ()))
        if kind is None:
            raise FactNotFound(f"a term of {BRANCH} is none of the known kinds: `{said[:100]}`")
        numbers = [int(one) for one in groups]
        if kind == "base":
            base = numbers[0]
        elif kind == "atom":
            terms.append({"kind": kind, "levels": numbers[0], "index": numbers[1]})
        elif kind == "achievement":
            terms.append({"kind": kind, "levels": numbers[0], "index": numbers[2]})
        elif kind == "merit":
            terms.append({"kind": kind, "shop": numbers[0], "row": numbers[1]})
        else:
            terms.append({"kind": kind, "index": numbers[0]})
    if base is None:
        raise FactNotFound(f"{BRANCH} has no base")
    return {"base": base, "terms": terms}


def _summed(node: Node, source: bytes) -> list[Node]:
    node = unwrapped(node)
    if node.type == "binary_expression" and text_of(_field(node, "operator"), source) == "+":
        return _summed(_field(node, "left"), source) + _summed(_field(node, "right"), source)
    return [node]


def _field(node: Node, name: str) -> Node:
    found = node.child_by_field_name(name)
    if found is None:
        raise FactNotFound(f"`{node.type}` has no {name}")
    return found


class LibraryBookMaxRecord(Model):
    """The ``library_book_max`` record: the base and each term."""

    base: int
    terms: list[dict[str, int | str]]


#: The Talent Book Library's highest book level.
LIBRARY_BOOK_MAX = Fact(
    name="library_book_max",
    at=WHOLE_FILE,
    about="the Talent Book Library's highest book level: its base and what adds to it",
    read=read_library_book_max,
    gives=LibraryBookMaxRecord,
)
