"""The endless pet arena."""

from __future__ import annotations

from typing import Any

from idleonwikibot.core.logic.run_rule import run_rule
from idleonwikibot.models.world4.breeding_infinite_territory import (
    BreedingInfiniteTerritory,
)
from idleonwikibot.models.world4.breeding_territory_enemy import ENEMY_WIDTH, MAX_ENEMIES
from idleonwikibot.repos.base import Repository
from idleonwikibot.repos.code_facts import FACTS, code_fact
from idleonwikibot.repos.code_rules import RuleRefused

#: The column after the five enemy groups.
X1 = 20

#: How the game marks an enemy slot that holds no enemy. The arena draws an
#: enemy only when its id does not begin with this.
EMPTY_SLOT = "Mob"

#: The record holding the arena's health rule.
FACT, HEALTH = "pet_arena_rules", "health"

#: The cycles each wave's health is given for: the wiki's four. The arena has
#: no last cycle.
CYCLES = range(4)


class BreedingInfiniteTerritoryRepo(Repository[BreedingInfiniteTerritory]):
    """The endless arena: waves of up to five enemies.

    Keyed by position rather than by name, because a wave has no name -- and the
    position is what the game indexes into.

    **An id beginning `Mob` is an empty slot, whatever its health column
    holds.** Most empty slots carry the template's `HP2` and are already
    stopped at by :func:`enemies_from_row`; wave 2's third slot is `Mob3` with a
    numeric health, and reading it as an enemy puts a monster in the wave that
    the arena never draws.

    **The health the arena fights is not the shipped column**: the wave setup
    replaces it with a rule of the wave, the cycle and the enemy's slot
    (``_customblocks.pet_arena_rules``). ``hp_by_cycle`` is that rule summed
    over the wave's enemies, per cycle.
    """

    sections = ("TerritoryINF", FACTS)
    columns_from = "TerritoryINF"
    category = "Worlds/4"

    def build(self) -> None:
        rows = self.section("TerritoryINF")
        found = code_fact(self, FACT) if self.version.has_section(FACTS) else None
        rule = found["rules"][HEALTH] if found is not None else None
        for index, row in enumerate(rows):
            try:
                # Every slot the arena spawns, whatever its shipped health says.
                slots = [
                    (slot, str(row[slot * ENEMY_WIDTH]))
                    for slot in range(MAX_ENEMIES)
                    if not str(row[slot * ENEMY_WIDTH]).startswith(EMPTY_SLOT)
                ]
                health = (
                    [_health(rule, index, cycle, len(rows), [slot for slot, _ in slots]) for cycle in CYCLES]
                    if rule is not None
                    else []
                )
                wave = BreedingInfiniteTerritory(
                    enemies=[enemy for _, enemy in slots],
                    unread_column_20=row[X1],
                    hp_by_cycle=health,
                )
            except RuleRefused as error:
                self.version.problem(f"{FACT}: {error}")
                return
            except (ValueError, IndexError) as error:
                self.version.problem(f"TerritoryINF row {index}: {error}")
                continue
            self.add(str(index), wave)

    def sections_present(self) -> bool:
        """Whether the arena's list exists; a build before the facts pass has no health rule."""
        return self.version.has_section("TerritoryINF")


def _health(rule: dict[str, Any], wave: int, cycle: int, rows: int, slots: list[int]) -> float:
    """The wave's enemies' health summed, at ``cycle``."""
    bindings = {
        "this": {"_DN1": wave, "_DN2": cycle},
        "CustomLists": {"h": {"TerritoryINF": [None] * rows}},
    }
    return sum(
        float(run_rule(rule["expression"], rule["inputs"], (slot,), bindings)) for slot in slots
    )
