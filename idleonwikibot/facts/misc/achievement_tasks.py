"""How each world's achievement task counts: ``TaskProgress(Math.floor(t / N), task, "add", 1)``.

Opening the task board counts the completed achievements again: for each of
the first ``M`` achievements (``M > e``), one completed (``-1 == AchieveReg[t]``)
and not a filler row (``"FILLERZZZ_ACH" != RegAchieves[t][0]``) adds 1 to task
``task`` of world ``Math.floor(t / N)``: achievements come in blocks of ``N``,
one block per world.
"""

from __future__ import annotations

from idleonwikibot.core.extract.facts import (
    WHOLE_FILE,
    Fact,
    Record,
    exactly_one,
)
from idleonwikibot.core.extract.game_values import Json
from idleonwikibot.facts.shapes.anchors import Name
from idleonwikibot.facts.shapes.collect import Collect
from idleonwikibot.facts.shapes.holes import Int, Text
from idleonwikibot.facts.shapes.values import rows
from idleonwikibot.models._core.base import Model
from idleonwikibot.repos._core.places import Place

NUMBER = Int()


def _record(read: Json) -> Record:
    """The task, the block size, the achievements read and the filler name.

    Raises:
        FactNotFound: If the count is not found once.
    """
    found = rows(read)
    exactly_one(found, "the achievement count")
    one = found[0]
    return {"task": one["task"], "per_world": one["per_world"], "counted": one["counted"], "skipped": one["skipped"]}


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
    read=Collect(
        'TaskProgress(floor($_ / $per_world), $task, "add", $$$)',
        holes={"per_world": NUMBER, "task": NUMBER},
        anchor=Name("_customBlock_TaskProgress"),
        tests=(
            ("$skipped != CustomLists.h.RegAchieves[$_][0]", {"skipped": Text()}),
            ("AchieveReg[$_] == -1", {}),
            ("$counted > $_", {"counted": NUMBER}),
        ),
        least=0,
        record=_record,
    ),
    gives=AchievementTasksRecord,
    place=Place("Achievements"),
)
