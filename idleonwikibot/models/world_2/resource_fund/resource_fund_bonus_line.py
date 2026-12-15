"""A Resource Fund bonus line: what one fund's investments add up to."""

from __future__ import annotations

from idleonwikibot.models._core.base import Model
from idleonwikibot.models._core.bonus_face import BonusFace, without_marks
from idleonwikibot.models._core.types import Count, DisplayText, Numeric

#: The marks a line's words hold for its amounts.
MARKS = "{}$~^#"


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

    def bonus_face(self, slot: int | None, text: str) -> BonusFace:
        """A line by the skill its fund names; no name of its own where it names none."""
        return BonusFace(name="" if self.skill is None else str(self.skill), text=text)

    def row_label(self) -> str:
        """Its words without the marks a page fills: what tells it from a line of its fund feeding the same stat."""
        return without_marks(str(self.text), MARKS)


class ResourceFundCost(Model):
    """One cost of `ResourceFundInfo`'s cost entry: an investment of this tier takes this many of
    its resource."""

    tier: Count
    cost: Numeric

    def render(self) -> str:
        return str(self.tier)
