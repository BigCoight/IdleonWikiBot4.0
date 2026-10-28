"""Masterius's tasks: what the Inner Voice asks of each class that has a Master Class.

``_customEvent_ClassAdvanceMasteryz`` tests the character's class and has the
Inner Voice say that class's task::

    10 == CharacterClass ? runLater(..., DialogueETC("Inner_Voice", "BOUT_TIME_...")) :
    25 == CharacterClass ? ... : DialogueETC("Inner_Voice", "... Only_Blood_Berserkers, ...")

A task is the class number the arm tests and the line the arm says; the last
arm, for every other class, is kept with no class.
"""

from __future__ import annotations

from idleonwikibot.core.extract.facts import WHOLE_FILE, Fact
from idleonwikibot.facts.shapes.anchors import Name
from idleonwikibot.facts.shapes.branches import PerBranch
from idleonwikibot.facts.shapes.holes import Text
from idleonwikibot.facts.shapes.pieces import Pieces
from idleonwikibot.models._core.base import Model
from idleonwikibot.repos._core.places import Place

#: The event that says the tasks.
EVENT = "_customEvent_ClassAdvanceMasteryz"

#: Who says them.
SPEAKER = "Inner_Voice"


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
    read=PerBranch(
        anchor=Name(EVENT),
        holds=SPEAKER,
        reads="CharacterClass",
        arm=Pieces(pieces=(f'DialogueETC("{SPEAKER}", $line, $$$)',), holes={"line": Text()}),
        rows=("tasks", "class_id"),
    ),
    gives=MasterClassTasksRecord,
    place=Place("Classes"),
)
