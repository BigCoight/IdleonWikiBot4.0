"""The Button's tasks."""

from __future__ import annotations

from idleonwikibot.models._core.plain_values import Texts, values_by_position
from idleonwikibot.models.world_7.the_button.button_task import ButtonTask
from idleonwikibot.repos._core.base import Repository
from idleonwikibot.repos._core.declared_sections import Section
from idleonwikibot.repos._core.overrides import section_index
from idleonwikibot.repos._core.places import Place

#: The entry of `Research` holding the schedule. The game's own logic annotates
#: it `Button_Task`.
SCHEDULE = section_index("Research", "Button_Task")


class ButtonTaskRepo(Repository[ButtonTask]):
    """`ButtonTasks` and `Research[39]`, keyed by the task's index.

    The schedule holds a hundred values and the game takes each modulo the
    number of tasks, so a value past the end is not an error -- it wraps, and
    reading it any other way would lose cycles.
    """

    sections = ("ButtonTasks", "Research")
    button_tasks_lists = Section(Texts, "ButtonTasks")
    research_lists = Section(Texts, "Research")
    columns_from = "ButtonTasks"
    place = Place("The Button")

    def build(self) -> None:
        rows = values_by_position(self.button_tasks_lists)
        schedule = self.research_lists[SCHEDULE].values

        cycles: dict[int, list[int]] = {}
        for cycle, raw in enumerate(schedule):
            try:
                which = int(str(raw)) % len(rows)
            except (TypeError, ValueError, ZeroDivisionError):
                self.version.problem(
                    f"Research[{SCHEDULE}] position {cycle} reads {raw!r}, which "
                    f"is not a task index"
                )
                continue
            cycles.setdefault(which, []).append(cycle)

        for index, row in rows.items():
            try:
                task = ButtonTask.from_row(row, index=index, cycles=cycles.get(index, []))
            except ValueError as error:
                self.version.problem(f"ButtonTasks row {index}: {error}")
                continue
            self.add(str(index), task)
