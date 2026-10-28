"""Worship's enemy ranks and sizes and their health, from the game's code."""

from __future__ import annotations

from idleonwikibot.facts._core.rules import RuleRefused
from idleonwikibot.facts.world_3.worship.worship_enemies import WORSHIP_ENEMIES
from idleonwikibot.facts.world_3.worship.worship_mob_rules import WORSHIP_MOB_RULES
from idleonwikibot.models.world_3.worship.worship_enemy import WorshipEnemy, WorshipScreen
from idleonwikibot.repos._core.base import Repository
from idleonwikibot.repos._core.places import Place

HEALTH = "WorshipMobHpMulti"

#: The screen's one row.
ONLY = "worship"


class WorshipScreenFacts(Repository[WorshipScreen]):
    """One row, ``worship``, from the ``worship_enemies`` code fact."""
    place = Place("Worship")

    def build(self) -> None:
        fact = self.fact(WORSHIP_ENEMIES)
        if fact is None:
            return
        self.add(ONLY, WorshipScreen(sizes=fact.sizes, skull_cap=fact.skull_cap, soul_prefix=fact.soul.prefix,
                                     soul_from=fact.soul.from_, tower_from=fact.tower_from))


class WorshipEnemyRepo(Repository[WorshipEnemy]):
    """Rows ``rank <n>``, 0 to the highest skull, then ``size <n>``, from 1.

    The ranks stop at the screen's skull cap: ranks past it
    wear its skull, and the health keeps growing by the same rule.
    """
    place = Place("Worship")

    screens: WorshipScreenFacts

    def build(self) -> None:
        screen = self.screens.get(ONLY)
        rules = self.rules(WORSHIP_MOB_RULES)
        if screen is None or rules is None:
            return
        rule = rules[HEALTH]
        try:
            first = rule.run(1, 0)
            for rank in range(screen.skull_cap + 1):
                self.add(f"rank {rank}", WorshipEnemy(kind="rank", number=rank, health=rule.run(1, rank) / first))
            for size, name in enumerate(screen.sizes, start=1):
                self.add(f"size {size}", WorshipEnemy(kind="size", number=size, name=name, health=rule.run(size, 0)))
        except RuleRefused as error:
            self.refused(f"{WORSHIP_MOB_RULES.name}", error)
