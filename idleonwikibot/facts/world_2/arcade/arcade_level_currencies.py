"""The currency the Arcade Shop takes for a bonus's next level, from its buy code.

The shop's buy handler tests the bonus's level, then whether the account holds
the price in one ``OptionsListAccount`` counter:
``100 == ArcadeUpg[b] ? OptionsListAccount[324] >= DungeonCalc("ArcadeCost", b) && ...``
and, past it, ``101 == ArcadeUpg[b] && OptionsListAccount[625] >= ...``. The
counter tested with no level is the one every other level is paid from (75,
the gold balls).
"""

from __future__ import annotations

from idleonwikibot.core.extract.facts import WHOLE_FILE, Fact, FactNotFound, Record
from idleonwikibot.core.extract.game_values import Json
from idleonwikibot.facts.shapes.anchors import Literal
from idleonwikibot.facts.shapes.collect import Collect
from idleonwikibot.facts.shapes.holes import Int
from idleonwikibot.facts.shapes.values import rows, whole
from idleonwikibot.models._core.base import Model
from idleonwikibot.repos._core.places import Place

#: A price paid from one counter at one level, written as a branch or a guard.
_PAID = 'OptionsListAccount[$currency] >= DungeonCalc("ArcadeCost", $$$)'
PATTERNS = (
    f"$level == ArcadeUpg[$_] ? {_PAID} && $_ : $_",
    f"$level == ArcadeUpg[$_] && {_PAID} && $_",
    _PAID,
)
HOLES = {"level": Int(), "currency": Int()}


def _record(read: Json) -> Record:
    """The counter each level is paid from, and the one every other level is.

    Raises:
        FactNotFound: No level-guarded price, or not exactly one counter
            tested with no level.
    """
    found = rows(read)
    steps = {whole(one, "level"): whole(one, "currency") for one in found if "level" in one}
    base = {whole(one, "currency") for one in found if "level" not in one} - set(steps.values())
    if not steps or len(base) != 1:
        raise FactNotFound(f"the arcade's buy code names levels {steps} and base counters {sorted(base)}")
    ordered: dict[str, Json] = {str(level): currency for level, currency in sorted(steps.items())}
    return {"base": base.pop(), "steps": ordered}


class ArcadeLevelCurrenciesRecord(Model):
    """The ``arcade_level_currencies`` record."""

    #: The ``OptionsListAccount`` counter every level no step names is paid from.
    base: int
    #: The counter a level is paid from, by the level, where it is not ``base``.
    steps: dict[str, int]


ARCADE_LEVEL_CURRENCIES = Fact(
    name="arcade_level_currencies",
    at=WHOLE_FILE,
    about="the counter the Arcade Shop takes a bonus's next level from, by level",
    read=Collect(PATTERNS, holes=HOLES, anchor=Literal("ArcadeCost"), least=0, record=_record),
    gives=ArcadeLevelCurrenciesRecord,
    place=Place("Arcade"),
)
