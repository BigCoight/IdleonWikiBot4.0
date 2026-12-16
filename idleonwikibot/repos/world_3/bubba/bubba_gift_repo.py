"""Bubba's gifts."""

from __future__ import annotations

from idleonwikibot.models._core.plain_values import Texts, number_of
from idleonwikibot.models.world_3.bubba.bubba_gift import BubbaGift
from idleonwikibot.repos._core.base import Repository
from idleonwikibot.repos._core.overrides import section_indexes
from idleonwikibot.repos._core.places import Place
from idleonwikibot.repos._core.section import Section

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
    names = Section(Texts, "Spelunky", entry=NAMES, one=True, optional=True)
    descriptions = Section(Texts, "Spelunky", entry=DESCRIPTIONS, one=True, optional=True)
    bonuses = Section(Texts, "Spelunky", entry=BONUSES, one=True, optional=True)
    place = Place("Bubba")

    def build(self) -> None:
        held_names, held_said, held_bonuses = self.names, self.descriptions, self.bonuses
        if held_names is None or held_said is None or held_bonuses is None:
            self.version.problem(
                f"Spelunky has no entry {BONUSES}; Bubba's gifts were at "
                f"{NAMES} to {BONUSES}. The list's layout may have changed."
            )
            return

        names, said, bonuses = held_names.values, held_said.values, held_bonuses.values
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
                    bonus=number_of(bonuses[index]),
                )
            except ValueError as error:
                self.version.problem(f"Spelunky[{NAMES}][{index}]: {error}")
                continue
            self.add(str(gift.name), gift)
