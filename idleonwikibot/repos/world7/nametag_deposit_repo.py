"""The Gallery's nametag multipliers by deposits."""

from __future__ import annotations

from idleonwikibot.models.world7.nametag_deposit import NametagDeposit
from idleonwikibot.repos.base import Repository
from idleonwikibot.repos.code_facts import FACTS, code_fact

FACT = "gallery_bonuses"


class NametagDepositRepo(Repository[NametagDeposit]):
    """``_customblocks.gallery_bonuses``' nametag list, keyed by deposits.

    A nametag deposited ``count`` times (``Spelunk[17]``) takes element
    ``min(4, count - 1)``; none deposited gives no bonus and has no row.
    """

    sections = (FACTS,)
    category = "Worlds/7"

    def build(self) -> None:
        found = code_fact(self, FACT)
        if found is None:
            return
        for index, multiplier in enumerate(found["nametags"]):
            row = NametagDeposit(deposited=index + 1, multiplier=multiplier)
            self.add(str(row.deposited), row)
