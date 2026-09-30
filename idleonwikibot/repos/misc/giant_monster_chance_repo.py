"""Giant monster spawn chances, run from the game's own rule."""

from __future__ import annotations

from typing import Any

from idleonwikibot.models.misc.giant_monster_chance import GiantMonsterChance
from idleonwikibot.repos.base import Repository
from idleonwikibot.repos.code_facts import FACTS
from idleonwikibot.repos.code_rules import RuleRefused, game_rules
from idleonwikibot.repos.world3.worship_prayer_repo import WorshipPrayerRepo

FACT, RULE = "giant_mob_rule", "GiantMob"

#: The prayer that lets giants spawn, Tachion of the Titans, by its row.
TITANS = 5

#: The giants spawned the table holds: the wiki's range. The rule has no ceiling.
SPAWNED = range(0, 31)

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

    sections = (FACTS,)
    category = "Misc"

    prayers: WorshipPrayerRepo

    def build(self) -> None:
        rules = game_rules(self, FACT)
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
                self.version.problem(f"{FACT}: {error}")
                return
            self.add(str(spawned), GiantMonsterChance(spawned=spawned, chance=chance))
