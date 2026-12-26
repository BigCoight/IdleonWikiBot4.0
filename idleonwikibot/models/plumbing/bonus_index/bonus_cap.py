"""A place the game's code holds bonuses back, and the bonuses it counts there."""

from __future__ import annotations

from enum import StrEnum
from typing import Literal

from idleonwikibot.models._core.base import Model
from idleonwikibot.models.plumbing.bonus_index.stat_bonus import StatBonusGrant


class CapHolds(StrEnum):
    """What a cap holds back."""

    #: One bonus, read alone.
    One = "one"
    #: Several values added up.
    Sum = "sum"
    #: Several values multiplied together.
    Product = "product"


class CappedBonus(Model):
    """One bonus a capped expression reads: the row, as a stat's grant names it, and how much of it counts."""

    grant: StatBonusGrant
    #: The most of the bonus that counts, in its own units, with the other values at nothing (at 1
    #: where it only multiplies them); None where it alone never meets the cap.
    counted: float | None = None

    def render(self) -> str:
        return self.grant.render()


class BonusCap(Model):
    """``min(cap, code)`` or ``max(cap, code)`` where the code reads a bonus the cap holds back."""

    bound: Literal["min", "max"]
    #: The cap, in the units of the code around it; where other bonuses raise it, the cap without them.
    cap: float
    #: The capped code, its locals and modules named the same on every build.
    code: str
    holds: CapHolds
    bonuses: list[CappedBonus]
    #: The bonuses that raise the cap, each with how much of it takes the cap to ``raised_to``.
    raised_by: list[CappedBonus] = []
    #: The most those raise it to, all together; None where nothing stops them.
    raised_to: float | None = None
    #: What else the code counts toward the cap: the player's progress, or a value no row of the game's names.
    others: list[str] = []

    class Meta:
        match_on = "code"
        hide = ("code", "others")

    @property
    def asks_only(self) -> bool:
        """Whether the code asks only if the bonus is held (``min(1, bonus)``)."""
        return self.holds is CapHolds.One and self.cap == 1 and all(one.counted == 1 for one in self.bonuses)

    def render(self) -> str:
        return f"{self.bound}({self.cap:g}, {self.code})"
