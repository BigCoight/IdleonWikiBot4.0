"""HatRackRules."""

from __future__ import annotations

from idleonwikibot.models._core.base import Model
from idleonwikibot.models._core.types import TitleText


class HatRackRules(Model):
    """The ``hat_rack_rules`` record: the Hat Rack's rules as its code holds them."""

    #: The map whose portal (``KillsLeft2Advance[map][0]`` at 0) turns the rack's bonuses on.
    unlock_map: int
    #: The save list of deposited hats (``Spelunk[deposited]``), whose length raises every hat's multiplier.
    deposited: int
    #: The companion whose bonus adds to the deposited count.
    companion: int
    #: The event shop upgrade that adds ``event_times`` to the count once owned.
    event_upgrade: int
    event_times: int
    #: The Minehead opponent whose bonus adds to the count.
    opponent: int
    #: The sushi whose bonus adds to the count.
    sushi: int
    #: The divisor of the count: ``1 + (hats + the others) / per``.
    per: int
    #: The stats each deposited hat gives, as the item names them.
    stats: list[str]
    #: The item type (as the item table names it) and kind the rack takes,
    #: and the craft level that marks one it never takes.
    item_type: TitleText
    kind: str
    uncraftable: int
    #: None: the rack takes every hat it finds on its own.
    auto_skipped: str | None = None
