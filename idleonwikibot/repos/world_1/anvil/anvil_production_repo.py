"""What the anvil produces."""

from __future__ import annotations

from idleonwikibot.models.world_1.anvil.anvil_produce import AnvilProduce
from idleonwikibot.repos._core.base import Repository
from idleonwikibot.repos._core.names import NameSource
from idleonwikibot.repos._core.overrides import is_placeholder
from idleonwikibot.repos._core.places import Place


class AnvilProductionRepo(Repository[AnvilProduce]):
    """`AnvilProductionInfo`, keyed by the item produced."""

    sections = ("AnvilProductionInfo",)
    place = Place("Anvil")
    names_from = NameSource.ITEM

    def is_placeholder(self, key: str, value: AnvilProduce) -> bool:
        """Padding here is named by its item: the slots past the last product make
        an item the game names ``Filler``, at level 999."""
        return is_placeholder(str(value.display_name or "")) or is_placeholder(key)

    def build(self) -> None:
        for index, row in enumerate(self.section()):
            try:
                produce = AnvilProduce.from_row(row, slot=index + 1)
            except ValueError as error:
                self.version.problem(f"AnvilProductionInfo row {index}: {error}")
                continue
            self.add(str(produce.item), produce)
