"""CapeVineRules."""

from __future__ import annotations

from idleonwikibot.models._core.base import Model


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
    #: The stats each deposited cape gives, as the item names them.
    stats: list[str]
    #: The class level the next golden vine asks: ``level_base + level_step * bought``.
    level_base: int
    level_step: int
    #: The cape the vine does not take on its own from the found list.
    auto_skipped: str
    #: The item kind the vine takes.
    kind: str
    #: The craft level that marks an item the vine never takes.
    uncraftable: int
