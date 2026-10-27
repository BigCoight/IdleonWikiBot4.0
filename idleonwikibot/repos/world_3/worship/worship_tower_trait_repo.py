"""The tower-defence traits."""

from __future__ import annotations

from idleonwikibot.models.world_3.worship.worship_tower_trait import WorshipTowerTrait
from idleonwikibot.repos._core.base import Repository
from idleonwikibot.repos._core.places import Place


class WorshipTowerTraitRepo(Repository[WorshipTowerTrait]):
    """`TDtraits`, keyed by the base bonus's text.

    Nine traits nothing had read. Keyed by the bonus rather than by position,
    because the bonus is what a reader looks one up by and all nine are
    distinct.
    """

    sections = ("TDtraits",)
    place = Place("Worship")

    def build(self) -> None:
        for index, row in enumerate(self.section()):
            try:
                trait = WorshipTowerTrait.from_row(row)
            except ValueError as error:
                self.version.problem(f"TDtraits row {index}: {error}")
                continue
            self.add(str(trait.bonus), trait)
