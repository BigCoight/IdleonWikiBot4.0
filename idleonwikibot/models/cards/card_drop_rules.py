"""How often a card drops, as rules a calculator writes in the player's terms."""

from __future__ import annotations

from idleonwikibot.models._core.base import Model
from idleonwikibot.models._core.rule_price import RuleFormula


class CardHours(Model):
    """One skill's AFK screen timing a card: one in so many hours (`rule`)."""

    skill: str
    rule: RuleFormula


class CardDropRules(Model):
    """The card drop multiplier (`multi`), a card's drop table chance while it is not found
    (`unfound`) and once multiplied (`table`), the chance a kill rolls (`kill`), and each AFK
    screen's hours per card (`hours`)."""

    multi: RuleFormula
    unfound: RuleFormula
    table: RuleFormula
    kill: RuleFormula
    hours: list[CardHours]
