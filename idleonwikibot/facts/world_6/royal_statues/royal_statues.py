"""The Royal Statues' name pictures and the items statues and flairs spend."""

from __future__ import annotations

from idleonwikibot.core.extract.facts import WHOLE_FILE, Fact
from idleonwikibot.facts.world_6.royal_screens_reader import RoyalStatues
from idleonwikibot.models._core.base import Model
from idleonwikibot.repos._core.places import Place


class RoyalStatuesRecord(Model):
    """The ``royal_statues`` record."""

    font: int
    glyphs: list[str]
    restore_prefix: str
    enchant_item: str
    flair_prefix: str
    flair_column: int
    marble_drop: str

ROYAL_STATUES = Fact(
    name="royal_statues",
    at=WHOLE_FILE,
    about="the Royal Statues' name pictures and the items statues and flairs spend",
    read=RoyalStatues(),
    gives=RoyalStatuesRecord,
    place=Place("Royal Statues"),
)
