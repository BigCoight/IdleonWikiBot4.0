"""One of Bubba's megaflesh."""

from __future__ import annotations

from idleonwikibot.models.world_3.bubba.bubba_megaflesh import BubbaMegaflesh
from idleonwikibot.repos._core.base import Repository
from idleonwikibot.repos._core.entries import in_step
from idleonwikibot.repos._core.overrides import section_indexes
from idleonwikibot.repos._core.places import Place

#: The entries of `Spelunky` read in step.
NAME, DESCRIPTION = section_indexes(
    "Spelunky", "BubbaMegafleshName", "BubbaMegafleshDescription"
)


class BubbaMegafleshRepo(Repository[BubbaMegaflesh]):
    """`Spelunky[42]` and `[38]`, keyed by the megaflesh's position.

    The screen draws both at the selected megaflesh, so entry `n` of each is
    the same one. `Spelunky[37]` and `[41]` are not these: they are the charisma
    and gift bonuses.
    """

    sections = ("Spelunky",)
    place = Place("Bubba")

    def build(self) -> None:
        found = in_step(self, "Spelunky", NAME, DESCRIPTION)
        if found is None:
            return
        for index, (name, description) in enumerate(zip(*found, strict=True)):
            try:
                row = BubbaMegaflesh(
                    index=index,
                    name=name,
                    description=description,
                )
            except ValueError as error:
                self.version.problem(f"Spelunky[{NAME}][{index}]: {error}")
                continue
            self.add(str(index), row)
