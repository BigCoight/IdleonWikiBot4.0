"""PostOfficeBox: each Post Office box with its bonuses at the most boxes."""

from __future__ import annotations

from idleonwikibot.models._core.bonus_face import GivesASlotsCurve
from idleonwikibot.models._core.term_row import TermKey, at_slot
from idleonwikibot.models._core.types import Count, Numeric
from idleonwikibot.models.world_2.post_office.post_office_box import (
    PostOfficeBox as PostOfficeBoxModel,
)
from idleonwikibot.repos._core.combined import Combined
from idleonwikibot.repos._core.join import Join
from idleonwikibot.repos.world_2.post_office.post_office_box_cap_repo import (
    PostOfficeBoxCapRepo,
)
from idleonwikibot.repos.world_2.post_office.post_office_box_upgrade_repo import (
    PostOfficeBoxUpgradeRepo,
)


class PostOfficeBoxRow(GivesASlotsCurve, PostOfficeBoxModel):
    """A Post Office box with its bonuses at the most boxes."""

    most_boxes: Count | None = None
    at_most: list[Numeric] | None = None

    def term_keys(self) -> list[tuple[TermKey, int | None]]:
        """The keys a stat formula's term finds the box by: each bonus's key, with the bonus it names."""
        return [(one.bonus_key, at) for at, one in enumerate(self.bonuses)]

    def term_text(self, slot: int | None) -> str:
        """The words of the box's bonus ``slot``."""
        return at_slot([one.bonus for one in self.bonuses], slot)


class PostOfficeBox(Combined[PostOfficeBoxRow]):
    """Each Post Office box with its bonuses at the most boxes."""

    primary = PostOfficeBoxUpgradeRepo
    joins = (Join(PostOfficeBoxCapRepo, drop=("box",)),)
