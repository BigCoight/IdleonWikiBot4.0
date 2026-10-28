"""Masterius's tasks, class by class."""

from __future__ import annotations

from idleonwikibot.facts.talents.classes.master_class_tasks import MASTER_CLASS_TASKS
from idleonwikibot.models.talents.classes.master_class_task import MasterClassTask
from idleonwikibot.repos._core.base import Repository
from idleonwikibot.repos._core.places import Place

#: The key of the line for every class the chain does not name.
OTHER = "other"


class MasterClassTaskFacts(Repository[MasterClassTask]):
    """``_customblocks.master_class_tasks``, keyed by class number, or ``other``.

    The class's name is `GameClassRepo`'s at ``class_id``.
    """
    place = Place("Classes")

    def build(self) -> None:
        found = self.fact(MASTER_CLASS_TASKS)
        if found is None:
            return
        for task in found.tasks:
            try:
                row = MasterClassTask.model_validate(task)
            except ValueError as error:
                self.version.problem(f"{MASTER_CLASS_TASKS.name} {task.class_id}: {error}")
                continue
            self.add(OTHER if row.class_id is None else str(row.class_id), row)
