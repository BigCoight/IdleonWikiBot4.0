"""The forge's ores and oil barrels, from their items' effect columns."""

from __future__ import annotations

from idleonwikibot.models._core.definition import ConsumableBlock, ItemDefinition
from idleonwikibot.models._core.plain_values import Document
from idleonwikibot.models._core.type_gen import TypeGen
from idleonwikibot.models.world_1.forge.forge_material import ForgeOil, ForgeOre
from idleonwikibot.repos._core.base import AnyRepository, Repository
from idleonwikibot.repos._core.declared_sections import keyed_rows_of
from idleonwikibot.repos._core.places import Place
from idleonwikibot.repos.items.item_detail_repo import ITEM_SECTION_PREFIX, ItemDetailRepo

#: The forge names a bar ``<ore id>`` and this.
BAR = "Bar"


def _consumables(repo: AnyRepository, kind: TypeGen) -> dict[str, ConsumableBlock]:
    """Every item of ``kind`` with an effect block, by its id, in the game's order."""
    found: dict[str, ConsumableBlock] = {}
    for section_name in repo.resolved_sections():
        for internal_name, held in keyed_rows_of(repo.version, Document, section_name).items():
            entry = held.values
            try:
                definition = ItemDefinition.parse(internal_name, entry)
            except (KeyError, ValueError):
                continue
            if definition.detail.type_gen == kind and isinstance(definition.described, ConsumableBlock):
                found[internal_name] = definition.described
    return found


class ForgeOreRepo(Repository[ForgeOre]):
    """Every ore the forge smelts into a bar, keyed by the ore's item id.

    An ore whose bar is no item (Starlight Ore in 1.22) is not smelted and has no row.
    """

    section_prefix = ITEM_SECTION_PREFIX
    place = Place("Forge")

    details: ItemDetailRepo

    def build(self) -> None:
        ores = _consumables(self, TypeGen.bOre)
        bars = set(_bars(self))
        for item, block in ores.items():
            if item + BAR not in bars:
                continue
            bar = item + BAR
            self.add(item, ForgeOre(item=item, bar=bar, bar_name=self.details.require(bar).display_name,
                                    ores_per_bar=block.amount, seconds_per_bar=block.cooldown))


def _bars(repo: AnyRepository) -> list[str]:
    found = []
    for section_name in repo.resolved_sections():
        for internal_name, held in keyed_rows_of(repo.version, Document, section_name).items():
            try:
                definition = ItemDefinition.parse(internal_name, held.values)
            except (KeyError, ValueError):
                continue
            if definition.detail.type_gen == TypeGen.bBar:
                found.append(internal_name)
    return found


class ForgeOilRepo(Repository[ForgeOil]):
    """Every oil barrel, keyed by its item id, in the game's order."""

    section_prefix = ITEM_SECTION_PREFIX
    place = Place("Forge")

    def build(self) -> None:
        for item, block in _consumables(self, TypeGen.cOil).items():
            self.add(item, ForgeOil(item=item, effect=block.effect, boost=block.amount, consumed=block.cooldown))
