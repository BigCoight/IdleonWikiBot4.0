"""The bonuses Orion grants, as his screen's side panel labels them."""

from __future__ import annotations

from idleonwikibot.facts.world_1.orion.orion_bonuses import ORION_BONUSES
from idleonwikibot.models._core.plain_values import Texts
from idleonwikibot.models.world_1.orion.orion_bonus import OrionBonus
from idleonwikibot.overrides.constants import section_column
from idleonwikibot.repos._core.base import Repository
from idleonwikibot.repos._core.declared_sections import Section
from idleonwikibot.repos._core.places import Place

#: The `Owlz` column the side panels draw from.
PANEL = section_column(4)

#: The `Owlz` rows holding Orion's bonuses. The panel draws rows 0 to 7: row 0
#: is the feather rate and row 7 a counter, and the six between are the bonuses
#: the game's `OwlBonuses` rule computes, in order.
ORION_BONUS_ROWS = section_column(range(1, 7))


class OrionBonusRepo(Repository[OrionBonus]):
    """`Owlz` column 4 at rows 1 to 6, keyed by the bonus's position from 0.

    **Column 4 of a row is not that row's upgrade.** The panel reads the column
    as a list of its own, so `Owlz[2][4]` is Orion's second bonus and says
    nothing about `Feather Multiplier`, the upgrade in row 2.
    """

    owls = Section(Texts, "Owlz")
    place = Place("Orion")
    facts_optional = True

    def build(self) -> None:
        rows = self.owls
        found = self.fact(ORION_BONUSES)
        amounts = list(found.bases) if found is not None else []
        for index, row_at in enumerate(ORION_BONUS_ROWS):
            try:
                bonus = OrionBonus(
                    index=index,
                    bonus=rows[row_at].values[PANEL],
                    amount=amounts[index] if index < len(amounts) else None,
                )
            except (ValueError, LookupError) as error:
                self.version.problem(f"Owlz row {row_at}: {error}")
                continue
            self.add(str(index), bonus)
