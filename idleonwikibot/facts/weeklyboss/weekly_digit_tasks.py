"""Which Weekly Battles tasks count digits, from the task-progress block.

``WeeklyBoss("BossTask", 0)`` picks the week's task, and the block returns its
progress. A "Digits of" task returns the digits of a count::

    if (17 == WeeklyBoss("BossTask", 0)) { ...; return Math.ceil(getLOG(kills)) }
    ... 19 == WeeklyBoss("BossTask", 0) ? Math.ceil(getLOG(kills)) : ...

and ``getLOG`` is ``Math.log(Math.max(e, 1)) / 2.30259``, read from its own
definition (no string sits in it for a shape to anchor on).
"""

from __future__ import annotations

import re

from tree_sitter import Node

from idleonwikibot.core.extract.facts import (
    WHOLE_FILE,
    Fact,
    FactNotFound,
    OneRow,
    Record,
)
from idleonwikibot.facts.shapes.anchors import Literal
from idleonwikibot.facts.shapes.holes import Int
from idleonwikibot.facts.shapes.pieces import Each, Pieces
from idleonwikibot.models.weeklyboss.weekly_digit_tasks import WeeklyDigitTasks

TASKS = Pieces(
    anchor=Literal("BossTask"),
    pieces=(
        Each('if ($first == WeeklyBoss("BossTask", 0)) { return ceil(getLOG($_)) }', least=0),
        Each('$task == WeeklyBoss("BossTask", 0) ? ceil(getLOG($_)) : $_'),
    ),
    holes={"first": Int(0, 200), "task": Int(0, 200)},
)
GET_LOG = re.compile(rb"_customBlock_getLOG=function\((\w)\)\{return Math\.log\(Math\.max\(\1,1\)\)/([\d.]+)\}")


def read_weekly_digit_tasks(root: Node, source: bytes) -> Record:
    """The digit tasks by their place in ``WeeklyTASK``, and ``getLOG``'s divisor.

    Raises:
        FactNotFound: If the block's digit tasks or ``getLOG`` are not as written above.
    """
    holes = TASKS(root, source)
    divisor = GET_LOG.search(source)
    if divisor is None:
        raise FactNotFound("weekly digit tasks: getLOG is not ln(max(e, 1)) / a number")
    return {"tasks": sorted({*holes["first"], *holes["task"]}), "log_divisor": float(divisor.group(2))}


WEEKLY_DIGIT_TASKS = Fact(
    name="weekly_digit_tasks",
    at=WHOLE_FILE,
    about="which Weekly Battles tasks count digits, and getLOG's divisor",
    read=read_weekly_digit_tasks,
    gives=WeeklyDigitTasks,
    publish=OneRow("digit_tasks", category="Misc/WeeklyBoss"),
)
