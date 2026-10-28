"""The Miniature Soul Apparatus's bonuses, read from ``GamingStatType("MSA_Bonus")``.

The branch answers bonus ``t`` with one ``if`` each::

    if (1 == t && 1 == GamingStatType("SuperBitType", 13, 0))
        return 13 * Math.floor(waves / 10);

so a bonus is its number, the upgrade that turns it on (a Superbit, or a Jade
Emporium upgrade through ``Ninja("EmporiumBonus")``), and the expression of
the total waves (``_GenINFO[114]`` of the Rift's behaviour) it returns, stored
to be run.
"""

from __future__ import annotations

from idleonwikibot.core.extract.facts import Block, Fact
from idleonwikibot.facts.shapes.anchors import Literal
from idleonwikibot.facts.shapes.composite import OneOf
from idleonwikibot.facts.shapes.holes import Int, Raw
from idleonwikibot.facts.shapes.join import Join
from idleonwikibot.facts.shapes.pieces import Each, Pieces
from idleonwikibot.facts.shapes.rules import Parameters
from idleonwikibot.models._core.base import Model
from idleonwikibot.repos._core.places import Place

#: What gates a bonus: a block asked a key, by the gate's name.
GATE = OneOf(
    (
        ("superbit", 'GamingStatType("SuperBitType", $gate_index, $_)', {"gate_index": Int()}),
        ("emporium", 'Ninja("EmporiumBonus", $gate_index, $_)', {"gate_index": Int()}),
    ),
    key="gate",
)


class Bonus(Model):
    """One of ``MsaBonusesRecord.bonuses``."""

    index: int
    gate: str
    gate_index: int
    expression: str


class MsaBonusesRecord(Model):
    """The ``msa_bonuses`` record."""

    inputs: list[str]
    bonuses: list[Bonus]


MSA_BONUSES = Fact(
    name="msa_bonuses",
    at=Block("GamingStatType"),
    about="the Miniature Soul Apparatus's bonuses, their gates, and their rules of total waves",
    read=Join(
        {
            "inputs": Parameters(skip=1),
            "bonuses": Pieces(
                anchor=Literal("MSA_Bonus"),
                pieces=(Each("if ($index == $_ && 1 == $gate) return $expression", arms="index", into="bonuses", spread=("gate",)),),
                holes={"index": Int(), "gate": GATE, "expression": Raw()},
            ),
        },
        flat=True,
    ),
    gives=MsaBonusesRecord,
    place=Place("Gaming"),
)
