"""What the anvil produces."""

from __future__ import annotations

from idleonwikibot.models.item.anvil_produce import AnvilProduce
from idleonwikibot.repos.base import Repository
from idleonwikibot.repos.names import NameSource
from idleonwikibot.repos.places import Place


class AnvilProductionRepo(Repository[AnvilProduce]):
    """`AnvilProductionInfo`, keyed by the item produced."""

    sections = ("AnvilProductionInfo",)
    place = Place("Anvil")
    names_from = NameSource.ITEM

    def build(self) -> None:
        for index, row in enumerate(self.section()):
            try:
                produce = AnvilProduce.from_row(row, slot=index + 1)
            except ValueError as error:
                self.version.problem(f"AnvilProductionInfo row {index}: {error}")
                continue
            self.add(str(produce.item), produce)
