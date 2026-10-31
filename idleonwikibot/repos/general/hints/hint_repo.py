"""Every row of `Hints`."""

from __future__ import annotations

from idleonwikibot.models.general.hints.hint import Hint
from idleonwikibot.repos._core.base import Repository
from idleonwikibot.repos._core.places import Place
from idleonwikibot.repos._core.section import Section


class HintRepo(Repository[Hint]):
    worlds = Section(Hint, "Hints", position="num", group="world", grouped=True)
    place = Place("Hints")

    def build(self) -> None:
        for world in self.worlds:
            for num, row in world.rows.items():
                self.add(f"{world.position}:{num}", row)

