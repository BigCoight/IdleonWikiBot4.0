"""Construction's loose constants: the cog shelves and cog costs."""

from __future__ import annotations

from idleonwikibot.models._core.base import Model


class ConstructionRules(Model):
    """Construction's loose constants: the cog shelves and cog costs.

    One row, from entries of the game's ragged lists that belong to no table of
    their own.
    """

    #: The cog level a cog shelf accepts, per shelf of three slots from slot 96: a cog whose level exceeds it can be placed.
    cog_shelf_levels: list[float]
    #: `CogBuildReq`: tier `t` costs this times `(2 + t)` to the cogs built.
    cog_build_bases: list[float]

    def render(self) -> str:
        return "ConstructionRules"
