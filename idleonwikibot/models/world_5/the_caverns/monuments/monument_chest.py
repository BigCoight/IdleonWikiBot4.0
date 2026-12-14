"""A monument's reward chest level, as rules a calculator writes in the player's terms."""

from __future__ import annotations

from idleonwikibot.models._core.base import Model
from idleonwikibot.models._core.rule_price import RuleFormula
from idleonwikibot.models._core.types import DisplayText, Numeric


class MonumentChest(Model):
    """One monument's chest level: the least and the most a wave's roll gives (`least`, `most`, the
    draw at its smallest and its largest), the level once raised by the bonus levels (`raised`), the
    bonus levels by the companion's bonus (`bonus_levels`), and that companion."""

    monument: str
    least: RuleFormula
    most: RuleFormula
    raised: RuleFormula
    bonus_levels: RuleFormula
    companion_name: DisplayText
    companion_bonus: Numeric
