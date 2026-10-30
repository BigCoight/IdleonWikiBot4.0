"""DivinityStyle."""

from __future__ import annotations

from idleonwikibot.facts._core.rules import RuleRefused
from idleonwikibot.facts.world_5.divinity.divinity_rules import DIVINITY_RULES
from idleonwikibot.models.world_5.divinity.divinity_style import DivinityStyle
from idleonwikibot.repos._core.base import Repository
from idleonwikibot.repos._core.declared_sections import Section
from idleonwikibot.repos._core.places import Place

LEVEL = "StyleLvReq"


class DivinityStyleRepo(Repository[DivinityStyle]):
    """One row per meditation style, in the game's order, with the level each opens at."""

    styles = Section(DivinityStyle, "DivStyle")
    place = Place("Divinity")

    def build(self) -> None:
        rules = self.rules(DIVINITY_RULES)
        for index, row in self.styles.items():
            try:
                if rules is not None and LEVEL in rules:
                    row = row.model_copy(update={"level_required": round(rules[LEVEL].run(index))})
            except (RuleRefused, ValueError) as error:
                self.refused(f"DivStyle row {index}", error)
                continue
            self.add(str(row.name), row)
