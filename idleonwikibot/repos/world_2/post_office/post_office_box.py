"""PostOfficeBox: each Post Office box with its bonuses at the most boxes."""

from __future__ import annotations

from idleonwikibot.models._core.bonus_face import GivesASlotsCurve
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


class PostOfficeBox(Combined[PostOfficeBoxRow]):
    """Each Post Office box with its bonuses at the most boxes."""

    primary = PostOfficeBoxUpgradeRepo
    joins = (Join(PostOfficeBoxCapRepo, drop=("box",)),)
