"""Killroy's Skull Shop offer the shop sells only so many of a week, from its purchase screen.

The screen refuses offer 5 (ten Arcade balls) once its weekly count reaches the limit, and says so::

    5 == this._Qinfo[7] && (..., 50 <= OptionsListAccount[417] && (this._DummyText = "Hey_now!_I've_only_got_so_many",
        this._DummyText2 = "balls..._Come_back_next_week!"))
"""

from __future__ import annotations

from idleonwikibot.core.extract.facts import WHOLE_FILE, Fact, OneRow
from idleonwikibot.facts.shapes.anchors import Literal
from idleonwikibot.facts.shapes.holes import Int
from idleonwikibot.facts.shapes.pieces import Pieces
from idleonwikibot.models._core.base import Model
from idleonwikibot.repos._core.places import Place


class KillroyShopLimitRecord(Model):
    """The ``killroy_shop_limits`` record: the offer, its purchases a week, and the account slot counting them."""

    offer: int
    limit: int
    slot: int

    class Meta:
        hide = ("slot",)


KILLROY_SHOP_LIMITS = Fact(
    name="killroy_shop_limits",
    at=WHOLE_FILE,
    about="the Killroy Skull Shop offer sold only so many times a week",
    read=Pieces(
        anchor=Literal("balls..._Come_back_next_week!"),
        pieces=("$limit <= OptionsListAccount[$slot] && (this._DummyText = \"Hey_now!_I've_only_got_so_many\", $$$)",
                "$offer == this._Qinfo[7] && (this._DummyText = $_, $_)"),
        holes={"offer": Int(0, 99), "limit": Int(1, 9999), "slot": Int(0, 9999)},
    ),
    gives=KillroyShopLimitRecord,
    publish=OneRow("limits", place=Place("Killroy")),
)
