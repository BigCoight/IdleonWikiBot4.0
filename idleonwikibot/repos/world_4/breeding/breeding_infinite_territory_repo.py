"""The endless pet arena."""

from __future__ import annotations

from idleonwikibot.core.extract.arithmetic import real
from idleonwikibot.core.extract.evaluated import Evaluated
from idleonwikibot.core.logic.run_rule import run_rule
from idleonwikibot.facts._core.rules import RuleBranch, RuleRefused
from idleonwikibot.facts.world_4.breeding.pet_arena_rules import PET_ARENA_RULES
from idleonwikibot.models._core.plain_values import Texts, values_of
from idleonwikibot.models.world_4.breeding.breeding_infinite_territory import (
    BreedingInfiniteTerritory,
)
from idleonwikibot.models.world_4.breeding.breeding_territory_enemy import (
    ENEMY_WIDTH,
    MAX_ENEMIES,
)
from idleonwikibot.overrides.constants import bot_parameter, section_column
from idleonwikibot.repos._core.base import Repository
from idleonwikibot.repos._core.declared_sections import Section
from idleonwikibot.repos._core.places import Place

#: The column after the five enemy groups.
X1 = section_column(20)

#: How the game marks an enemy slot that holds no enemy. The arena draws an
#: enemy only when its id does not begin with this.
EMPTY_SLOT = "Mob"


#: The cycles each wave's health is given for: the wiki's four. The arena has
#: no last cycle.
CYCLES = bot_parameter(range(4), why="a bound, step or probe of the bot's own search, not a value of the game")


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
    over the wave's enemies, per cycle; ``hp_hard_by_cycle`` is the second
    arena's, which the Menagerie unlocks.
    """

    waves = Section(Texts, "TerritoryINF")
    columns_from = "TerritoryINF"
    place = Place("Breeding")

    def build(self) -> None:
        rows = values_of(self.waves)
        found = self.fact(PET_ARENA_RULES)
        rule = found.rules.health if found is not None else None
        hard = found.rules.hard_health if found is not None else None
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
                hard_health = (
                    [_health(hard, index, cycle, len(rows), [slot for slot, _ in slots]) for cycle in CYCLES]
                    if hard is not None
                    else []
                )
                wave = BreedingInfiniteTerritory.from_row(
                    row,
                    enemies=[enemy for _, enemy in slots],
                    hp_by_cycle=health,
                    hp_hard_by_cycle=hard_health,
                )
            except RuleRefused as error:
                self.refused(f"{PET_ARENA_RULES.name}", error)
                return
            except (ValueError, IndexError) as error:
                self.version.problem(f"TerritoryINF row {index}: {error}")
                continue
            self.add(str(index), wave)

    def sections_present(self) -> bool:
        """Whether the arena's list exists; a build before the facts pass has no health rule."""
        return self.version.has_section("TerritoryINF")


def _health(rule: RuleBranch, wave: int, cycle: int, rows: int, slots: list[int]) -> float:
    """The wave's enemies' health summed, at ``cycle``."""
    bindings: dict[str, Evaluated] = {
        "this": {"_DN1": wave, "_DN2": cycle, "_GenINFO": {66: wave + cycle * rows}},
        "CustomLists": {"h": {"TerritoryINF": [None] * rows}},
    }
    return sum(
        real(run_rule(rule.expression, rule.inputs, (slot,), bindings)) for slot in slots
    )
