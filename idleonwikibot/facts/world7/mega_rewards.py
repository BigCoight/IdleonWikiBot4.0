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
from idleonwikibot.facts.shapes.one.mega import MegaRewards
from idleonwikibot.models._core.base import Model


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


MEGA_REWARDS = Fact(
    name="mega_rewards",
    at=WHOLE_FILE,
    about="the Megafeathers and Megafish the final resets give, with their descriptions",
    read=MegaRewards(),
    gives=MegaRewardsRecord,
)
