"""A divine's minor link bonus, as rules a calculator writes in the player's terms."""

from __future__ import annotations

from idleonwikibot.models._core.base import Model
from idleonwikibot.models._core.rule_price import RuleFormula
from idleonwikibot.models._core.types import DisplayText


class MinorLink(Model):
    """The minor link bonus's rule (`applied`, ``DivMinorBonus``), the multiplier the Divinity
    screen shows for the Coral Kid upgrade it reads (`shown`, written over the rule's page inputs),
    and that upgrade's words (`upgrade`)."""

    applied: RuleFormula
    shown: str
    upgrade: DisplayText
