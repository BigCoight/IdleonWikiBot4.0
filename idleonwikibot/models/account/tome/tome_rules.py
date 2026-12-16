"""The Tome's bonus rules and its epilogue's shape."""

from __future__ import annotations

from idleonwikibot.models._core.base import Model
from idleonwikibot.models._core.common.scaling import Scaling
from idleonwikibot.models._core.types import Count, DisplayText, Numeric
from idleonwikibot.models.world_4.tome_epilogue.tome_epilogue_bonus import (
    TomeEpilogueBonus,
)


class TomeBonusRule(Model):
    """One of ``Summoning("TomeBonus", t)``'s answers.

    Either ``coefficient * floor((points - from_points) / step) ** power``,
    behind an account slot or an event-shop upgrade, or the value of the bubble
    whose bonus key is ``bubble``.
    """

    bonus: Count
    coefficient: Numeric | None = None
    from_points: Numeric = 0
    step: Numeric | None = None
    power: Numeric | None = None
    #: `OptionsListAccount` slot that must be 1 (the Blue or Red pages bought).
    slot: Count | None = None
    #: The event-shop upgrade that must be owned (the Golden or Singed Tome).
    upgrade: Count | None = None
    #: The Alchemy bubble whose value it is, by its bonus key (``W8``).
    bubble: str | None = None
    #: The bonus the Tome screen draws this one beside, as its multiplier.
    beside: Count | None = None
    #: The label the screen draws it with (`TomeBonusRepo`): its own, or that of the bonus it sits beside.
    label: Count = 0

    class Meta:
        hide = ("slot",)


class TomeEpilogueShape(Model):
    """Each epilogue bonus is ``max * x / (half + x)``, ``x = floor((points - from) / step) ** power``."""

    step: Numeric
    power: Numeric
    half: Numeric


class TomeRules(Model):
    """The Tome's rules, one row."""

    bonuses: list[TomeBonusRule]
    epilogue: TomeEpilogueShape
    #: The length of one nametag claim interval in seconds
    #: (``tome_nametag_reset``); ``None`` where the code was not read.
    nametag_reset_seconds: float | None = None

    def render(self) -> str:
        return f"{len(self.bonuses)} bonuses"


class TomeBubble(Model):
    """An Alchemy bubble a Tome bonus is, or whose text counts Tome Completion Points: its place, text and curve."""

    name: DisplayText
    cauldron: str
    #: Its number in its cauldron, from 1.
    number: Count
    text: DisplayText
    scaling: Scaling


class TomeEpilogueRow(TomeEpilogueBonus):
    """An epilogue bonus with the epilogue's shared shape (`TomeEpilogueShape`)."""

    step: Numeric
    power: Numeric
    half: Numeric
