"""Gaming plant mutations."""

from __future__ import annotations

from typing import Any

from idleonwikibot.models.world_5.gaming.gaming_mutation import GamingMutation
from idleonwikibot.overrides.constants import section_column
from idleonwikibot.repos._core.base import Repository
from idleonwikibot.repos._core.places import Place
from idleonwikibot.repos.plumbing.game_lists.rando_listo2_repo import RandoListo2Repo

#: The `RandoListo2` entry holding the descriptions, by the name
#: `overrides/tables/randolisto2.toml` gives it and verifies on every load.
DESCRIPTIONS = "gaming_plant_desc"

#: The `RandoListo2` entry holding the selection mark's position on each
#: mutation, x then y. It carries no name, so it is addressed by position.
MARK_POSITIONS = section_column(3)


class GamingMutationRepo(Repository[GamingMutation]):
    """`RandoListo2[0]` and `[3]`, keyed by the mutation's number.

    No section of its own: the lists are read through `RandoListo2Repo`, which
    checks the named entry still holds the contents it was named for, so a
    list the game inserts ahead of it is reported rather than read as
    mutations.

    **The gaming screen's tenth state is not a row.** With no mutation selected
    it draws a fixed prompt from its own code, not from this list.
    """

    sections = ()
    place = Place("Gaming")

    rando: RandoListo2Repo

    def build(self) -> None:
        try:
            descriptions = self.rando.elements(DESCRIPTIONS)
        except KeyError:
            self.version.problem(
                f"RandoListo2 has no entry named {DESCRIPTIONS!r}, so no gaming "
                f"mutation can be read"
            )
            return
        marks: list[Any] = self.rando.at(MARK_POSITIONS).elements
        for index, text in enumerate(descriptions):
            try:
                mutation = GamingMutation(
                    index=index,
                    description=text,
                    mark_x=marks[2 * index],
                    mark_y=marks[2 * index + 1],
                )
            except (ValueError, IndexError) as error:
                self.version.problem(f"Gaming mutation {index}: {error}")
                continue
            self.add(str(index), mutation)
