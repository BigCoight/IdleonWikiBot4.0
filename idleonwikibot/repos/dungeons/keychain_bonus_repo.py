"""Keychain bonuses."""

from __future__ import annotations

from idleonwikibot.models.dungeons.keychain_bonus import KeychainBonus
from idleonwikibot.models.dungeons.keychain_bonuses import KeychainBonuses
from idleonwikibot.repos.base import Repository
from idleonwikibot.repos.names import NameSource


class KeychainBonusRepo(Repository[KeychainBonuses]):
    sections = ("DungKEYCHAINS",)
    category = "Dungeon"
    names_from = NameSource.ITEM

    def build(self) -> None:
        gathered: dict[str, KeychainBonuses] = {}
        for index, row in enumerate(self.section()):
            if len(row) < 5:
                self.version.problem(f"DungKEYCHAINS row {index}: only {len(row)} columns")
                continue
            try:
                bonus = KeychainBonus(
                    bonus=row[1], lvl1=row[2], lvl2=row[3], lvl3=row[4]
                )
            except ValueError as error:
                self.version.problem(f"DungKEYCHAINS row {index}: {error}")
                continue
            entry = gathered.get(row[0])
            if entry is None:
                entry = KeychainBonuses(name=row[0], bonuses=[])
                gathered[row[0]] = entry
                self.add(entry.name, entry)
            entry.bonuses.append(bonus)
