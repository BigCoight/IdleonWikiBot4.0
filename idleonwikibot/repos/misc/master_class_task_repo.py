"""Masterius's tasks, class by class."""

from __future__ import annotations

from idleonwikibot.models.misc.master_class_task import MasterClassTask
from idleonwikibot.repos.base import Repository
from idleonwikibot.repos.code_facts import FACTS, code_fact

FACT = "master_class_tasks"

#: The key of the line for every class the chain does not name.
OTHER = "other"


class MasterClassTaskRepo(Repository[MasterClassTask]):
    """``_customblocks.master_class_tasks``, keyed by class number, or ``other``.

    The class's name is `GameClassRepo`'s at ``class_id``.
    """

    sections = (FACTS,)
    category = "Misc"

    def build(self) -> None:
        found = code_fact(self, FACT)
        if found is None:
            return
        for task in found["tasks"]:
            try:
                row = MasterClassTask.model_validate(task)
            except ValueError as error:
                self.version.problem(f"{FACT} {task.get('class_id')}: {error}")
                continue
            self.add(OTHER if row.class_id is None else str(row.class_id), row)
