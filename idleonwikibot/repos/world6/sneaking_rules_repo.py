"""How Sneaking's charms and gemstones grow, read out of the game's code."""

from __future__ import annotations

from idleonwikibot.models.world6.sneaking_rules import SneakingRules
from idleonwikibot.repos.base import Repository

#: What the record is filed under inside the section.
FACT = "sneaking_charm_rule"

#: The one row.
ONLY = "sneaking"


class SneakingRulesRepo(Repository[SneakingRules]):
    """Sneaking's growth constants, from ``_customBlock_Ninja``: one row,
    ``sneaking``, from the ``sneaking_charm_rule`` code fact.

    ``first_half`` and ``second_half`` are the levels at which a Pristine
    Charm's two growing terms reach half its growth: a charm gives its base at
    level 0 and approaches twice its growth. ``gem_half`` is the number of
    gemstones collected at which a gemstone's bonus reaches half its scale.

    A build extracted before the fact existed holds nothing here.
    """

    sections = ("_customblocks",)
    category = "Worlds/6"

    def build(self) -> None:
        if not self.sections_present():
            return
        found = self.section().get(FACT)
        if found is None:
            self.version.problem(f"{FACT} is not in _customblocks; the charms' growth was not read")
            return
        self.add(ONLY, SneakingRules(**found))
