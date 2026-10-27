"""The Compass's loose constants: which monsters drop its coins."""

from __future__ import annotations

from idleonwikibot.models._core.base import Model


class CompassRules(Model):
    """The Compass's loose constants: which monsters drop its coins.

    One row, from entries of the game's ragged lists that belong to no table of
    their own.
    """

    #: The monsters that drop a Windwalker coin once Compass bonus 5 is owned, until each is in the Compass's own list.
    coin_monsters: list[str]

    def render(self) -> str:
        return "CompassRules"
