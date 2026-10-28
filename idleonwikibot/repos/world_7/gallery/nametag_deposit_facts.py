"""The Gallery's nametag multipliers by deposits."""

from __future__ import annotations

from idleonwikibot.facts.world_7.gallery.gallery_bonuses import GALLERY_BONUSES
from idleonwikibot.models.world_7.gallery.nametag_deposit import NametagDeposit
from idleonwikibot.repos._core.base import Repository
from idleonwikibot.repos._core.places import Place


class NametagDepositFacts(Repository[NametagDeposit]):
    """``_customblocks.gallery_bonuses``' nametag list, keyed by deposits.

    A nametag deposited ``count`` times (``Spelunk[17]``) takes element
    ``min(4, count - 1)``; none deposited gives no bonus and has no row.
    """
    place = Place("Gallery")

    def build(self) -> None:
        found = self.fact(GALLERY_BONUSES)
        if found is None:
            return
        for index, multiplier in enumerate(found.nametags):
            row = NametagDeposit(deposited=index + 1, multiplier=multiplier)
            self.add(str(row.deposited), row)
