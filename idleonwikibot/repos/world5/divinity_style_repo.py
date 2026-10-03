"""DivinityStyle."""

from __future__ import annotations

from idleonwikibot.models.world5.divinity_style import DivinityStyle
from idleonwikibot.repos.base import Repository
from idleonwikibot.repos.code_facts import FACTS
from idleonwikibot.repos.code_rules import RuleRefused, game_rules

RULES, LEVEL = "divinity_rules", "StyleLvReq"


class DivinityStyleRepo(Repository[DivinityStyle]):
    """One row per meditation style, in the game's order, with the level each opens at."""

    sections = ("DivStyle", FACTS)
    category = "Worlds/5"

    def build(self) -> None:
        rules = game_rules(self, RULES)
        for index, raw in enumerate(self.section("DivStyle")):
            try:
                row = DivinityStyle.from_row(raw)
                if rules is not None and LEVEL in rules:
                    row = row.model_copy(update={"level_required": round(rules[LEVEL].run(index))})
            except (RuleRefused, ValueError) as error:
                self.version.problem(f"DivStyle row {index}: {error}")
                continue
            self.add(str(row.name), row)
