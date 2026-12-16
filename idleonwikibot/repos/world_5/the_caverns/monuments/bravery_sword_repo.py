"""The Bravery monument's sword damage, from the ``bravery_sword_rules`` code facts."""

from __future__ import annotations

from idleonwikibot.core.logic.run_rule import RuleRefused
from idleonwikibot.facts._core.rules import GameRule
from idleonwikibot.facts.world_5.the_caverns.monuments.bravery_sword_rules import (
    BRAVERY_SCHEMATICS,
    BRAVERY_STUDY,
    BRAVERY_SWORD_RULES,
)
from idleonwikibot.models._core.rule_price import RuleFormula, RulePrice
from idleonwikibot.models.world_5.the_caverns.monuments.bravery_sword import (
    BraverySword,
    Schematic,
)
from idleonwikibot.repos._core.base import Repository
from idleonwikibot.repos._core.places import Place
from idleonwikibot.repos._core.rule_runs import environment
from idleonwikibot.repos._core.rule_terms import call_numbers, slot_of
from idleonwikibot.repos.world_5.the_caverns.hole_building_repo import HoleBuildingRepo

#: The one row.
ONLY = "sword"
MOST, LEAST = "Bravery_MaxDMG", "Bravery_MinDMG"


class BraverySwordRepo(Repository[BraverySword]):
    """One row, ``sword``: the damage rules by name, and each schematic's bonus once bought.

    A schematic's bonus is ``B_UPG`` run at the arguments the damage rule calls it with, the schematic
    bought (its slot, as the fact declares it, at 1). A build without the facts holds nothing here.
    """

    place = Place("The Caverns", "Monuments", plumbing=True)
    buildings: HoleBuildingRepo

    def build(self) -> None:
        most, least = self.rule(BRAVERY_SWORD_RULES, MOST), self.rule(BRAVERY_SWORD_RULES, LEAST)
        bought, study = self.rule(BRAVERY_SCHEMATICS, "B_UPG"), self.rule(BRAVERY_STUDY, "StudyBolaiaBonuses")
        if most is None or least is None or bought is None or study is None:
            return
        try:
            story, reroll = (self._schematic(bought, most.page_inputs[name]) for name in ("storySchematic", "rerollKeeper"))
        except RuleRefused as error:
            self.refused(bought.name, error)
            return
        self.add(ONLY, BraverySword(
            most=RuleFormula(fact=BRAVERY_SWORD_RULES.name, rule=MOST, arguments=[0, 0]),
            least=RuleFormula(fact=BRAVERY_SWORD_RULES.name, rule=LEAST, arguments=[0, 0]),
            study=RulePrice(fact=BRAVERY_STUDY.name, rule="StudyBolaiaBonuses", arguments=[*call_numbers(least.page_inputs["bolaiaStudy"])],
                            input="L"),
            story=story, reroll=reroll,
        ))

    def _schematic(self, bought: GameRule, term: str) -> Schematic:
        arguments = call_numbers(term)
        index = int(arguments[0])
        built = environment(self).with_slots({slot_of(bought.page_inputs["owned"], {bought.inputs[0]: index}): 1})
        buildings = self.buildings.as_list
        if not 0 <= index < len(buildings):
            raise RuleRefused(f"schematic {index} is past the build's {len(buildings)} buildings")
        return Schematic(index=index, name=buildings[index].name, bonus=bought.at(built, *arguments))
