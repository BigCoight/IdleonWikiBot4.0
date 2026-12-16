"""The stats ``TotalStats`` sums over what a character wears."""

from __future__ import annotations

from enum import StrEnum

from idleonwikibot.models._core.types import spaced

#: The ``DNSM`` field ``TotalStats`` sums a worn stat into, which the stat's rule reads back.
WORN_TOTAL = "TotalStatsDN"


class WornTotal(StrEnum):
    """A ``DNSM`` total a worn stat's rule adds up, by the game's name for it.

    `WORN_TOTAL` sums the items worn in the summed slots; ``TotalStatsDN2`` the obols, which the rule
    scales on its own before adding them to `WORN_TOTAL`; the others are filled before ``TotalStats``
    runs and added into `WORN_TOTAL` once their system is on: the gallery's trophies and nametags (the
    items of the trophy and nametag slots, so no rows of their own), the Hat Rack's hats and the Cape
    Vine's capes. The stat index checks against each build that every worn stat's rule reads each.
    """

    WORN = WORN_TOTAL
    OBOLS = "TotalStatsDN2"
    TROPHIES = "GalleryTrophyBonTOT"
    NAMETAGS = "GalleryNametagBonTOT"
    HAT_RACK = "PremHatBonTOT"
    CAPE_VINE = "CapeVineBonTOT"

    @property
    def read_as(self) -> str:
        """The field the rule reads the total back through, whose stacking its rows take: the obols' own,
        every other's `WORN_TOTAL`."""
        return self.value if self is WornTotal.OBOLS else WORN_TOTAL


class WornStat(StrEnum):
    """A stat ``TotalStats(stat)`` totals over the worn items, by the game's name for it.

    A stat whose name holds ``Power`` sums the items' ``Weapon_Power`` column, each item counted for the one
    power its name or tools slot gives (`WornItemRepo`); any other sums the column of its own name. The stat
    index checks against each build that these are the ``TotalStats`` rules that read `WORN_TOTAL`.
    """

    STR = "STR"
    AGI = "AGI"
    WIS = "WIS"
    LUK = "LUK"
    DEFENCE = "Defence"
    ACCURACY = "Accuracy"
    WEAPON_POWER = "Weapon_Power"
    MINING_POWER = "Mining_Power"
    CHOPPIN_POWER = "Choppin_Power"
    FISHING_POWER = "Fishing_Power"
    CATCHING_POWER = "Catching_Power"
    TRAPPING_POWER = "Trapping_Power"
    WORSHIP_POWER = "Worship_Power"
    DUNG_POWER = "Dung_Power"

    @property
    def rule(self) -> str:
        """The stat's rule in the stat formulas (``TotalStats.STR``)."""
        return f"TotalStats.{self.value}"

    @property
    def label(self) -> str:
        """The stat as a page names it (``Weapon Power``)."""
        return spaced(self.value)

    @property
    def power(self) -> str | None:
        """For a power stat, the word before its underscore, as the game cuts it (``Mining``); else None."""
        return self.value[:self.value.index("_")] if "Power" in self.value else None
