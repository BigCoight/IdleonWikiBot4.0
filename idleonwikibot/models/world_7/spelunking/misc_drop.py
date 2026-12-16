"""One drop a broken Spelunking rock's misc drop can give."""

from __future__ import annotations

from idleonwikibot.models._core.base import Model
from idleonwikibot.models._core.rule_price import RuleFormula


class SpelunkingMiscDrop(Model):
    """A misc drop: its haul, its share of the misc drop, the shop upgrade the roll needs, and the roll's rule.

    A rock rolls the misc drop at ``chance`` (its rule, the upgrade's bonus the page's input); the drop
    is then this haul at ``share``, the chance the code's chain reaches and picks it. One per drop.
    """

    #: The haul's name, as `SpelunkingHaulRepo` keys it.
    haul: str
    #: The chance, once the misc drop rolls, that it is this haul.
    share: float
    #: The shop upgrade's name the roll needs owned.
    upgrade: str
    #: How many one drop gives.
    count: int = 1
    #: The misc drop's chance per rock.
    chance: RuleFormula

    def render(self) -> str:
        return f"{self.haul}: {self.share:g} of {self.chance.rule}, needs {self.upgrade}"
