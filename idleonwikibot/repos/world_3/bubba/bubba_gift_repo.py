"""Bubba's gifts."""

from __future__ import annotations

from idleonwikibot.models.world_3.bubba.bubba_gift import BubbaGift
from idleonwikibot.repos._core.base import Repository
from idleonwikibot.repos._core.overrides import section_indexes
from idleonwikibot.repos._core.places import Place

#: The entries of `Spelunky` holding the gifts, in step. The game's own logic
#: annotates the third `GiftPassiveBonus`.
NAMES, DESCRIPTIONS, BONUSES = section_indexes(
    "Spelunky", "BubbaGiftNames", "BubbaGiftDescriptions", "GiftPassiveBonus"
)


class BubbaGiftRepo(Repository[BubbaGift]):
    """`Spelunky[39..41]`, keyed by the gift's name.

    Not `BubbaUpg`, which `BubbaUpgradeRepo` reads and which holds none of these.
    """

    sections = ("Spelunky",)
    place = Place("Bubba")

    def build(self) -> None:
        section = self.section()
        if len(section) <= BONUSES:
            self.version.problem(
                f"Spelunky has {len(section)} entries; Bubba's gifts were at "
                f"{NAMES} to {BONUSES}. The list's layout may have changed."
            )
            return

        names, said, bonuses = section[NAMES], section[DESCRIPTIONS], section[BONUSES]
        reach = min(len(names), len(said), len(bonuses))
        if len({len(names), len(said), len(bonuses)}) > 1:
            self.version.problem(
                f"Spelunky[{NAMES}], [{DESCRIPTIONS}] and [{BONUSES}] hold "
                f"{len(names)}, {len(said)} and {len(bonuses)} values; only the "
                f"first {reach} are read together"
            )

        for index in range(reach):
            try:
                gift = BubbaGift(
                    index=index,
                    name=names[index],
                    description=said[index],
                    bonus=bonuses[index],
                )
            except ValueError as error:
                self.version.problem(f"Spelunky[{NAMES}][{index}]: {error}")
                continue
            self.add(str(gift.name), gift)
