"""What each sushi's knowledge gives per knowledge level, run from the game's own rule."""

from __future__ import annotations

from typing import Any

from idleonwikibot.facts._core.rules import RuleRefused
from idleonwikibot.facts.world_7.sushi_station.sushi_rules import SUSHI_RULES
from idleonwikibot.models._core.plain_values import Texts
from idleonwikibot.models.world_7.sushi_station.sushi_knowledge_bonus import (
    SushiKnowledgeBonus,
)
from idleonwikibot.repos._core.base import Repository
from idleonwikibot.repos._core.declared_sections import Section
from idleonwikibot.repos._core.overrides import section_indexes
from idleonwikibot.repos._core.places import Place
from idleonwikibot.repos.world_7.sushi_station.sushi_repo import CATEGORY, SushiRepo

RULE = "KnowledgeBonusSpecific"
SECTION = "Research"

#: The rows of the save the rule reads: whether a sushi is perfected
#: (``Sushi[5]``: -1 not found, 0 found, 1 perfected) and its knowledge level
#: (``Sushi[7]``).
PERFECTED, KNOWLEDGE = section_indexes("Research", "Grid_Bonus", "ResearchMagnifierName")


class SushiKnowledgeBonusRepo(Repository[SushiKnowledgeBonus]):
    """One row per sushi, keyed by its row from 0: ``KnowledgeBonusSpecific`` at one
    knowledge level, found and perfected.

    The rule is the game's text, run with the sushi's knowledge level bound to
    1; the type's base value and its category come from ``Research`` as the
    game reads them, so a sushi past the end of the category list takes
    category 0 here as in the game.
    """

    research_rows = Section(Texts, SECTION)
    place = Place("Sushi Station")

    sushi: SushiRepo

    def build(self) -> None:
        rules = self.rules(SUSHI_RULES)
        if rules is None:
            return
        research = _padded(self.research_rows, len(self.sushi.as_list))
        for one in self.sushi.as_list:
            index = int(one.index)
            try:
                found, perfected = (
                    rules[RULE].run(index, 0, bindings=_bindings(research, index, state))
                    for state in (0, 1)
                )
            except RuleRefused as error:
                self.refused(f"{SUSHI_RULES.name} sushi {index}", error)
                continue
            self.add(
                str(index),
                SushiKnowledgeBonus(
                    index=index, per_level=found, perfected_per_level=perfected
                ),
            )


def _padded(research: dict[int, Texts], sushi: int) -> list[list[str | int]]:
    """``Research`` with its category row run out to every sushi with 0.

    The game reads ``Research[33][t]`` past the row's end for the newest sushi,
    and ``asNumber`` makes the missing entry 0: they take the first knowledge
    type. The rule is run on the row as the game reads it.
    """
    rows: list[list[str | int]] = [list(one.values) for one in research.values()]
    categories = rows[CATEGORY]
    rows[CATEGORY] = categories + [0] * max(0, sushi - len(categories))
    return rows


def _bindings(research: list[list[str | int]], index: int, perfected: int) -> dict[str, Any]:
    """What the rule reads, with sushi ``index`` at knowledge level 1."""
    return {
        "CustomLists": {"h": {SECTION: research}},
        "Sushi": {PERFECTED: {index: perfected}, KNOWLEDGE: {index: 1}},
    }
