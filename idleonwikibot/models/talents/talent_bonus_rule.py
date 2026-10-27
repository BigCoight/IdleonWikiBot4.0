"""What the game's code does with one talent's bonuses beyond their formula."""

from __future__ import annotations

from idleonwikibot.models._core.base import Model
from idleonwikibot.models._core.types import Count, Numeric


class TalentBound(Model):
    """Bonus ``bonus`` (1 or 2) held to at most ``most`` or at least ``least``."""

    bonus: Count
    most: Numeric | None = None
    least: Numeric | None = None


class TalentBuff(Model):
    """How long the talent's buff lasts: ``seconds``, raised by talent ``raised_by``'s bonus
    ``raised_bonus`` in percent; or the talent's own bonus ``bonus`` in seconds."""

    seconds: Numeric | None = None
    raised_by: Count | None = None
    raised_bonus: Count | None = None
    bonus: Count | None = None


class TalentCast(Model):
    """An attack a talent's cast picks, by talent id, and the chance it is picked."""

    talent: Count
    chance: Numeric


class TalentBonusRule(Model):
    """Talent ``talent``'s bounds, buff time and the attacks its cast picks."""

    talent: Count
    bounds: list[TalentBound] = []
    buff: TalentBuff | None = None
    casts: list[TalentCast] = []

    def render(self) -> str:
        return f"talent {self.talent}: {len(self.bounds)} bounds, buff {self.buff}, {len(self.casts)} casts"


class TalentTotalBonus(Model):
    """How the talent screen totals talent ``talent``'s bonus 1 in a quantity: ``log10``, ``steps`` of
    ``per``, ``linear`` per ``per`` or ``power``."""

    talent: Count
    scale: str
    per: Numeric | None = None

    def render(self) -> str:
        return f"talent {self.talent}: {self.scale} {self.per or ''}".strip()
