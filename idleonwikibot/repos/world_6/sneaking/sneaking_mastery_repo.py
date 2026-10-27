"""The lines Sneak Mastery's ranks unlock."""

from __future__ import annotations

from idleonwikibot.models.world_6.sneaking.sneaking_mastery import SneakingMastery
from idleonwikibot.repos._core.base import Repository
from idleonwikibot.repos._core.places import Place
from idleonwikibot.repos.plumbing.game_lists.rando_list_repo import RandoListRepo

#: The `RANDOlist` entry holding the lines, by its name in
#: `overrides/tables/randolist.toml`.
LINES = "ninja_knowledge_desc"


class SneakingMasteryRepo(Repository[SneakingMastery]):
    """`RANDOlist[101]`, keyed by the rank that shows the line.

    Every line the list holds is a row, the eighth included: the mastery screen
    draws seven, and which of the game's lines a rank reaches is the screen's
    business, not a reason to drop one.
    """

    sections = ()
    place = Place("Sneaking")

    randolist: RandoListRepo

    def build(self) -> None:
        try:
            lines = self.randolist.elements(LINES)
        except KeyError:
            self.version.problem(
                f"RANDOlist has no entry named {LINES!r}, so no Sneak Mastery line "
                f"can be read"
            )
            return
        for index, text in enumerate(lines):
            try:
                mastery = SneakingMastery(rank=index + 1, bonus=text)
            except ValueError as error:
                self.version.problem(f"RANDOlist {LINES} {index}: {error}")
                continue
            self.add(str(mastery.rank), mastery)
