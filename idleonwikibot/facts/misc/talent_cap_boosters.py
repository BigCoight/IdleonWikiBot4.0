"""The talents that raise another talent's highest level: ``SkillLevelsMAX[t] = 100 + ...``.

The game sets a raised cap in code, one assignment per talent::

    SkillLevelsMAX[10] = 100 + (GetTalentNumber(1, 81) + (GetTalentNumber(2, 143) + getbonus2(1, 51, -1)))
    SkillLevelsMAX[87] = Math.max(100 + Math.min(GetTalentNumber(1, 114), CauldronInfo[0][1]), SkillLevelsMAX[87])

so this reads each: the base and, term by term, the talent that adds and
which of its bonuses (``GetTalentNumber(k, n)``: bonus ``k`` of talent ``n``;
``getbonus2(k, n, -1)``: the same, read across the account's characters;
``Math.min(GetTalentNumber(k, n), CauldronInfo[c][b])``: the same, up to the
level of bubble ``b`` of cauldron ``c``). The same assignment written in several
places is read once.
"""

from __future__ import annotations

import re

from tree_sitter import Node

from idleonwikibot.core.extract.code_literals import matches, text_of, unwrapped
from idleonwikibot.core.extract.facts import WHOLE_FILE, Fact, FactNotFound, Record
from idleonwikibot.models.base import Model

#: An assignment to a talent's highest level.
PATTERN = """(assignment_expression
  left: (subscript_expression object: (call_expression) @list index: (number) @talent)
  right: (_) @value) @set"""

TALENT = re.compile(r"^\w+\._customBlock_GetTalentNumber\((\d+),\s*(\d+)\)$")
ACCOUNT = re.compile(r"^\w+\._customBlock_getbonus2\((\d+),\s*(\d+),\s*-1\)$")
BUBBLE = re.compile(r"^Math\.min\(\w+\._customBlock_GetTalentNumber\((\d+),\s*(\d+)\),\s*"
                    r'\w+\.asNumber\(a\.engine\.getGameAttribute\("CauldronInfo"\)\[(\d+)\]\[(\d+)\]\)\)$')


def read_talent_cap_boosters(root: Node, source: bytes) -> Record:
    """Each raised talent: its base and each talent adding to it.

    Raises:
        FactNotFound: If no cap is raised, or a raised cap has a term of no known kind.
    """
    found: dict[str, Record] = {}
    for one in matches(root, PATTERN):
        if text_of(one["list"], source) != 'a.engine.getGameAttribute("SkillLevelsMAX")':
            continue
        value = unwrapped(one["value"])
        if "GetTalentNumber" not in text_of(value, source):
            continue
        talent = text_of(one["talent"], source)
        read = _cap(value, source)
        if talent in found and found[talent] != read:
            raise FactNotFound(f"talent {talent}'s cap is raised two different ways")
        found[talent] = read
    if not found:
        raise FactNotFound("no talent's cap is raised by another talent")
    return {"talents": found}


def _cap(value: Node, source: bytes) -> Record:
    """``100 + terms``, inside ``Math.max(..., <the cap as it was>)`` where the code keeps the higher."""
    if value.type == "call_expression" and text_of(_field(value, "function"), source) == "Math.max":
        value = unwrapped(_field(value, "arguments").named_children[0])
    if value.type != "binary_expression" or text_of(_field(value, "operator"), source) != "+":
        raise FactNotFound(f"a raised cap is not `base + terms`: `{text_of(value, source)[:80]}`")
    base = unwrapped(_field(value, "left"))
    if base.type != "number":
        raise FactNotFound(f"a raised cap's base is not a number: `{text_of(base, source)[:40]}`")
    boosters: list[dict[str, int | bool]] = []
    for term in _summed(_field(value, "right"), source):
        said = text_of(term, source)
        if (m := TALENT.match(said)) is not None:
            boosters.append({"talent": int(m.group(2)), "bonus": int(m.group(1))})
        elif (m := ACCOUNT.match(said)) is not None:
            boosters.append({"talent": int(m.group(2)), "bonus": int(m.group(1)), "account": True})
        elif (m := BUBBLE.match(said)) is not None:
            boosters.append({"talent": int(m.group(2)), "bonus": int(m.group(1)),
                             "cauldron": int(m.group(3)), "bubble": int(m.group(4))})
        else:
            raise FactNotFound(f"a raised cap's term is none of the known kinds: `{said[:80]}`")
    return {"base": int(text_of(base, source)), "boosters": boosters}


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


class TalentCapBoostersRecord(Model):
    """The ``talent_cap_boosters`` record: each raised talent by id."""

    talents: dict[str, dict[str, object]]


#: The talents that raise another talent's highest level.
TALENT_CAP_BOOSTERS = Fact(
    name="talent_cap_boosters",
    at=WHOLE_FILE,
    about="the talents that raise another talent's highest level",
    read=read_talent_cap_boosters,
    gives=TalentCapBoostersRecord,
)
