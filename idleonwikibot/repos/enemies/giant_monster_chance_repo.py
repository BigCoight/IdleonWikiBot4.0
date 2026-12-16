"""Giant monster spawn chances, run from the game's own rule."""

from __future__ import annotations

from typing import Any

from idleonwikibot.facts._core.rules import RuleRefused
from idleonwikibot.facts.enemies.giant_mob_rule import GIANT_MOB
from idleonwikibot.models.enemies.giant_monster_chance import GiantMonsterChance
from idleonwikibot.overrides.constants import bot_parameter
from idleonwikibot.overrides.constants.enemies import TITANS
from idleonwikibot.repos._core.base import Repository
from idleonwikibot.repos._core.places import Place
from idleonwikibot.repos.world_3.worship.prayers.worship_prayer_repo import (
    WorshipPrayerRepo,
)

RULE = "GiantMob"

#: The prayer that lets giants spawn, Tachion of the Titans, by its row.

#: The giants spawned the table holds: the wiki's range. The rule has no ceiling.
SPAWNED = bot_parameter(range(0, 31), why="an argument or range the bot chooses when it runs the game's rule or samples a table")

#: What else the rule reads, held at none: prayer 18's curse, shrine 6 and the
#: giant monster vial.
NOTHING_ELSE: dict[str, Any] = {
    "prayersReal(18,1)": 0,
    "Shrine(6)": 0,
    "DNSM": {"h": {"AlchVials": {"h": {"GiantMob": 0}}}},
}


class GiantMonsterChanceRepo(Repository[GiantMonsterChance]):
    """``ArbitraryCode("GiantMob")`` per giants spawned, keyed by the count.

    **The chance is zero unless Tachion of the Titans is equipped**: the rule
    tests the prayer's bonus first. The table binds that bonus to the prayer's
    own base quantity, its value at level 1 (`WorshipPrayerRepo`).
    """
    place = Place("Enemies", plumbing=True)

    prayers: WorshipPrayerRepo

    def build(self) -> None:
        rules = self.rules(GIANT_MOB)
        if rules is None:
            return
        listed = self.prayers.as_list
        if len(listed) <= TITANS:
            self.version.problem(f"{type(self).__name__}: no prayer {TITANS}")
            return
        titans = listed[TITANS].base_quantity
        for spawned in SPAWNED:
            bindings = {**NOTHING_ELSE, "prayersReal(5,0)": titans, "OptionsListAccount": {57: spawned}}
            try:
                chance = rules[RULE].run(bindings=bindings)
            except RuleRefused as error:
                self.refused(f"{GIANT_MOB.name}", error)
                return
            self.add(str(spawned), GiantMonsterChance(spawned=spawned, chance=chance))
