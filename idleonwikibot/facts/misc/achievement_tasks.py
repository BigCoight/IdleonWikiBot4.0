"""How each world's achievement task counts: ``TaskProgress(Math.floor(t / N), task, "add", 1)``.

Opening the task board counts the completed achievements again: for each of
the first ``M`` achievements (``M > e``), one completed (``-1 == AchieveReg[t]``)
and not a filler row (``"FILLERZZZ_ACH" != RegAchieves[t][0]``) adds 1 to task
``task`` of world ``Math.floor(t / N)``: achievements come in blocks of ``N``,
one block per world.
"""

from __future__ import annotations

import re

from tree_sitter import Node

from idleonwikibot.core.extract.code_literals import literal, matches, text_of, unwrapped
from idleonwikibot.core.extract.facts import WHOLE_FILE, Fact, FactNotFound, Record
from idleonwikibot.models.base import Model

#: A call adding to a task's count, its world computed.
PATTERN = """(call_expression
  function: (member_expression property: (property_identifier) @name)
  arguments: (arguments . (call_expression) @world . (number) @task . (string) @how)) @call"""

#: The world: the achievement's place divided by the block size.
WORLD = re.compile(r"^Math\.floor\((\w+)\s*/\s*(\d+)\)$")
#: The test leaving a filler row out.
SKIPPED = re.compile(r'^"(\w+)"\s*!=\s*a\.engine\.getGameAttribute\("CustomLists"\)\.h\.RegAchieves\[\w+\]\[0\]$')
#: The test counting a completed achievement only.
COMPLETED = re.compile(r'^-1\s*==\s*a\.engine\.getGameAttribute\("AchieveReg"\)\[\w+\]$')
#: The loop's bound: the achievements it reads.
BOUND = re.compile(r"^(\d+)\s*>\s*\w+$")


def read_achievement_tasks(root: Node, source: bytes) -> Record:
    """The task, the block size, the achievements read and the filler name.

    Raises:
        FactNotFound: If the count is not found once, or lacks its tests or its loop.
    """
    found: list[Record] = []
    for one in matches(root, PATTERN):
        if text_of(one["name"], source) != "_customBlock_TaskProgress" or literal(one["how"], source) != "add":
            continue
        world = WORLD.match(text_of(one["world"], source))
        if world is None:
            continue
        tests = _tests(one["call"], source)
        skipped = next((m.group(1) for t in tests if (m := SKIPPED.match(t))), None)
        if skipped is None or not any(COMPLETED.match(t) for t in tests):
            continue
        bound = _bound(one["call"], source)
        found.append({"task": int(literal(one["task"], source)), "per_world": int(world.group(2)),
                      "counted": bound, "skipped": skipped})
    if len(found) != 1:
        raise FactNotFound(f"the achievement count is in {len(found)} places, not one")
    return found[0]


def _tests(node: Node, source: bytes) -> list[str]:
    """The tests an ``&&`` chain puts before a node, each on its own."""
    out: list[str] = []
    child, parent = node, node.parent
    while parent is not None and parent.type in ("binary_expression", "parenthesized_expression"):
        if parent.type == "binary_expression" and text_of(_field(parent, "operator"), source) == "&&" \
                and parent.child_by_field_name("right") == child:
            out += _conjoined(unwrapped(_field(parent, "left")), source)
        child, parent = parent, parent.parent
    return out


def _conjoined(node: Node, source: bytes) -> list[str]:
    if node.type == "binary_expression" and text_of(_field(node, "operator"), source) == "&&":
        return _conjoined(unwrapped(_field(node, "left")), source) + _conjoined(unwrapped(_field(node, "right")), source)
    return [text_of(node, source)]


def _bound(node: Node, source: bytes) -> int:
    """The bound of the nearest ``for`` loop around the node: ``M > e``."""
    loop = node.parent
    while loop is not None and loop.type != "for_statement":
        loop = loop.parent
    if loop is None:
        raise FactNotFound("the achievement count is in no loop")
    condition = loop.child_by_field_name("condition")
    said = text_of(unwrapped(condition), source).rstrip(";").strip() if condition is not None else ""
    bound = BOUND.match(said)
    if bound is None:
        raise FactNotFound(f"the achievement loop's bound is not a number: `{said[:60]}`")
    return int(bound.group(1))


def _field(node: Node, name: str) -> Node:
    found = node.child_by_field_name(name)
    if found is None:
        raise FactNotFound(f"`{node.type}` has no {name}")
    return found


class AchievementTasksRecord(Model):
    """The ``achievement_tasks`` record."""

    #: The task's place in each world's list.
    task: int
    #: The achievements in one world's block.
    per_world: int
    #: The achievements the count reads, from the first.
    counted: int
    #: The name of a filler row, which is never counted.
    skipped: str


#: How each world's achievement task counts.
ACHIEVEMENT_TASKS = Fact(
    name="achievement_tasks",
    at=WHOLE_FILE,
    about="how each world's achievement task counts its world's completed achievements",
    read=read_achievement_tasks,
    gives=AchievementTasksRecord,
)
