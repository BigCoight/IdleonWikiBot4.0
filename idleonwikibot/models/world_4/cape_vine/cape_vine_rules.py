"""CapeVineRules."""

from __future__ import annotations

from idleonwikibot.models._core.base import Model
from idleonwikibot.models._core.types import TitleText


class CapeVineRules(Model):
    """The ``cape_vine_rules`` record: the Cape Vine's rules as its code holds them."""

    #: The map whose portal (``KillsLeft2Advance[map][0]`` at 0) turns the vine's bonuses on.
    unlock_map: int
    #: The save list of deposited capes (``Spelunk[deposited]``), whose length raises every cape's multiplier.
    deposited: int
    #: The companion whose bonus adds to the deposited count.
    companion: int
    #: The divisor of that count: ``1 + (capes + companion) / per``.
    per: int
    #: What a cape off a golden vine gets of the multiplier.
    plain: float
    #: Golden vines every account starts with.
    golden_start: int
    #: The account option counting golden vines bought (``OptionsListAccount[slot]``).
    bought_slot: int
    #: Golden vines the bundle adds.
    bundle_vines: int
    #: The bundle that adds them (``BundlesReceived``).
    bundle: str
    #: The event shop upgrade whose purchase adds one golden vine; None where the build has none.
    event_shop_vine: int | None = None
    #: The stats each deposited cape gives, as the item names them.
    stats: list[str]
    #: The total the vine's bonuses add into, as the code names it.
    total: str
    #: The total each deposited cape's stat is set from: the vine's own ``total`` where the capes'
    #: stats add up, another where each cape's stat replaces the last one's.
    stat_start: str
    #: The class level the next golden vine asks: ``level_base + level_step * bought``.
    level_base: int
    level_step: int
    #: The cape the vine does not take on its own from the found list.
    auto_skipped: str
    #: The item kind the vine takes.
    kind: str
    #: The item type the vine asks; None, for it asks only the kind.
    item_type: TitleText | None = None
    #: The craft level that marks an item the vine never takes.
    uncraftable: int

    class Meta:
        hide = ("bought_slot",)

    @property
    def stats_add_up(self) -> bool:
        """Whether every deposited cape's stats count, not only the last one's."""
        return self.stat_start == self.total
