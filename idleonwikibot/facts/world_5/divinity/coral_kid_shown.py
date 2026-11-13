"""The multiplier the Divinity screen shows for Coral Kid's fourth upgrade, as its drawing writes it.

The screen fills the ``^`` of the upgrade's words with::

    NotateNumber(1 + (1 + CoralKidUpgBonus(3) / 100) * Divinity level / (60 + Divinity level), "MultiplierInfo")

kept as the bundle writes it (``shown``), for a repository to write with the Divinity level and the
upgrade's bonus as the page's inputs. The screen's figure is one more than the factor the minor link
bonus applies (``DivMinorBonus``, :mod:`facts.world_5.divinity.minor_link_rules`). Exactly one
multiplier the drawing notates may read the upgrade.
"""

from __future__ import annotations

from idleonwikibot.core.extract.facts import WHOLE_FILE, Fact, Record, exactly_one
from idleonwikibot.core.extract.game_values import Json
from idleonwikibot.facts.shapes.anchors import Literal
from idleonwikibot.facts.shapes.holes import Raw
from idleonwikibot.facts.shapes.pieces import Each, Pieces
from idleonwikibot.facts.shapes.values import dug, entries
from idleonwikibot.models._core.base import Model
from idleonwikibot.repos._core.places import Place

#: The upgrade's bonus as the screen's code reads it.
UPGRADE = 'm._customBlock_Thingies("CoralKidUpgBonus",3,0)'


class CoralKidShownRecord(Model):
    """The ``coral_kid_shown`` record: the screen's multiplier as the bundle writes it."""

    shown: str


def _record(holes: dict[str, Json]) -> Record:
    """The one notated multiplier that reads the upgrade.

    Raises:
        FactNotFound: If not exactly one does.
    """
    found = [one for one in (dug(each, str) for each in entries(holes, "shown")) if UPGRADE in one]
    exactly_one(found, "the notated multiplier reading Coral Kid's fourth upgrade")
    return {"shown": found[0]}


CORAL_KID_SHOWN = Fact(
    name="coral_kid_shown",
    at=WHOLE_FILE,
    about="the multiplier the Divinity screen shows for Coral Kid's fourth upgrade",
    read=Pieces(
        anchor=Literal("MultiplierInfo"),
        pieces=(Each('NotateNumber($shown, "MultiplierInfo")'),),
        holes={"shown": Raw()},
        record=_record,
    ),
    gives=CoralKidShownRecord,
    place=Place("Divinity"),
)
