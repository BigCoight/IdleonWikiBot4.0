"""The rows of ``overrides/tables/randolisto2``, typed."""

from __future__ import annotations

from typing import ClassVar

from idleonwikibot.models.plumbing.game_lists.rando_list import RandoListNames


class Randolisto2File(RandoListNames):
    """``overrides/tables/randolisto2``."""

    stem: ClassVar[str] = "randolisto2"
