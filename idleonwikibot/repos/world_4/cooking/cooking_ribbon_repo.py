"""Cooking's ribbon ranks, from the game's code and the tables its bonuses read."""

from __future__ import annotations

import math

from idleonwikibot.facts.world_4.cooking.ribbon_rules import RIBBON_RULES
from idleonwikibot.models._core.units import Percent
from idleonwikibot.models.world_4.cooking.cooking_ribbon import CookingRibbon
from idleonwikibot.repos._core.base import Repository
from idleonwikibot.repos._core.places import Place
from idleonwikibot.repos.items.equipment_sets.equipment_set_repo import EquipmentSetRepo
from idleonwikibot.repos.world_3.equinox.equinox_clouds.equinox_challenge_repo import (
    EquinoxChallengeRepo,
)
from idleonwikibot.repos.world_7.jelly_operation.jelly_obstruction_repo import (
    JellyObstructionRepo,
)


class CookingRibbonRepo(Repository[CookingRibbon]):
    """Every ribbon rank from 1 to the game's highest, keyed by the rank.

    From the ``ribbon_rules`` code fact: ``RibbonBonus`` and ``RibbonsMaxLV``.
    The Emperor set's bonus is `EquipmentSetRepo`'s value for the set the fact
    names; the Equinox dream counts 1 once completed (the dream must be one
    `EquinoxChallengeRepo` holds); the Jelly Operator bonus is
    `JellyObstructionRepo`'s amount at the place the fact names.

    ``bonus_texts`` holds the game's text for the three terms: the set's
    description, the dream's reward and the Jelly bonus. ``bonus_values`` holds
    what the marks in two of them stand for: ``emperor``, the set's ``}``, is
    ``1 + bonus / 100``, and ``jelly``, the Jelly bonus's ``{``, is its amount.

    A build extracted before the fact existed holds nothing here.
    """
    place = Place("Cooking")

    sets: EquipmentSetRepo
    dreams: EquinoxChallengeRepo
    jelly: JellyObstructionRepo

    bonus_texts: dict[str, str]
    bonus_values: dict[str, float]

    def build(self) -> None:
        self.bonus_texts = {}
        self.bonus_values = {}
        rules = self.fact(RIBBON_RULES)
        if rules is None:
            return
        found = self.sets.get(rules.emperor_set)
        obstruction = self.jelly.get(str(rules.jelly))
        if found is None or obstruction is None or len(self.dreams.as_list) <= rules.dream:
            self.version.problem(f"{RIBBON_RULES.name}: the set, dream or Jelly bonus it names is not held")
            return
        self.bonus_texts = {
            "emperor": str(found.description).replace("_", " "),
            "equinox": str(self.dreams.as_list[rules.dream].reward).replace("_", " "),
            "jelly": str(obstruction.bonus).replace("_", " "),
        }
        emperor = float(found.bonus_value) / rules.emperor_share
        jelly = float(obstruction.bonus_amount)
        self.bonus_values = {"emperor": Percent.to_factor(float(found.bonus_value)), "jelly": jelly}
        for rank in range(1, rules.max_rank + 1):
            base = math.floor(rules.base * rank + rank // rules.pair
                              * (rules.pair_base + rules.pair_step * (rank // rules.step)))
            extra_emperor = rank // rules.emperor_every * emperor
            extra_dream = rank // rules.dream_every * 1
            extra_jelly = rank // rules.jelly_every * jelly
            self.add(str(rank), CookingRibbon(
                rank=rank,
                base=Percent.to_factor(base),
                with_emperor=Percent.to_factor(base + extra_emperor),
                with_equinox=Percent.to_factor(base + extra_dream),
                with_both=Percent.to_factor(base + extra_emperor + extra_dream),
                with_all=Percent.to_factor(base + extra_emperor + extra_dream + extra_jelly),
                rank_ones=2 ** (rank - 1),
            ))
