"""The Armory's upgrades."""

from __future__ import annotations

from idleonwikibot.models.misc.tiered_upgrade import ArmoryUpgrade, TieredUpgrade
from idleonwikibot.repos.misc.upgrades.base import TieredUpgradeRepo


class ArmoryUpgradeRepo(TieredUpgradeRepo):
    """`ArmoryUpg`, a fourth table of the same ten columns.

    Nothing had read it. It was found by sweeping the tables no repository
    declares and noticing that its rows are the width the three levelled-upgrade
    tables already use -- a hint that happened to be right, which is not the same
    as a hint being evidence. What settled it was reading the rows: the first
    carries the tooltip marker, a base cost, a multiplier and a description, in
    the same order as the Grimoire's.
    """

    sections = ("ArmoryUpg",)
    category = "Worlds/7"
    row_model: type[TieredUpgrade] = ArmoryUpgrade
