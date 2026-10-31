"""The Rift's tasks."""

from __future__ import annotations

from idleonwikibot.models._core.plain_values import Texts, number_of
from idleonwikibot.models.world_4.rift.rift_task import RiftTask
from idleonwikibot.repos._core.base import Repository
from idleonwikibot.repos._core.overrides import section_indexes
from idleonwikibot.repos._core.places import Place
from idleonwikibot.repos._core.section import Section

#: Which of the section's seven lists each part of a task lives in.
DESCRIPTION, ORDER, REQUIREMENT = section_indexes(
    "RiftStuff", "RiftLevelTexts", "Task", "RiftCompleted"
)


class RiftTaskRepo(Repository[RiftTask]):
    """`RiftStuff`, read as its tasks and keyed by the task number.

    Three of the section's seven lists make a task, and the pairing is the
    game's own: it looks a level's task up in list 4, prints list 0 at that
    number and compares the player's progress against list 5 at the same number.

    A level naming a task the description list has not got is reported rather
    than dropped: it would be a task the game sets and this cannot describe.
    """

    sections = ("RiftStuff",)
    description_texts = Section(Texts, "RiftStuff", entry=DESCRIPTION, one=True, optional=True)
    order_values = Section(Texts, "RiftStuff", entry=ORDER, one=True, optional=True)
    requirement_values = Section(Texts, "RiftStuff", entry=REQUIREMENT, one=True, optional=True)
    place = Place("Rift")

    def build(self) -> None:
        held_descriptions, held_order, held_requirements = (
            self.description_texts, self.order_values, self.requirement_values)
        if held_descriptions is None or held_order is None or held_requirements is None:
            self.version.problem(
                f"RiftStuff has no list {REQUIREMENT}; the tasks are in lists "
                f"{DESCRIPTION}, {ORDER} and {REQUIREMENT}"
            )
            return
        descriptions = held_descriptions.values
        requirements = held_requirements.values
        if len(descriptions) != len(requirements):
            self.version.problem(
                f"RiftStuff has {len(descriptions)} task description(s) against "
                f"{len(requirements)} requirement(s); the two are read side by side"
            )
            return
        levels: dict[int, list[int]] = {index: [] for index in range(len(descriptions))}
        for level, raw in enumerate(held_order.values):
            task = int(float(raw))
            if task not in levels:
                self.version.problem(
                    f"RiftStuff[{ORDER}][{level}] runs task {task}, which the "
                    f"description list does not have"
                )
                continue
            levels[task].append(level)
        for task, description in enumerate(descriptions):
            self.add(
                str(task),
                RiftTask(
                    id=task,
                    description=str(description),
                    requirement=number_of(requirements[task]),
                    levels=levels[task],
                ),
            )
