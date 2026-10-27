"""Which Weekly Battles tasks count digits, from the task-progress block.

``WeeklyBoss("BossTask", 0)`` picks the week's task, and the block returns its
progress. A "Digits of" task returns the digits of a count::

    if (17 == WeeklyBoss("BossTask", 0)) { ...; return Math.ceil(getLOG(kills)) }
    ... 19 == WeeklyBoss("BossTask", 0) ? Math.ceil(getLOG(kills)) : ...

and ``getLOG`` is ``Math.log(Math.max(e, 1)) / 2.30259``, read from its own
definition (no string sits in it for a shape to anchor on).
"""

from __future__ import annotations

from typing import Any

from idleonwikibot.core.extract.facts import WHOLE_FILE, Fact, OneRow, Record
from idleonwikibot.facts.shapes.anchors import Literal
from idleonwikibot.facts.shapes.holes import Int, Number
from idleonwikibot.facts.shapes.join import InBlock, Join
from idleonwikibot.facts.shapes.pieces import Each, Pieces
from idleonwikibot.models.world_2.weekly_battles.weekly_digit_tasks import (
    WeeklyDigitTasks,
)
from idleonwikibot.repos._core.places import Place

TASKS = Pieces(
    anchor=Literal("BossTask"),
    pieces=(
        Each('if ($first == WeeklyBoss("BossTask", 0)) { return ceil(getLOG($_)) }', least=0),
        Each('$task == WeeklyBoss("BossTask", 0) ? ceil(getLOG($_)) : $_'),
    ),
    holes={"first": Int(0, 200), "task": Int(0, 200)},
)
#: ``getLOG``: ``Math.log(Math.max(e, 1)) / divisor``.
GET_LOG = InBlock("getLOG", Pieces(("log(max($_, 1)) / $divisor",), holes={"divisor": Number(1, 10)}))


def _record(parts: dict[str, Any]) -> Record:
    """The digit tasks by their place in ``WeeklyTASK``, and ``getLOG``'s divisor."""
    tasks = parts["tasks"]
    return {"tasks": sorted({*tasks["first"], *tasks["task"]}), "log_divisor": parts["log"]["divisor"]}


WEEKLY_DIGIT_TASKS = Fact(
    name="weekly_digit_tasks",
    at=WHOLE_FILE,
    about="which Weekly Battles tasks count digits, and getLOG's divisor",
    read=Join({"tasks": TASKS, "log": GET_LOG}, record=_record),
    gives=WeeklyDigitTasks,
    publish=OneRow("digit_tasks", place=Place("Weekly Battles")),
)
