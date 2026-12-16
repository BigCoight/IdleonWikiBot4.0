"""What Bubba's upgrade texts are filled with, read out of the game's code."""

from __future__ import annotations

from idleonwikibot.facts.world_3.bubba.bubba_fills import BUBBA_FILLS
from idleonwikibot.models._core.plain_values import Texts
from idleonwikibot.models.world_3.bubba.bubba_fills import BubbaFills
from idleonwikibot.repos._core.base import Repository
from idleonwikibot.repos._core.overrides import section_index
from idleonwikibot.repos._core.places import Place
from idleonwikibot.repos._core.section import Section

#: The one row.
ONLY = "bubba"

#: The `Spelunky` entry holding the smoke-meat multipliers.
SMOKE_MEAT = section_index("Spelunky", "SmokeMeat_Multi")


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

    sections = ("Spelunky",)
    smoke_meat = Section(Texts, "Spelunky", entry=SMOKE_MEAT, one=True, optional=True)
    columns_from = "_customblocks"
    place = Place("Bubba", plumbing=True)

    def build(self) -> None:
        found = self.fact(BUBBA_FILLS)
        if found is None:
            return
        held = self.smoke_meat
        multipliers = held.values if held is not None else []
        if not multipliers:
            self.version.problem(
                f"Spelunky has no entry {SMOKE_MEAT}; no smoke-meat multipliers"
            )
        self.add(
            ONLY,
            BubbaFills(
                pats_cap=found.pats_cap,
                happiness_most=found.happiness_most,
                happiness_half=found.happiness_half,
                discounts=found.discounts,
                smoke_meat_multipliers=[float(one) for one in multipliers],
            ),
        )
