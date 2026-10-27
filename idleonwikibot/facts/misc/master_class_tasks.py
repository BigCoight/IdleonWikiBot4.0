"""Masterius's tasks: what the Inner Voice asks of each class that has a Master Class.

``_customEvent_ClassAdvanceMasteryz`` tests the character's class and has the
Inner Voice say that class's task::

    10 == CharacterClass ? runLater(..., DialogueETC("Inner_Voice", "BOUT_TIME_...")) :
    25 == CharacterClass ? ... : DialogueETC("Inner_Voice", "... Only_Blood_Berserkers, ...")

A task is the class number the arm tests and the line the arm says; the last
arm, for every other class, is kept with no class.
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
)
from idleonwikibot.core.extract.evaluate_values import parse_number
from idleonwikibot.core.extract.facts import WHOLE_FILE, Fact, FactNotFound, Record
from idleonwikibot.models._core.base import Model

#: The event that says the tasks.
EVENT = "_customEvent_ClassAdvanceMasteryz"

#: Who says them.
SPEAKER = "Inner_Voice"


def read_master_class_tasks(root: Node, source: bytes) -> Record:
    """``{"tasks": [{"class_id", "line"}, ...]}``, the other classes' line last with ``class_id`` None.

    Raises:
        FactNotFound: If the event is not found once, or an arm says no line.
    """
    events = [
        one["body"]
        for one in matches(
            root,
            "((pair key: (property_identifier) @name value: (function_expression body: (_) @body))"
            f' (#eq? @name "{EVENT}"))',
        )
    ]
    if len(events) != 1:
        raise FactNotFound(f"{EVENT} is defined {len(events)} times, not once")
    chains = [
        one["chain"]
        for one in matches(
            events[0],
            "((ternary_expression condition: (binary_expression left: (number) right: (_) @reads)) @chain)",
        )
        if holds_token(one["reads"], source, "CharacterClass")
    ]
    outer = [
        one
        for one in chains
        if not any(other != one and other.start_byte <= one.start_byte < other.end_byte for other in chains)
    ]
    if len(outer) != 1:
        raise FactNotFound(f"{EVENT} tests the class in {len(outer)} chains, not one")
    tasks: list[dict[str, Any]] = []
    node = outer[0]
    while node.type == "ternary_expression":
        condition = node.child_by_field_name("condition")
        left = condition.child_by_field_name("left") if condition is not None else None
        then, rest = node.child_by_field_name("consequence"), node.child_by_field_name("alternative")
        if left is None or then is None or rest is None:
            raise FactNotFound(f"an arm of {EVENT} is not `class == ... ? ... : ...`")
        tasks.append({"class_id": int(parse_number(text_of(left, source))), "line": _line(then, source)})
        node = unwrapped(rest)
    tasks.append({"class_id": None, "line": _line(node, source)})
    return {"tasks": tasks}


def _line(node: Node, source: bytes) -> str:
    lines = [
        str(literal(one["line"], source))
        for one in matches(
            node,
            "((call_expression function: (member_expression property: (property_identifier) @name)"
            " arguments: (arguments . (string (string_fragment) @speaker) . (string) @line))"
            f' (#eq? @name "_customBlock_DialogueETC") (#eq? @speaker "{SPEAKER}"))',
        )
    ]
    if len(lines) != 1:
        raise FactNotFound(f"an arm of {EVENT} says {len(lines)} lines, not one")
    return lines[0]


class Task(Model):
    """One of ``MasterClassTasksRecord.tasks``."""

    class_id: int | None
    line: str


class MasterClassTasksRecord(Model):
    """The ``master_class_tasks`` record."""

    tasks: list[Task]


MASTER_CLASS_TASKS = Fact(
    name="master_class_tasks",
    at=WHOLE_FILE,
    about="the task the Inner Voice sets each class with a Master Class",
    read=read_master_class_tasks,
    gives=MasterClassTasksRecord,
)
