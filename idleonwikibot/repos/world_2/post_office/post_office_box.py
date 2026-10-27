"""PostOfficeBox: each Post Office box with its bonuses at the most boxes."""

from __future__ import annotations

from idleonwikibot.models.world_2.post_office.post_office_box import (
    PostOfficeBox as PostOfficeBoxModel,
)
from idleonwikibot.repos._core.combined import Combined, Join
from idleonwikibot.repos.world_2.post_office.post_office_box_cap_repo import (
    PostOfficeBoxCapRepo,
)
from idleonwikibot.repos.world_2.post_office.post_office_box_upgrade_repo import (
    PostOfficeBoxUpgradeRepo,
)


class PostOfficeBox(Combined[PostOfficeBoxModel]):
    """Each Post Office box with its bonuses at the most boxes."""

    primary = PostOfficeBoxUpgradeRepo
    joins = (Join(PostOfficeBoxCapRepo, drop=("box",)),)
