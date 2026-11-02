"""Artifact."""

from __future__ import annotations

from idleonwikibot.models._core.base import Model
from idleonwikibot.models._core.bonus_face import BonusFace
from idleonwikibot.models._core.columns import column
from idleonwikibot.models._core.term_row import WordsInBonus
from idleonwikibot.models._core.types import Count, DisplayText, Numeric


class SailingArtifact(Model, WordsInBonus):
    """One row of the game's ArtifactInfo data."""

    name: DisplayText = column(0)
    base_bonus: Count = column(1)
    base_find_chance: Count = column(2)
    qty_bonus: Count = column(3)
    bonus: DisplayText = column(4)
    ancient_bonus: DisplayText = column(5)
    ancient_bonus_qty: Numeric = column(6)
    eldritch_bonus: DisplayText | None = column(7, default=None)
    eldritch_bonus_qty: Numeric | None = column(8, default=None)
    sovereign_bonus: DisplayText | None = column(9, default=None)
    sovereign_bonus_qty: Numeric | None = column(10, default=None)
    omnipotent_bonus: DisplayText | None = column(11, default=None)
    omnipotent_bonus_qty: Numeric | None = column(12, default=None)
    transcendent_bonus: DisplayText | None = column(13, default=None)
    transcendent_bonus_qty: Numeric | None = column(14, default=None)
    #: The seventh form, which 1.23 adds ("seventupled").
    verisimilitude_bonus: DisplayText | None = column(15, late=True, default=None)
    verisimilitude_bonus_qty: Numeric | None = column(16, late=True, default=None)

    #: The most the main bonus adds, where a rule reads it through ``min``
    #: (the ``sailing_artifact_caps`` code fact); None where none caps it. Set
    #: by the repository.
    main_cap: Numeric | None = None

    class Meta:
        width = 15
        match_on = "name"

    def render(self) -> str:
        return str(self.name)

    def bonus_face(self, slot: int | None, text: str) -> BonusFace:
        """The row's bonus, a fixed amount written as it is."""
        return BonusFace(name=str(self.name), text=text, fixed=self.qty_bonus, fixed_raw=True)
