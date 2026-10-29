"""Keychain bonuses."""

from __future__ import annotations

from idleonwikibot.models._core.plain_values import Texts
from idleonwikibot.models.world_1.dungeons.keychains.dungeon_keychain_bonus import (
    DungeonKeychainBonus,
)
from idleonwikibot.models.world_1.dungeons.keychains.dungeon_keychain_bonuses import (
    DungeonKeychainBonuses,
)
from idleonwikibot.repos._core.base import Repository
from idleonwikibot.repos._core.declared_sections import Section
from idleonwikibot.repos._core.names import NameSource
from idleonwikibot.repos._core.places import Place
from idleonwikibot.repos.plumbing.game_lists.rando_list_repo import listed

#: The `RANDOlist` entries listing, per keychain tier, the `DungKEYCHAINS` rows
#: its keychains roll their bonuses from, by their names in
#: `overrides/tables/randolist.toml`.
TIERS = ("id_t1_keychains", "id_t2_keychains", "id_t3_keychains")


class DungeonKeychainBonusRepo(Repository[DungeonKeychainBonuses]):
    """`DungKEYCHAINS`, gathered by keychain, with each keychain's tier.

    Generating a tier-`n` keychain draws both its bonuses from the rows
    `RANDOlist[44 + n]` lists by row (`keychainn`); the three lists are
    disjoint, and a keychain's rows all sit in one of them.
    """

    rows = Section(Texts, "DungKEYCHAINS")
    place = Place("Dungeons", "Keychains")
    names_from = NameSource.ITEM

    def build(self) -> None:
        tier_of: dict[int, int] = {}
        for tier, listing in enumerate(TIERS, start=1):
            for one in listed(self, listing) or []:
                tier_of.setdefault(int(one), tier)
        gathered: dict[str, DungeonKeychainBonuses] = {}
        for index, keychain in self.rows.items():
            row = keychain.values
            if len(row) < 5:
                self.version.problem(f"DungKEYCHAINS row {index}: only {len(row)} columns")
                continue
            try:
                bonus = DungeonKeychainBonus.model_validate(
                    {"bonus": row[1], "lvl1": row[2], "lvl2": row[3], "lvl3": row[4]}
                )
            except ValueError as error:
                self.version.problem(f"DungKEYCHAINS row {index}: {error}")
                continue
            entry = gathered.get(row[0])
            if entry is None:
                entry = DungeonKeychainBonuses(
                    name=row[0], bonuses=[], tier=tier_of.get(index)
                )
                gathered[row[0]] = entry
                self.add(entry.name, entry)
            if entry.tier != tier_of.get(index):
                self.version.problem(
                    f"DungKEYCHAINS row {index} ({row[0]}) is in tier "
                    f"{tier_of.get(index)}, its keychain's first row in {entry.tier}"
                )
            entry.bonuses.append(bonus)
