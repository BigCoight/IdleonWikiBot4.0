"""The rows of ``overrides/tables/randolist``, typed."""

from __future__ import annotations

from typing import ClassVar

from idleonwikibot.models.plumbing.game_lists.rando_list import RandoListNames


class RandolistFile(RandoListNames):
    """``overrides/tables/randolist``."""

    stem: ClassVar[str] = "randolist"
