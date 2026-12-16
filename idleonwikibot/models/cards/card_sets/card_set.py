"""One card set's completion bonus."""

from __future__ import annotations

from typing import ClassVar

from idleonwikibot.models._core.columns import column as at
from idleonwikibot.models._core.common.level_curve import BonusCurved
from idleonwikibot.models._core.types import DisplayText, Numeric


class CardSet(BonusCurved):
    """The bonus a set gives, and how it scales with the cards' star level.

    The set's name is not in `CardSets` -- the section is bonus, scaling and an
    image filename -- so it comes from `card_sets` in
    `overrides/tables/item_tables.toml`, which `CardRepo` already uses to group cards
    into the same thirteen sets. One list, so the two cannot disagree.
    """

    name: str
    bonus: DisplayText = at(0)
    scaling: Numeric = at(1)
    #: The set's icon, as the asset catalogue names it.
    image: str = at(2)

    #: The Cards screen fills the bonus's `{` with the set's level times its scaling.
    level_times: ClassVar[str] = "scaling"

    class Meta:
        width = 3
        match_on = "name"

    def render(self) -> str:
        return f"{self.name}: {self.bonus}"
