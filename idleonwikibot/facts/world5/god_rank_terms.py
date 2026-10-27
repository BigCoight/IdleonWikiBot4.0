"""Every bonus the game scales by Divinity's God Rank, from the rules that read it.

God Rank is ``Divinity[25] - 10``: the gods pleased past the tenth. A rule
reads it as ``max(0, Divinity[25] - N)``, the ranks past ``N - 10``, either
times a term or as the power of one::

    max(0, Divinity[25] - 10) * getbonus2(1, 507, -1)                 talent 507, per rank
    Ninja("EmporiumBonus", 33, 0) * max(0, Divinity[25] - 10) * 0.05  Jade Emporium 33, per rank
    pow(Thingies("CoralKidUpgBonus", 11, 0) / 100 + 1, max(0, Divinity[25] - 35))   per rank past 25

Each entry names the rule it is in (``block`` and ``key``, the ``if ("Max" ==
e)`` or ``"Max" == e ? ...`` of ``DamageDealed``), the term (``by``, canonical text, as the bonus flow
writes its terms), the ranks it starts past (``past``), its ``form``
(``times`` or ``power``), the number a ``times`` term is also scaled by
(``scale``), and the values of the rule's argument a branch sends elsewhere
first (``unless``: ``2 == t ? ... : <this>`` skips god 2). A screen's display
of a figure (an ``_event_``) is no rule and no entry.
"""

from __future__ import annotations

from typing import Any

from tree_sitter import Node

from idleonwikibot.core.extract.code_literals import text_of
from idleonwikibot.core.extract.facts import WHOLE_FILE, Fact, FactNotFound, Record
from idleonwikibot.facts.shapes.collect import Collect, Method
from idleonwikibot.facts.shapes.holes import Code, HoleType, Int, Number
from idleonwikibot.models._core.base import Model

#: The ranks past ``from - 10``, as a rule reads them.
RANK = "Math.max(0, Divinity[25] - $from)"
PATTERNS = (
    f"$by * {RANK} * $scale",
    f"$by * {RANK}",
    f"{RANK} * $by",
    f"Math.pow($by, {RANK})",
)
HOLES: dict[str, HoleType] = {"by": Code(), "from": Int(0, 10_000), "scale": Number(0, 10_000)}
#: The rank ``Divinity[25]`` holds at the first God Rank: ten gods pleased.
GODS = 10
#: A rule is a custom block: ``<behaviour>._customBlock_<block>``.
BLOCK = "._customBlock_"

TERMS = Collect(PATTERNS, holes=HOLES, by=Method(), least=0)


def _first_parameter(node: Node, source: bytes) -> str | None:
    """The name of the first parameter of the function holding ``node``: a rule's key."""
    at = node.parent
    while at is not None and at.type not in ("function_expression", "function_declaration", "arrow_function"):
        at = at.parent
    params = at.child_by_field_name("parameters") if at is not None else None
    first = params.named_children[0] if params is not None and params.named_children else None
    return text_of(first, source) if first is not None and first.type == "identifier" else None


def _key(node: Node, source: bytes) -> tuple[str | None, list[int]]:
    """The rule key ``node`` is under (``if ("Max" == e)``, ``0 == e ? ...``: a test of
    the block's first parameter), and the values of its other parameters a
    conditional or ``if`` on the way sends elsewhere (``2 == t ? a : node``)."""
    key: str | None = None
    unless: list[int] = []
    rule = _first_parameter(node, source)
    child, at = node, node.parent
    while at is not None and key is None:
        if at.type in ("ternary_expression", "if_statement"):
            test = at.child_by_field_name("condition")
            while test is not None and test.type == "parenthesized_expression" and test.named_children:
                test = test.named_children[0]
            operator = test.child_by_field_name("operator") if test is not None else None
            if test is not None and operator is not None and text_of(operator, source) == "==":
                sides = [one for one in (test.child_by_field_name("left"), test.child_by_field_name("right")) if one]
                named = next((text_of(one, source) for one in sides if one.type == "identifier"), None)
                value = next((text_of(one, source) for one in sides if one.type in ("string", "number")), None)
                inside = at.child_by_field_name("consequence")
                held = inside is not None and inside.start_byte <= child.start_byte and child.end_byte <= inside.end_byte
                if named is not None and value is not None:
                    if named == rule and held:
                        key = value.strip("\"'")
                    elif named != rule and not held and value[:1].isdigit():
                        unless.append(int(float(value)))
        child, at = at, at.parent
    return key, sorted(unless)


def read_god_rank_terms(root: Node, source: bytes) -> Record:
    """``{"terms": [{"block", "key", "by", "past", "form", "scale", "unless"}]}``.

    Raises:
        FactNotFound: If no rule reads God Rank.
    """
    seen: set[tuple[Any, ...]] = set()
    terms: list[dict[str, Any]] = []
    for entry in TERMS.entries(root, source):
        group = entry.group or ""
        if BLOCK not in group:
            continue
        values = entry.found.values
        node = root.descendant_for_byte_range(entry.found.node.start, entry.found.node.end)
        key, unless = _key(node, source) if node is not None else (None, [])
        power = "scale" not in values and str(values["by"]).endswith("/ 100 + 1") and \
            source[entry.found.node.start:entry.found.node.end].lstrip().startswith(b"Math.pow")
        one = {
            "block": group.split(BLOCK, 1)[1], "key": key, "by": str(values["by"]),
            "past": int(values["from"]) - GODS, "form": "power" if power else "times",
            "scale": float(values.get("scale", 1)), "unless": unless,
        }
        mark = (one["block"], one["key"], one["by"], one["past"], one["form"], one["scale"], tuple(unless))
        if mark not in seen:
            seen.add(mark)
            terms.append(one)
    if not terms:
        raise FactNotFound("no rule reads God Rank (max(0, Divinity[25] - N))")
    return {"terms": terms}


class GodRankTerm(Model):
    """One bonus a rule scales by God Rank."""

    block: str
    key: str | None = None
    by: str
    past: int
    form: str
    scale: float = 1
    unless: list[int] = []

    class Meta:
        #: The code block, its rule key and the term's expression are the
        #: game's code, not what a player reads; the rank it starts past and
        #: how it scales are.
        hide = ("key", "block", "by")


class GodRankTermsRecord(Model):
    """The ``god_rank_terms`` record."""

    terms: list[GodRankTerm]


GOD_RANK_TERMS = Fact(
    name="god_rank_terms",
    at=WHOLE_FILE,
    about="every bonus a rule scales by Divinity's God Rank, with its rule and term",
    read=read_god_rank_terms,
    gives=GodRankTermsRecord,
)
