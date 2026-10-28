"""Bonuses granted in turn by the levels of one upgrade: Orion's and Poppy's.

A branch of ``_customBlock_Summoning`` or ``_customBlock_Summoning2`` computes them,
one assignment per bonus::

    DNSM.h.OwlBonus[1] = 10*(1+LegendPTS_bonus(26)/100)*(1+Companions(51))*(1+OwlBonusAll/100)
                         *Math.max(0,Math.ceil((OptionsListAccount[255]-1)/6))

so bonus ``k`` is its base (the product's leading literal; 1 where the product
starts with the multipliers) for every ``cycle`` levels of the upgrade in the
account slot, counted from level ``k + 1``: the levels grant the bonuses in turn.
"""

from __future__ import annotations

from idleonwikibot.facts.shapes.anchors import Name
from idleonwikibot.facts.shapes.gathered import Coefficient
from idleonwikibot.facts.shapes.holes import Int, Number
from idleonwikibot.facts.shapes.pieces import Each, Pieces, Same
from idleonwikibot.models._core.base import Model


class CycledBonuses(Model):
    """One list's bonuses: the account slot of the upgrade, its cycle, and each bonus's base."""

    slot: int
    cycle: float
    bases: list[float]


def cycled_bonuses(listed: str) -> Pieces:
    """The bonuses of ``DNSM.h.<listed>``: bonus ``k`` is its base times ``ceil((slot - k) / cycle)``."""
    return Pieces(
        anchor=Name(listed),
        pieces=(
            # Every bonus reads one slot, less its own index, over one cycle.
            Same(f"DNSM.h.{listed}[$_] = max(0, ceil((OptionsListAccount[$slot] + $$$) / $cycle)) * $$$"),
            Each(f"DNSM.h.{listed}[$at] = $bases", arms="at"),
        ),
        holes={"slot": Int(), "cycle": Number(), "at": Int(), "bases": Coefficient()},
        checks=("at",),
    )
