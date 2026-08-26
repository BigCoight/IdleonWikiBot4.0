"""One bonus a keychain can roll."""

from __future__ import annotations

from idleonwikibot.models.base import Model
from idleonwikibot.models.types import Numeric, TitleText


class KeychainBonus(Model):
    """One bonus a keychain can roll, at each of its three tiers."""

    bonus: TitleText
    lvl1: Numeric
    lvl2: Numeric
    lvl3: Numeric

    class Meta:
        leaf = True
        match_on = "bonus"

    def render(self) -> str:
        return f"+[{self.lvl1:g}, {self.lvl2:g}, {self.lvl3:g}] {self.bonus}"
