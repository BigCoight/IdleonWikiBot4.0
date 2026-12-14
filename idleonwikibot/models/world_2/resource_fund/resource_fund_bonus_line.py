"""A Resource Fund bonus line: what one fund's investments add up to."""

from __future__ import annotations

from idleonwikibot.models._core.base import Model
from idleonwikibot.models._core.types import Count, DisplayText, Numeric


class ResourceFundBonusLine(Model):
    """One text of a fund's `ResourceFundInfo` entry: `ResFund_BonTOT(fund, line)` totals the
    bought investments whose bonus line is this one."""

    fund: Count
    line: Count
    text: DisplayText
    #: The skill the fund's lines name (`SkillNames`), where they name one.
    skill: DisplayText | None = None

    def render(self) -> str:
        return f"{self.fund}:{self.line}"


class ResourceFundCost(Model):
    """One cost of `ResourceFundInfo`'s cost entry: an investment of this tier takes this many of
    its resource."""

    tier: Count
    cost: Numeric

    def render(self) -> str:
        return str(self.tier)
