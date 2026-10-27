"""Every row of `Hints`."""

from __future__ import annotations

from idleonwikibot.models.general.hints.hint import Hint
from idleonwikibot.repos._core.base import Repository
from idleonwikibot.repos._core.places import Place


class HintRepo(Repository[Hint]):
    sections = ("Hints",)
    place = Place("Hints")

    def build(self) -> None:
        for world, in_world in enumerate(self.section()):
            for num, raw in enumerate(in_world):
                try:
                    row = Hint.from_row(raw, world=world, num=num)
                except ValueError as error:
                    self.version.problem(f"Hints[{world}] row {num}: {error}")
                    continue
                self.add(f"{world}:{num}", row)
