"""What Bubba's upgrade texts are filled with, read out of the game's code."""

from __future__ import annotations

from idleonwikibot.models.world7.bubba_fills import BubbaFills
from idleonwikibot.repos.base import Repository

#: What the record is filed under inside the section.
FACT = "bubba_fills"

#: The one row.
ONLY = "bubba"

#: The `Spelunky` entry holding the smoke-meat multipliers.
SMOKE_MEAT = 34


class BubbaFillsRepo(Repository[BubbaFills]):
    """The numbers Bubba's upgrade texts are filled with, from
    ``_customBlock_Bubbastuff`` and Bubba's screen: one row, ``bubba``, from the
    ``bubba_fills`` code fact.

    ``pats_cap`` caps the level term of Happi Boi's pats; ``happiness_most`` and
    ``happiness_half`` are the most Happiness Buyer Grin adds per upgrade and
    the level it reaches half of it at. ``discounts`` are the upgrades whose
    ``$`` the screen shows as a discount.

    A build extracted before the fact existed holds nothing here.
    """

    sections = ("_customblocks", "Spelunky")
    columns_from = "_customblocks"
    category = "Worlds/7"

    def build(self) -> None:
        if not self.sections_present():
            return
        found = self.section("_customblocks").get(FACT)
        if found is None:
            self.version.problem(f"{FACT} is not in _customblocks; Bubba's upgrade texts were not read")
            return
        spelunky = self.section("Spelunky")
        multipliers = spelunky[SMOKE_MEAT] if len(spelunky) > SMOKE_MEAT else []
        if not multipliers:
            self.version.problem(f"Spelunky has no entry {SMOKE_MEAT}; no smoke-meat multipliers")
        self.add(
            ONLY,
            BubbaFills(**found, smoke_meat_multipliers=[float(one) for one in multipliers]),
        )
