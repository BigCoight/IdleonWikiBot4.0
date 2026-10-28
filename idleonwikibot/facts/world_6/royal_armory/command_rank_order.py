"""The Royal Armory panel's text naming the order of the Command Rank's units."""

from __future__ import annotations

from idleonwikibot.core.extract.facts import WHOLE_FILE, Fact
from idleonwikibot.facts.world_6.royal_screens_reader import CommandRankOrder
from idleonwikibot.models._core.base import Model
from idleonwikibot.repos._core.places import Place


class CommandRankOrderRecord(Model):
    """The ``command_rank_order`` record."""

    upgrade: int
    text: str

COMMAND_RANK_ORDER = Fact(
    name="command_rank_order",
    at=WHOLE_FILE,
    about="the Royal Armory panel's text naming the order of the Command Rank's units",
    read=CommandRankOrder(),
    gives=CommandRankOrderRecord,
    place=Place("Royal Armory"),
)
