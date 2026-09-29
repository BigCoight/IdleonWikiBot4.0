"""The Wind Walker's rules, read out of the game's code."""

from __future__ import annotations

from idleonwikibot.models.misc.windwalker_rules import WindwalkerRules
from idleonwikibot.repos.base import Repository

#: What the record is filed under inside the section.
FACT = "windwalker_rules"

#: The one row.
ONLY = "windwalker"


class WindwalkerRulesRepo(Repository[WindwalkerRules]):
    """The Wind Walker's constants: one row, ``windwalker``, from the
    ``windwalker_rules`` code fact.

    The ``hp_*`` values are an abomination's HP by its position
    (``WindwalkerRules.hp``). ``weakness_below`` are the map ranges and the
    element each is weak to, ``weakness_column`` the monster column the rest
    read, and ``elements`` the four elements in the game's order. The
    ``surplus_*``, ``dust_floor``, ``cost_divisor`` and ``group_*`` values price
    a Compass upgrade's next level from its base cost, growth, group and
    position (``WindwalkerRules.cost``).

    A build extracted before the fact existed holds nothing here.
    """

    sections = ("_customblocks",)
    category = "Misc"

    def build(self) -> None:
        if not self.sections_present():
            return
        found = self.section().get(FACT)
        if found is None:
            self.version.problem(f"{FACT} is not in _customblocks; the Wind Walker's rules were not read")
            return
        self.add(ONLY, WindwalkerRules(**found))
