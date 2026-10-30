"""The Rift's levels and its bonuses' opening levels, run from the game's rules."""

from __future__ import annotations

from typing import Any

from idleonwikibot.facts._core.rules import RuleRefused
from idleonwikibot.facts.world_4.rift.rift_rules import RIFT_RULES
from idleonwikibot.facts.world_4.rift.rift_screen import RIFT_SCREEN
from idleonwikibot.models._core.plain_values import Texts
from idleonwikibot.models.world_4.rift.rift_level import RiftBonusDetail, RiftLevel
from idleonwikibot.overrides.constants import bot_parameter
from idleonwikibot.repos._core.base import Repository
from idleonwikibot.repos._core.code_rules import least_whole
from idleonwikibot.repos._core.declared_sections import Section
from idleonwikibot.repos._core.overrides import section_indexes
from idleonwikibot.repos._core.places import Place
from idleonwikibot.repos.world_4.rift.rift_bonus_repo import RiftBonusRepo

MOB, HEALTH, TASK, BONUS = "Mob", "mobHP", "Task", "riftBonus"

#: `RiftStuff`'s lists: the task texts, the monsters, the task each level sets.
TEXTS, MONSTERS, TASKS = section_indexes(
    "RiftStuff", "RiftLevelTexts", "WormholeMob", "Task"
)

#: A task text's progress mark. A task with none cannot be completed: the Rift
#: ends at the first level that sets one.
PROGRESS = "{"

#: The most levels searched for a bonus's opening level.
MOST_LEVELS = bot_parameter(1000, why="a bound, step or probe of the bot's own search, not a value of the game")


def _bindings(lists: dict[int, Texts], at: int) -> dict[str, Any]:
    # The task each level sets is held as text; the rule indexes with it.
    numbered: list[list[str | int]] = [list(one.values) for one in lists.values()]
    numbered[TASKS] = [int(one) for one in lists[TASKS].values]
    return {"Rift": [at, 0], "CustomLists": {"h": {"RiftStuff": numbered}}}


class RiftLevelRepo(Repository[RiftLevel]):
    """One row per Rift level, keyed by the level from 1, to the level whose task cannot be done."""

    rift = Section(Texts, "RiftStuff")
    place = Place("Rift")

    def build(self) -> None:
        rules = self.rules(RIFT_RULES)
        if rules is None:
            return
        lists = self.rift
        at = 0
        while True:
            bindings = _bindings(lists, at)
            try:
                task = str(lists[TEXTS].values[int(rules[TASK].run(0, bindings=bindings))])
                row = RiftLevel(
                    level=at + 1,
                    monster=str(
                        lists[MONSTERS].values[int(rules[MOB].run(0, bindings=bindings))]
                    ),
                    health=rules[HEALTH].run(0, bindings=bindings),
                    task=task,
                )
            except (RuleRefused, IndexError, ValueError) as error:
                self.refused(f"{RIFT_RULES.name} level {at + 1}", error)
                return
            self.add(str(row.level), row)
            if PROGRESS not in task:
                return
            at += 1


class RiftBonusDetailRepo(Repository[RiftBonusDetail]):
    """One row per Rift bonus, keyed by its name, in the game's order."""

    sections = ("RiftStuff",)
    place = Place("Rift")

    bonuses: RiftBonusRepo

    def build(self) -> None:
        rules = self.rules(RIFT_RULES)
        screen = self.fact(RIFT_SCREEN)
        if rules is None or screen is None:
            return
        for bonus in self.bonuses.as_list:
            index = int(bonus.index)

            def opened(at: int, index: int = index) -> bool:
                return rules[BONUS].run(index, bindings={"Rift": [at, 0]}) >= 1

            try:
                opens = least_whole(opened, 0, MOST_LEVELS)
            except RuleRefused as error:
                self.refused(f"{RIFT_RULES.name} bonus {index}", error)
                continue
            if opens is None:
                self.version.problem(
                    f"{RIFT_RULES.name} bonus {index} opens at no level up to {MOST_LEVELS}"
                )
                continue
            self.add(
                str(bonus.name),
                RiftBonusDetail(
                    index=index,
                    name=str(bonus.name),
                    opens_at=opens + 1,
                    description=screen.descriptions.get(str(index)),
                ),
            )
