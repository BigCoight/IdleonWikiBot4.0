"""The rewards Orion's and Poppy's final resets give: Megafeathers and Megafish.

Each screen keeps its rewards as two strings pushed onto the actor's own list,
the names joined by commas and the descriptions by ``|``::

    this._GenINFO.push(-1),
    this._GenINFO.push("Maple,Amethyst,Frostraven,..."),
    this._GenINFO.push("Multiplies_all_Feather_generation_by_10x...|Boosts_all_of_Orion's..."),

and draws a reward's name as the entry of the names list plus its kind::

    this._DT1=(""+h.string(this._GenINFO[6])).split(",")[0|c.asNumber(this._GenINFO[5])]+"_Megafeather"

so the names list is the one the ``"_Megafeather"`` drawing splits, found by
counting the method's ``this._GenINFO.push`` calls, and the descriptions are the
entry pushed after it, which the same behaviour splits by ``|`` into as many.

The last reward repeats. Its description's ``{`` is filled from the number of
final resets made, in an account slot::

    this._DT1=y.replace(this._DT1,"{",""+Math.round(10*(6+.5*(c.asNumber(OptionsListAccount[262])-10)))/10)

so it is ``first`` at ``from`` resets and ``step`` more for each reset after.
"""

from __future__ import annotations

from pydantic import Field, RootModel

from idleonwikibot.core.extract.facts import WHOLE_FILE, Fact
from idleonwikibot.facts.shapes.anchors import Literal, Screen
from idleonwikibot.facts.shapes.holes import Int, Number, Text
from idleonwikibot.facts.shapes.join import Join
from idleonwikibot.facts.shapes.pieces import Pieces
from idleonwikibot.facts.shapes.scratch import Pushed
from idleonwikibot.models._core.base import Model
from idleonwikibot.repos._core.places import Place


class MegaRepeat(Model):
    """How the last reward repeats: from ``first``, every ``step``, counted in ``slot``."""

    first: int | float
    step: int | float
    from_: int = Field(alias="from")
    slot: int


class MegaScreen(Model):
    """One owner's rewards: their names and descriptions, in order."""

    kind: str
    names: list[str]
    descriptions: list[str]
    repeat: MegaRepeat | None = None


class MegaRewardsRecord(RootModel[dict[str, MegaScreen]]):
    """The ``mega_rewards`` record: each owner's screen, by owner."""


def _screen(kind: str) -> Pieces:
    """One owner's screen: the names list its drawing of ``kind`` splits by
    commas, the descriptions pushed after it, and how the last one repeats."""
    return Pieces(
        (
            # The name drawn, and the fill of the last reward's description after it.
            '$_ ? $_ : this._DT1 = ("" + this._GenINFO[$names]).split(",")[$_] + $kind, $$$, this._DT1 = engine.replace('
            'this._DT1, "{", "" + round(10 * ($first + $step * (OptionsListAccount[$slot] - $from))) / 10)',
            # The descriptions are the entry pushed right after the names.
            '("" + this._GenINFO[$descriptions]).split(",")[$_] + $kind',
        ),
        {
            "kind": Text(choices=(kind,), prefix="_"),
            "names": Pushed(split=","),
            "descriptions": Pushed(split="|", shift=1),
            "first": Number(), "step": Number(), "from": Int(), "slot": Int(),
        },
        anchor=Screen((Literal(kind),)),
        layout={"repeat": ("first", "step", "from", "slot")},
        as_long=(("names", "descriptions"),),
    )


MEGA_REWARDS = Fact(
    name="mega_rewards",
    at=WHOLE_FILE,
    about="the Megafeathers and Megafish the final resets give, with their descriptions",
    read=Join({"orion": _screen("_Megafeather"), "poppy": _screen("_Megafish")}),
    gives=MegaRewardsRecord,
    place=Place("Orion"),
)
