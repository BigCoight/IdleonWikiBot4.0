"""Cooking's ribbon ranks, from the game's code and the tables its bonuses read."""

from __future__ import annotations

import math

from idleonwikibot.models.world4.cooking_ribbon import CookingRibbon
from idleonwikibot.repos.base import Repository
from idleonwikibot.repos.code_facts import FACTS, code_fact
from idleonwikibot.repos.equinox.equinox_challenge_repo import EquinoxChallengeRepo
from idleonwikibot.repos.misc.equipment_set_repo import EquipmentSetRepo
from idleonwikibot.repos.world7.jelly_obstruction_repo import JellyObstructionRepo

#: What the record is filed under inside the section.
FACT = "ribbon_rules"


class CookingRibbonRepo(Repository[CookingRibbon]):
    """Every ribbon rank from 1 to the game's highest, keyed by the rank.

    From the ``ribbon_rules`` code fact: ``RibbonBonus`` and ``RibbonsMaxLV``.
    The Emperor set's bonus is `EquipmentSetRepo`'s value for the set the fact
    names; the Equinox dream counts 1 once completed (the dream must be one
    `EquinoxChallengeRepo` holds); the Jelly Operator bonus is
    `JellyObstructionRepo`'s amount at the place the fact names.

    ``bonus_texts`` holds the game's text for the three terms: the set's
    description, the dream's reward and the Jelly bonus.

    A build extracted before the fact existed holds nothing here.
    """

    sections = (FACTS,)
    category = "Worlds/4"

    sets: EquipmentSetRepo
    dreams: EquinoxChallengeRepo
    jelly: JellyObstructionRepo

    bonus_texts: dict[str, str]

    def build(self) -> None:
        self.bonus_texts = {}
        rules = code_fact(self, FACT)
        if rules is None:
            return
        found = self.sets.get(rules["emperor_set"])
        obstruction = self.jelly.get(str(rules["jelly"]))
        if found is None or obstruction is None or len(self.dreams.as_list) <= rules["dream"]:
            self.version.problem(f"{FACT}: the set, dream or Jelly bonus it names is not held")
            return
        self.bonus_texts = {
            "emperor": str(found.description).replace("_", " "),
            "equinox": str(self.dreams.as_list[rules["dream"]].reward).replace("_", " "),
            "jelly": str(obstruction.bonus).replace("_", " "),
        }
        emperor = float(found.bonus_value) / rules["emperor_share"]
        jelly = float(obstruction.bonus_amount)
        for rank in range(1, rules["max_rank"] + 1):
            base = math.floor(rules["base"] * rank + rank // rules["pair"]
                              * (rules["pair_base"] + rules["pair_step"] * (rank // rules["step"])))
            extra_emperor = rank // rules["emperor_every"] * emperor
            extra_dream = rank // rules["dream_every"] * 1
            extra_jelly = rank // rules["jelly_every"] * jelly
            self.add(str(rank), CookingRibbon(
                rank=rank,
                base=1 + base / 100,
                with_emperor=1 + (base + extra_emperor) / 100,
                with_equinox=1 + (base + extra_dream) / 100,
                with_both=1 + (base + extra_emperor + extra_dream) / 100,
                with_all=1 + (base + extra_emperor + extra_dream + extra_jelly) / 100,
                rank_ones=2 ** (rank - 1),
            ))
