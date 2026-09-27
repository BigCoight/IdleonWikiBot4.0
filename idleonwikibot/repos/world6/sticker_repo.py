"""Farming stickers."""

from __future__ import annotations

from idleonwikibot.models.world6.sticker import Sticker
from idleonwikibot.repos.base import Repository
from idleonwikibot.repos.world6.seed_info_repo import SeedInfoRepo

#: The `Research` entries holding the stickers, one field each, by position.
NAMES, DESCRIPTIONS, VALUES = 23, 24, 25

#: The name the game gives the joke rows past the real stickers. They share it,
#: so they stay in the ordered view, where the game indexes by position, and out
#: of the keyed one, where they would collide.
PLACEHOLDER = "Nonexistent Sticker"


class StickerRepo(Repository[Sticker]):
    """`Research[23..25]` and `SeedInfo`, keyed by the sticker's name.

    **A sticker past the last seed has no seed**, which is recorded as ``None``:
    no plot can grow it. That is every `Nonexistent_Sticker` row today.
    """

    sections = ("Research",)
    category = "Worlds/6"

    seeds: SeedInfoRepo

    def build(self) -> None:
        section = self.section()
        if len(section) <= VALUES:
            self.version.problem(
                f"Research has {len(section)} entries; the stickers were at "
                f"{NAMES}-{VALUES}. The array's layout may have changed."
            )
            return
        names, descriptions, values = (
            section[entry] for entry in (NAMES, DESCRIPTIONS, VALUES)
        )
        seeds = self.seeds.as_list
        for index, name in enumerate(names):
            try:
                sticker = Sticker(
                    index=index,
                    name=name,
                    description=descriptions[index],
                    value_per_sticker=values[index],
                    seed=seeds[index].name if index < len(seeds) else None,
                )
            except (ValueError, IndexError) as error:
                self.version.problem(f"Research[{NAMES}..{VALUES}] {index}: {error}")
                continue
            self.add(str(sticker.name), sticker)

    def is_placeholder(self, key: str, value: Sticker) -> bool:
        """The joke rows named `Nonexistent_Sticker`."""
        return key == PLACEHOLDER
