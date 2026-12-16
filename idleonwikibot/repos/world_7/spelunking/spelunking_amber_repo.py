"""The spelunking amber ladder."""

from __future__ import annotations

import re

from idleonwikibot.models.world_7.spelunking.amber import SpelunkingAmber
from idleonwikibot.repos._core.base import Repository
from idleonwikibot.repos._core.overrides import load
from idleonwikibot.repos._core.places import Place
from idleonwikibot.repos.world_7.spelunking.spelunking_shop.spelunking_upgrade_repo import (
    SpelunkingUpgradeRepo,
)

#: The colour an unlocking upgrade names, as in `Blue Amber Exclusivity
#: Agreement`. Matched on the upgrade's own words rather than assigned.
COLOUR = re.compile(r"\b(\w+)\s+Amber\b")


class SpelunkingAmberRepo(Repository[SpelunkingAmber]):
    """The five amber tiers, keyed by tier.

    The ladder is not in the game's data. `AmberDenominator` is a branch in its
    code -- own upgrade 66 and amber is worth 1e36, own 51 and it is 1e21, and
    so on down to 1 -- so `overrides/tables/spelunking_amber.toml` carries what
    that branch says, with the expression quoted in its header.

    **What the override does not carry is the colour.** Each rung names its own
    through the upgrade that unlocks it, so the colour is read off
    `SpelunkingUpgradeRepo` rather than written down twice.

    **A renumbered shop is caught here.** The override addresses an upgrade by
    its position, and a patch that inserts one would silently move every tier
    onto the wrong upgrade. So the upgrade a tier lands on has to name an amber:
    if it does not, the tier is refused and said out loud rather than published
    against whatever now sits at that index.
    """

    sections = ("SpelunkUpg",)
    place = Place("Spelunking", plumbing=True)

    upgrades: SpelunkingUpgradeRepo

    def build(self) -> None:
        shop = self.upgrades.as_list
        for entry in load("spelunking_amber").get("tier", []):
            tier = int(entry["index"])
            at = entry.get("unlocked_by")
            colour, named = "", ""
            if at is not None:
                position = int(at)
                if position >= len(shop):
                    self.version.problem(
                        f"amber tier {tier} is unlocked by shop upgrade "
                        f"{position} and the shop holds {len(shop)}"
                    )
                    continue
                one = shop[position]
                found = COLOUR.search(str(one.name))
                if found is None:
                    self.version.problem(
                        f"amber tier {tier} is unlocked by shop upgrade "
                        f"{position}, which is {str(one.name)!r} and names no "
                        f"amber; the shop's order has moved"
                    )
                    continue
                colour, named = found.group(1), str(one.name)
            self.add(
                str(tier),
                SpelunkingAmber(
                    tier=tier,
                    denominator=entry["denominator"],
                    colour=colour,
                    unlocked_by=named,
                ),
            )
