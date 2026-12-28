"""JadeEmporiumUpgrade: each Jade Emporium upgrade with its place in the shop and that place's price."""

from __future__ import annotations

from idleonwikibot.models._core.cost import Cost
from idleonwikibot.models._core.term_row import WordsInBonus
from idleonwikibot.models._core.types import Count, Numeric
from idleonwikibot.models.world_6.sneaking.jade_emporium.jade_emporium_upgrade import (
    JadeEmporiumUpgrade as JadeEmporiumUpgradeModel,
)
from idleonwikibot.repos._core.combined import Combined
from idleonwikibot.repos._core.join import Join
from idleonwikibot.repos.world_6.sneaking.jade_emporium.jade_emporium_order_repo import (
    JadeEmporiumOrderRepo,
)
from idleonwikibot.repos.world_6.sneaking.jade_emporium.jade_emporium_upgrade_repo import (
    JadeEmporiumUpgradeRepo,
)


class JadeEmporiumUpgradeRow(JadeEmporiumUpgradeModel, WordsInBonus):
    """A Jade Emporium upgrade with its place in the shop and that place's price."""

    position: Count | None = None
    price: Numeric | None = None

    class Meta(JadeEmporiumUpgradeModel.Meta):
        #: The shop charges by the place, never by the row's own two cost columns.
        hide = ("image_id", "position", "cost", "cost_multiplier")
        costs = (Cost(formula="{price}", currency="Jade Coin", label="Price"),)


class JadeEmporiumUpgrade(Combined[JadeEmporiumUpgradeRow]):
    """Each Jade Emporium upgrade with its place in the shop and that place's price."""

    primary = JadeEmporiumUpgradeRepo
    joins = (Join(JadeEmporiumOrderRepo, by="upgrade", drop=("upgrade_index", "upgrade")),)
