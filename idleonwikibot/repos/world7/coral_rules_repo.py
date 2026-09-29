"""The Coral Kid's and Dancing Coral's rules, read out of the game's code."""

from __future__ import annotations

from idleonwikibot.models.world7.coral_rules import CoralRules
from idleonwikibot.repos.base import Repository

#: What the record is filed under inside the section.
FACT = "coral_rules"

#: The one row.
ONLY = "coral"


class CoralRulesRepo(Repository[CoralRules]):
    """The Coral Reef's constants: one row, ``coral``, from the ``coral_rules`` code
    fact.

    ``kid_base``, ``kid_position_growth`` and ``kid_level_growth`` price a Coral
    Kid upgrade by its position and level; ``kid_bonuses`` is each upgrade's
    bonus, linear or a curve; ``kid_unlock_levels`` the total Divinity level
    each unlocks at. The first unlock costs ``kid_first_cost`` Divinity points
    with a ``kid_first_chance`` chance a try. A Dancing Coral raises its
    shrine's max level by ``shrine_levels`` and counts the shrine levels above
    ``bonus_from``; ``dancing_currencies`` is what each dance is bought with.

    A build extracted before the fact existed holds nothing here.
    """

    sections = ("_customblocks",)
    category = "Worlds/7"

    def build(self) -> None:
        if not self.sections_present():
            return
        found = self.section().get(FACT)
        if found is None:
            self.version.problem(f"{FACT} is not in _customblocks; the Coral Kid's rules were not read")
            return
        self.add(ONLY, CoralRules(**found))
