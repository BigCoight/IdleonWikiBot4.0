"""One of the bonuses Summoning victories add to."""

from __future__ import annotations

from idleonwikibot.models.world_6.summoning.summoning_win_bonus import SummoningWinBonus
from idleonwikibot.repos._core.base import Repository
from idleonwikibot.repos._core.entries import in_step
from idleonwikibot.repos._core.overrides import section_index
from idleonwikibot.repos._core.places import Place

#: The entries of `SummonEnemies` read in step.
DESCRIPTION = section_index("SummonEnemies", "SummoningWinBonusDescription")


class SummoningWinBonusRepo(Repository[SummoningWinBonus]):
    """`SummonEnemies[6]`, keyed by the bonus's number.

    The screen fills the `{` and `<` of entry `s` with `Summoning("WinBonus", s)`,
    the total the player's victories have added to bonus `s`.
    """

    sections = ("SummonEnemies",)
    place = Place("Summoning")

    def build(self) -> None:
        found = in_step(self, "SummonEnemies", DESCRIPTION)
        if found is None:
            return
        for index, (description,) in enumerate(zip(*found, strict=True)):
            try:
                row = SummoningWinBonus(
                    index=index,
                    description=description,
                )
            except ValueError as error:
                self.version.problem(f"SummonEnemies[{DESCRIPTION}][{index}]: {error}")
                continue
            self.add(str(index), row)
