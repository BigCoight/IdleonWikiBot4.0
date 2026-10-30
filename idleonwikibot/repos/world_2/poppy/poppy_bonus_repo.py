"""The bonuses Poppy grants, as her screen's side panel labels them."""

from __future__ import annotations

from idleonwikibot.facts.world_2.poppy.poppy_bonuses import POPPY_BONUSES
from idleonwikibot.models._core.plain_values import Texts
from idleonwikibot.models.world_2.poppy.poppy_bonus import PoppyBonus
from idleonwikibot.overrides.constants import section_column
from idleonwikibot.repos._core.base import Repository
from idleonwikibot.repos._core.declared_sections import Section
from idleonwikibot.repos._core.places import Place
from idleonwikibot.repos.world_1.orion.orion_bonus_repo import PANEL

#: The `Owlz` rows holding Poppy's bonuses. The panel draws rows 9 to 16: row 9
#: is the fish rate, and the seven after it are the bonuses the game's
#: `RooBonuses` rule computes, in order.
POPPY_BONUS_ROWS = section_column(range(10, 17))


class PoppyBonusRepo(Repository[PoppyBonus]):
    """`Owlz` column 4 at rows 10 to 16, keyed by the bonus's position from 0.

    **Column 4 of a row is not that row's upgrade**, for the reason
    `OrionBonusRepo` gives.
    """

    owls = Section(Texts, "Owlz")
    place = Place("Poppy")
    facts_optional = True

    def build(self) -> None:
        rows = self.owls
        found = self.fact(POPPY_BONUSES)
        amounts = list(found.bases) if found is not None else []
        for index, row_at in enumerate(POPPY_BONUS_ROWS):
            try:
                bonus = PoppyBonus(
                    index=index,
                    bonus=rows[row_at].values[PANEL],
                    amount=amounts[index] if index < len(amounts) else None,
                )
            except (ValueError, LookupError) as error:
                self.version.problem(f"Owlz row {row_at}: {error}")
                continue
            self.add(str(index), bonus)
