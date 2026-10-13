"""Which Weekly Battles tasks count digits, from the task-progress block.

``WeeklyBoss("BossTask", 0)`` picks the week's task, and the block returns its
progress. A "Digits of" task returns the digits of a count::

    if (17 == WeeklyBoss("BossTask", 0)) { ...; return Math.ceil(getLOG(kills)) }
    ... 19 == WeeklyBoss("BossTask", 0) ? Math.ceil(getLOG(kills)) : ...

and ``getLOG`` is ``Math.log(Math.max(e, 1)) / 2.30259``.
"""

from __future__ import annotations

from typing import Any

from idleonwikibot.core.extract.facts import WHOLE_FILE, Fact, OneRow, Record
from idleonwikibot.facts.shapes.holes import Code, Int, Number
from idleonwikibot.facts.shapes.pieces import Each, Pieces
from idleonwikibot.models.weeklyboss.weekly_digit_tasks import WeeklyDigitTasks


def _record(holes: dict[str, Any]) -> Record:
    return {"tasks": sorted({*holes["first"], *holes["task"]}), "log_divisor": holes["divisor"]}


WEEKLY_DIGIT_TASKS = Fact(
    name="weekly_digit_tasks",
    at=WHOLE_FILE,
    about="which Weekly Battles tasks count digits, and getLOG's divisor",
    read=Pieces(
        pieces=(
            Each('if ($first == WeeklyBoss("BossTask", 0)) { return ceil(getLOG($_)) }', least=0),
            Each('$task == WeeklyBoss("BossTask", 0) ? ceil(getLOG($_)) : $_'),
            "$_._customBlock_getLOG = function ($e) { return log(max($e, 1)) / $divisor }",
        ),
        holes={"first": Int(0, 200), "task": Int(0, 200), "e": Code(), "divisor": Number(2, 3)},
        record=_record,
    ),
    gives=WeeklyDigitTasks,
    publish=OneRow("digit_tasks", category="Misc/WeeklyBoss"),
)
