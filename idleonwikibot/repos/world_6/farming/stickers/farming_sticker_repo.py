"""Farming stickers."""

from __future__ import annotations

from idleonwikibot.models._core.plain_values import Texts
from idleonwikibot.models.world_6.farming.stickers.farming_sticker import FarmingSticker
from idleonwikibot.repos._core.base import Repository
from idleonwikibot.repos._core.declared_sections import Entries
from idleonwikibot.repos._core.overrides import section_indexes
from idleonwikibot.repos._core.places import Place
from idleonwikibot.repos.world_6.farming.farming_seed_repo import FarmingSeedRepo

#: The `Research` entries holding the stickers, one field each, by position.
NAMES, DESCRIPTIONS, VALUES = section_indexes(
    "Research", "FarmingStickerNames", "FarmingStickerDescriptions", "StickerBonus"
)

#: The name the game gives the joke rows past the real stickers. They share it,
#: so they stay in the ordered view, where the game indexes by position, and out
#: of the keyed one, where they would collide.
PLACEHOLDER = "Nonexistent Sticker"


class FarmingStickerRepo(Repository[FarmingSticker]):
    """`Research[23..25]` and `SeedInfo`, keyed by the sticker's name.

    **A sticker past the last seed has no seed**, which is recorded as ``None``:
    no plot can grow it. That is every `Nonexistent_Sticker` row today.
    """

    sticker_lists = Entries(Texts, "Research", NAMES, DESCRIPTIONS, VALUES)
    place = Place("Farming", "Stickers")

    seeds: FarmingSeedRepo

    def build(self) -> None:
        found = self.sticker_lists
        if found is None:
            self.version.problem(
                f"Research has no entry {VALUES}; the stickers were at "
                f"{NAMES}-{VALUES}. The array's layout may have changed."
            )
            return
        names, descriptions, values = (one.values for one in found)
        seeds = self.seeds.as_list
        for index, name in enumerate(names):
            try:
                sticker = FarmingSticker.model_validate({
                    "index": index,
                    "name": name,
                    "description": descriptions[index],
                    "value_per_sticker": values[index],
                    "seed": seeds[index].name if index < len(seeds) else None,
                })
            except (ValueError, IndexError) as error:
                self.version.problem(f"Research[{NAMES}..{VALUES}] {index}: {error}")
                continue
            self.add(str(sticker.name), sticker)

    def is_placeholder(self, key: str, value: FarmingSticker) -> bool:
        """The joke rows named `Nonexistent_Sticker`."""
        return key == PLACEHOLDER
