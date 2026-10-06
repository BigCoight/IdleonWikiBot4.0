"""Grandfrog's frog parts."""

from __future__ import annotations

from idleonwikibot.models.dungeons.frog_part import FrogPart
from idleonwikibot.repos.base import Repository
from idleonwikibot.repos.code_facts import FACTS, code_fact

FACT = "frog_cauldron"


class FrogPartRepo(Repository[FrogPart]):
    """``_customblocks.frog_cauldron``'s parts, keyed by the part's item id.

    See :mod:`facts.dungeons.frog_cauldron` for where each column is read.
    """

    sections = (FACTS,)
    category = "Dungeon"

    def build(self) -> None:
        found = code_fact(self, FACT)
        if found is None:
            return
        for part in found["parts"]:
            try:
                row = FrogPart.model_validate(part)
            except ValueError as error:
                self.version.problem(f"{FACT} part {part.get('part')}: {error}")
                continue
            self.add(row.item, row)
