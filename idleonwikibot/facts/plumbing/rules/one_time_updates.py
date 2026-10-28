"""The value ``DoOnceREAL`` holds after a load: the last of the game's one-time save updates.

Every load runs the updates the save has not had, each guarded by the value it sets:
``389 > DoOnceREAL && (DoOnceREAL = 389.1, ...)``. The last one's value is what every account holds
once loaded, and what a rule reading ``DoOnceREAL`` sees on a new account after its first load
(``VillagerExpREQ`` turns on Polonai's late multiplier past 247.3).
"""

from __future__ import annotations

from idleonwikibot.core.extract.facts import WHOLE_FILE, Fact, FactNotFound, Record
from idleonwikibot.core.extract.game_values import Json
from idleonwikibot.facts.shapes.anchors import Literal
from idleonwikibot.facts.shapes.collect import Collect
from idleonwikibot.facts.shapes.holes import Number
from idleonwikibot.facts.shapes.values import decimal, rows
from idleonwikibot.models._core.base import Model
from idleonwikibot.repos._core.places import Place


def _record(read: Json) -> Record:
    """The last update's value; each must set a value past the one its guard tests.

    Raises:
        FactNotFound: An update guarded by a value at or past the one it sets.
    """
    found = rows(read)
    wrong = [one for one in found if decimal(one, "value") <= decimal(one, "before")]
    if wrong:
        raise FactNotFound(f"one-time updates setting a value at or below their guard: {wrong[:3]}")
    return {"after_load": max(decimal(one, "value") for one in found)}


class OneTimeUpdatesRecord(Model):
    """The ``one_time_updates`` record."""

    #: ``DoOnceREAL`` once a load has run every update.
    after_load: float


ONE_TIME_UPDATES = Fact(
    name="one_time_updates",
    at=WHOLE_FILE,
    about="the value DoOnceREAL holds once a load has run every one-time save update",
    read=Collect("DoOnceREAL = $value", holes={"value": Number()}, anchor=Literal("DoOnceREAL"),
                 tests=(("$before > DoOnceREAL", {"before": Number()}),), record=_record),
    gives=OneTimeUpdatesRecord,
    place=Place("Rules"),
)
