"""The Jade Emporium's display order."""

from __future__ import annotations

from idleonwikibot.models.world6.jade_emporium_slot import JadeEmporiumSlot
from idleonwikibot.repos.base import Repository
from idleonwikibot.repos.world6.jade_upgrade_repo import JadeUpgradeRepo

#: The entry of `NinjaInfo` holding the order, one `JadeUpg` row number a place.
ORDER = 24


class JadeEmporiumOrderRepo(Repository[JadeEmporiumSlot]):
    """`NinjaInfo[24]`, keyed by position.

    Each row number is named through `JadeUpgradeRepo`'s ordered view. A
    placeholder row is kept unnamed; a number past the end of ``JadeUpg`` is
    reported and kept, unnamed.
    """

    sections = ("NinjaInfo",)
    category = "Worlds/6"

    upgrades: JadeUpgradeRepo

    def build(self) -> None:
        entries = self.section()
        if len(entries) <= ORDER:
            self.version.problem(f"NinjaInfo has no entry {ORDER}")
            return
        rows = self.upgrades.as_list
        for position, number in enumerate(entries[ORDER]):
            index = int(number)
            name = None
            if index >= len(rows):
                self.version.problem(
                    f"NinjaInfo[{ORDER}] names JadeUpg row {index}, which JadeUpg has not got"
                )
            elif not self.upgrades.is_placeholder(str(rows[index].name), rows[index]):
                name = getattr(rows[index].name, "raw", rows[index].name)
            try:
                slot = JadeEmporiumSlot(
                    position=position, upgrade_index=index, upgrade=name
                )
            except ValueError as error:
                self.version.problem(f"NinjaInfo[{ORDER}] place {position}: {error}")
                continue
            self.add(str(position), slot)
