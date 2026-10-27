"""The Coral Kid upgrades whose text the screen changes for a companion's owner.

The Coral Kid screen draws upgrade ``s``'s text, then, for one upgrade, swaps a
phrase when a companion is owned::

    0 == s && 1 == Companions(0) && (this._DT1 = y.replace(this._DT1, "linking_...", "unlocking_Ballthezar_..."))

The record: each swap's upgrade, companion, and the phrase and its
replacement as the game writes them.
"""

from __future__ import annotations

from typing import Any

from idleonwikibot.core.extract.facts import WHOLE_FILE, Fact, Record
from idleonwikibot.facts.shapes.anchors import Name
from idleonwikibot.facts.shapes.collect import Collect
from idleonwikibot.facts.shapes.holes import Int, Text
from idleonwikibot.models._core.base import Model

#: A swap: the upgrade drawn, the companion owned, the phrase and its replacement.
SWAP = "$_ == $upgrade && Companions($companion) == 1 && (this._DT1 = engine.replace(this._DT1, $phrase, $replacement))"


def _record(found: list[dict[str, Any]]) -> Record:
    """Each swap: the upgrade, the companion, the phrase and its replacement."""
    return {"swaps": [{name: one[name] for name in ("upgrade", "companion", "phrase", "replacement")} for one in found]}


class CoralKidSwapsRecord(Model):
    """The ``coral_kid_swaps`` record."""

    swaps: list[dict[str, object]]


#: The Coral Kid upgrades whose text changes for a companion's owner.
CORAL_KID_SWAPS = Fact(
    name="coral_kid_swaps",
    at=WHOLE_FILE,
    about="the Coral Kid upgrades whose text the screen changes for a companion's owner",
    read=Collect(
        SWAP,
        holes={"upgrade": Int(0, 999), "companion": Int(0, 999), "phrase": Text(), "replacement": Text()},
        anchor=Name("_customBlock_Companions"),
        record=_record,
    ),
    gives=CoralKidSwapsRecord,
)
