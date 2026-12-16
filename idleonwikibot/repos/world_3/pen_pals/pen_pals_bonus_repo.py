"""The Pen Pals trapping minigame's rewards."""

from __future__ import annotations

from idleonwikibot.models._core.plain_values import number_of
from idleonwikibot.models.world_3.pen_pals.pen_pals_bonus import PenPalsBonus
from idleonwikibot.overrides.constants import pending
from idleonwikibot.repos._core.base import Repository
from idleonwikibot.repos._core.places import Place
from idleonwikibot.repos.plumbing.game_lists.rando_list_repo import RandoListRepo

#: The `RANDOlist` entry holding the rewards, by its name in
#: `overrides/tables/randolist.toml`.
REWARDS = "qty_of_trapping_minigame_bonus"

#: The `TrapMGbonus` rule returns reward *t* once the best score reaches
#: `SCORE_STEP * (t + 1)`.
SCORE_STEP = pending(25)


class PenPalsBonusRepo(Repository[PenPalsBonus]):
    """`RANDOlist[59]`, keyed by the reward's position."""

    sections = ()
    place = Place("Pen Pals", plumbing=True)

    randolist: RandoListRepo

    def build(self) -> None:
        try:
            amounts = self.randolist.elements(REWARDS)
        except KeyError:
            self.version.problem(
                f"RANDOlist has no entry named {REWARDS!r}, so no Pen Pals reward "
                f"can be read"
            )
            return
        for index, amount in enumerate(amounts):
            try:
                bonus = PenPalsBonus(
                    index=index,
                    score=SCORE_STEP * (index + 1),
                    amount=number_of(amount),
                )
            except ValueError as error:
                self.version.problem(f"RANDOlist {REWARDS} {index}: {error}")
                continue
            self.add(str(index), bonus)
