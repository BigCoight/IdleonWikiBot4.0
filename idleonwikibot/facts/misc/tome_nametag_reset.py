"""How long the Tome's nametag claim lasts, as the game's code counts it.

    a.engine.getGameAttribute("OptionsListAccount")[448]=Math.floor(
        c.asNumber(a.engine.getGameAttribute("TimeAway").h.GlobalTime)/2628e3)

so the claim resets when ``floor(seconds since 1970 / seconds)`` moves on: the
interval ``n`` starts at ``n * seconds`` (UTC).
"""

from __future__ import annotations

from typing import Any

from idleonwikibot.core.extract.facts import WHOLE_FILE, Fact, Record
from idleonwikibot.facts.shapes.anchors import Literal
from idleonwikibot.facts.shapes.holes import Number
from idleonwikibot.facts.shapes.pieces import Pieces
from idleonwikibot.models._core.base import Model


def _record(holes: dict[str, Any]) -> Record:
    return {"seconds": holes["seconds"]}


class TomeNametagResetRecord(Model):
    """The ``tome_nametag_reset`` record: the length of one claim interval."""

    seconds: float


TOME_NAMETAG_RESET = Fact(
    name="tome_nametag_reset",
    at=WHOLE_FILE,
    about="the length of the Tome's nametag claim interval",
    read=Pieces(
        anchor=Literal("TimeAway"),
        pieces=("OptionsListAccount[448] = floor(TimeAway.h.GlobalTime / $seconds)",),
        holes={"seconds": Number(1, 1e9)},
        record=_record,
    ),
    gives=TomeNametagResetRecord,
)
