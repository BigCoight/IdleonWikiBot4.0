"""One of Bubba's Charisma attributes."""

from __future__ import annotations

from idleonwikibot.models.world_3.bubba.bubba_charisma import BubbaCharisma
from idleonwikibot.repos._core.base import Repository
from idleonwikibot.repos._core.entries import in_step
from idleonwikibot.repos._core.overrides import section_indexes
from idleonwikibot.repos._core.places import Place

#: The entries of `Spelunky` read in step.
NAME, DESCRIPTION, BONUS = section_indexes(
    "Spelunky", "BubbaCharismaName", "BubbaCharismaDescription", "CharismaBonus"
)


class BubbaCharismaRepo(Repository[BubbaCharisma]):
    """`Spelunky[35..37]`, keyed by the attribute's position.

    `Bubbastuff("CharismaBonus", n)` reads `Spelunky[37][n]`, and the screen
    fills the `{` of `Spelunky[35][n]` with it; `Spelunky[36][n]` names the
    attribute. `Spelunky[34]` is not one of these: it is `SmokeMeat_Multi`.
    """

    sections = ("Spelunky",)
    place = Place("Bubba")

    def build(self) -> None:
        found = in_step(self, "Spelunky", NAME, DESCRIPTION, BONUS)
        if found is None:
            return
        for index, (name, description, bonus) in enumerate(zip(*found, strict=True)):
            try:
                row = BubbaCharisma(
                    index=index,
                    name=name,
                    description=description,
                    bonus=bonus,
                )
            except ValueError as error:
                self.version.problem(f"Spelunky[{NAME}][{index}]: {error}")
                continue
            self.add(str(index), row)
