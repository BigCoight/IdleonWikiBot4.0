"""Sneaking floors."""

from __future__ import annotations

from idleonwikibot.models._core.plain_values import Texts, number_of, values_by_position
from idleonwikibot.models.world_6.sneaking.sneaking_floor import SneakingFloor
from idleonwikibot.models.world_6.sneaking.sneaking_loot import SneakingLoot
from idleonwikibot.repos._core.base import Repository
from idleonwikibot.repos._core.declared_sections import Section
from idleonwikibot.repos._core.overrides import section_index, section_indexes
from idleonwikibot.repos._core.places import Place
from idleonwikibot.repos.world_6.sneaking.sneaking_item_repo import SneakingItemRepo

#: The `NinjaInfo` entries holding one value per floor, by position.
BOSS_Y_OFFSET, DOOR_X_OFFSET, DOOR_HP = section_indexes(
    "NinjaInfo", "SneakingFloorBossYOffset", "SneakingFloorDoorXOffset", "DoorMaxHP"
)
DETECTION, COINS, EXP = section_indexes("NinjaInfo", "DetectionDEC", "coin", "xp")

#: The first `NinjaInfo` entry holding a loot table: floor *f*'s is `12 + f`.
FIRST_LOOT = section_index("NinjaInfo", "SneakingFloorFirstLoot")


class SneakingFloorRepo(Repository[SneakingFloor]):
    """`NinjaInfo[0..3]`, `[9..11]` and `[12 + floor]`, keyed by the floor.

    The per-floor entries share one index; the door health list fixes how many
    floors there are. A loot table is an alternating run of `NjEQ` id and
    chance, and its item names come from `SneakingItemRepo`.

    **A loot id `NjEQ` does not hold is reported and kept**, with no name: the
    floor still drops it, and leaving it out would publish a shorter loot table
    than the game's.
    """

    ninja = Section(Texts, "NinjaInfo")
    place = Place("Sneaking")

    gear: SneakingItemRepo

    def build(self) -> None:
        section = values_by_position(self.ninja)
        doors = section[DOOR_HP]
        if len(section) < FIRST_LOOT + len(doors):
            self.version.problem(
                f"NinjaInfo has {len(section)} entries, too few for {len(doors)} "
                f"floors' loot from entry {FIRST_LOOT}. The layout may have changed."
            )
            return
        for floor in range(len(doors)):
            try:
                row = SneakingFloor(
                    floor=floor,
                    door_hp=number_of(doors[floor]),
                    detection=number_of(section[DETECTION][floor]),
                    coins=number_of(section[COINS][floor]),
                    exp=number_of(section[EXP][floor]),
                    loot=self._loot(floor, section[FIRST_LOOT + floor]),
                    boss_y_offset=number_of(section[BOSS_Y_OFFSET][floor]),
                    door_x_offset=number_of(section[DOOR_X_OFFSET][floor]),
                )
            except (ValueError, IndexError) as error:
                self.version.problem(f"Sneaking floor {floor}: {error}")
                continue
            self.add(str(floor), row)

    def _loot(self, floor: int, entry: list[str]) -> list[SneakingLoot]:
        """A floor's loot table, pair by pair.

        Raises:
            ValueError: If the entry does not alternate id and chance.
        """
        where = f"NinjaInfo[{FIRST_LOOT + floor}]"
        if len(entry) % 2:
            raise ValueError(f"{where} has {len(entry)} values, not id/chance pairs")
        loot: list[SneakingLoot] = []
        for at in range(0, len(entry), 2):
            item = str(entry[at])
            known = self.gear.get(item)
            if known is None:
                self.version.problem(f"{where} drops {item!r}, which NjEQ has not got")
            loot.append(
                SneakingLoot(
                    item=item,
                    item_name=known.name if known is not None else None,
                    chance=number_of(entry[at + 1]),
                )
            )
        return loot
