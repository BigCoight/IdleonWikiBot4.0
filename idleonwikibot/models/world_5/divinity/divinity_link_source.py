"""A source that gives a god's link bonuses to a character not linked to it."""

from __future__ import annotations

from enum import StrEnum

from idleonwikibot.models._core.base import Model
from idleonwikibot.models._core.types import Count, DisplayText, Numeric


class LinkGiver(StrEnum):
    """What gives the bonuses, by the system it belongs to."""

    COMPANION = "companion"
    POCKET = "pocket"
    VOLCANO = "volcano"
    RESEARCH = "research"
    GEM_SHOP = "gemShop"
    TALENT = "talent"


class GodPick(StrEnum):
    """Which gods a source gives: every one, one the game fixes, the player's choice, or the one its level's last digit counts to."""

    EVERY = "every"
    FIXED = "fixed"
    CHOSEN = "chosen"
    LEVEL = "level"


class DivinityLinkSource(Model):
    """One source, its gods, and which of their link bonuses the game's rules give from it alone
    (``Bonus_MAJOR``, ``Bonus_Minor``)."""

    giver: LinkGiver
    #: The companion, majik, square, purchase or talent; None for the volcano, which the game does not name.
    name: DisplayText | None = None
    pick: GodPick
    #: The gods it can give, in the game's order (for `GodPick.LEVEL`, by the level's last digit from 0).
    gods: list[str]
    #: The gods it gives at once: all of `gods`, or how many of them a choice holds.
    at_once: Count
    #: The gods whose major bonus it gives, and whose minor one.
    major: list[str]
    minor: list[str]
    #: The minor bonus of another god it gives in place of the picked one's, by the picked god.
    minor_of_other: dict[str, str] = {}
    #: Whether every character has the bonuses, or only the one with the source.
    account: bool
    #: Whether a character must be linked to some god for it to count.
    needs_link: bool
    #: Its price in gems, for the Gem Shop's.
    gems: Numeric | None = None

    class Meta:
        match_on = "giver"
        title = "name"

    def render(self) -> str:
        return str(self.name or self.giver)
