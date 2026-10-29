"""One bonus a keychain can roll."""

from __future__ import annotations

from idleonwikibot.models._core.base import Model
from idleonwikibot.models._core.columns import column
from idleonwikibot.models._core.types import Numeric, TitleText


class DungeonKeychainBonus(Model):
    """One bonus a keychain can roll, at each of its three tiers."""

    bonus: TitleText = column(1)
    lvl1: Numeric = column(2)
    lvl2: Numeric = column(3)
    lvl3: Numeric = column(4)

    class Meta:
        match_on = "bonus"

    def render(self) -> str:
        return f"+[{self.lvl1:g}, {self.lvl2:g}, {self.lvl3:g}] {self.bonus}"
