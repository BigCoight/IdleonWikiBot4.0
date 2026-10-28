"""``Module:Breeding/data.json``: Breeding's genetics, territories and arena bonuses.

- **Genetics** (`BreedingGeneRepo`): each gene, its type, ability cooldown, and its
  fighting and secondary effects.
- **Territories** (`BreedingTerritoryFightRepo`, `MonsterRepo`): each territory's group,
  the foraging it needs, and its enemies by name with their health.
- **Arena bonuses** (`BreedingArenaBonusRepo`): each reward, in the game's order, and the round it unlocks at;
  the Crucible Mode's bonuses (1.23) are a table of their own, with the Menagerie unlock that opens the mode.
- **Mobs** and **upgrades**: the Unlockable Mobs and the Upgrade Tab, built in
  :mod:`.breeding_tables`.
- **Eggs** (`BreedingEggRarityFacts`): each rarity's EXP and power factors, its
  factor on the chance to breed the next pet, and its base chance to rise a
  rarity; the game names no rarity.
- **Hearts** (`BreedingHeartFacts`): each breedability heart, the multiplier it
  needs and the breedability that reaches it.
- **Shiny levels** (`BreedingShinyLevelFacts`): the days each shiny level needs;
  a shiny pet starts at level 1, with none.
- **Arena waves** (`BreedingInfiniteTerritoryRepo`): the fifty waves the arena
  repeats, their enemies by name and their health summed for each of the first
  four cycles.

Every table is data only: ``Module:Breeding`` lays each out (the Unlockable
Mobs a tab per world). ``territories`` is published beside the tables for
``Module:Alchemy``.
"""

from __future__ import annotations

import re
from functools import partial
from typing import Any

from idleonwikibot.core.wiki.asset_files import asset_file
from idleonwikibot.core.wiki.max_levels import max_level
from idleonwikibot.core.wiki.part import said as said_value
from idleonwikibot.core.wiki.source import Source
from idleonwikibot.core.wiki.subject import Subject, Table
from idleonwikibot.facts.world_4.breeding.pet_arena.crucible_rules import CRUCIBLE_RULES
from idleonwikibot.facts.world_7.luminous_menagerie.menagerie_max_levels import (
    SHINY_RULE,
)
from idleonwikibot.models._core.types import spaced
from idleonwikibot.repos._core.places import Place
from idleonwikibot.repos.enemies.monster_repo import MonsterRepo
from idleonwikibot.repos.world_4.breeding.breeding_egg_rarity_facts import (
    BreedingEggRarityFacts,
)
from idleonwikibot.repos.world_4.breeding.breeding_gene_repo import BreedingGeneRepo
from idleonwikibot.repos.world_4.breeding.breeding_heart_facts import BreedingHeartFacts
from idleonwikibot.repos.world_4.breeding.breeding_infinite_territory_repo import (
    BreedingInfiniteTerritoryRepo,
)
from idleonwikibot.repos.world_4.breeding.breeding_shiny_level_facts import (
    BreedingShinyLevelFacts,
)
from idleonwikibot.repos.world_4.breeding.breeding_territory_fight_repo import (
    BreedingTerritoryFightRepo,
)
from idleonwikibot.repos.world_4.breeding.pet_arena.breeding_arena_bonus_repo import (
    BreedingArenaBonusRepo,
)
from idleonwikibot.repos.world_7.luminous_menagerie.luminous_menagerie_rules import (
    MenagerieRules,
)
from idleonwikibot.repos.world_7.luminous_menagerie.menagerie_max_levels_facts import (
    MenagerieMaxLevelsFacts,
)
from idleonwikibot.repos.world_7.luminous_menagerie.menagerie_unlock_repo import (
    MenagerieUnlockRepo,
)
from idleonwikibot.subjects._core.shared import monster_name
from idleonwikibot.subjects.world_4.breeding.breeding_tables import mobs, upgrades


def _payload(source: Source) -> dict[str, Any]:
    """Breeding's genetics, territories, arena, mobs, upgrades, eggs, hearts and shiny levels."""
    monsters = source.repo(MonsterRepo)

    monster = partial(monster_name, monsters)

    return {
        "genes": [
            {
                "name": spaced(one.name),
                "type": one.ability_type.name,
                "cooldown": one.ability_cooldown,
                "fighting": spaced(one.description),
                "secondary": spaced(one.combat_description),
            }
            for _key, one in source.repo(BreedingGeneRepo).items()
        ],
        "territories": [
            {
                "group": spaced(one.battle_name),
                "forage": one.trek_req,
                "enemies": [
                    {"name": monster(enemy.id), "health": enemy.health}
                    for enemy in one.enemies
                ],
            }
            for _key, one in source.repo(BreedingTerritoryFightRepo).items()
        ],
        "arena": [
            {"rank": one.rank, "text": spaced(one.description), "round": one.round, "crucible": one.crucible}
            for one in source.repo(BreedingArenaBonusRepo).as_list
        ],
        "mobs": mobs(source),
        "upgrades": upgrades(source),
        "eggs": [
            {"rarity": one.rarity, "exp": one.exp_multiplier, "power": one.power_multiplier,
             "nextPet": one.next_pet_multiplier, "rankUp": one.rank_up_chance}
            for one in source.repo(BreedingEggRarityFacts).as_list
        ],
        "hearts": [
            {"heart": one.heart + 1, "multi": one.multi_required, "breedability": one.breedability_required}
            for one in source.repo(BreedingHeartFacts).as_list
        ],
        "shinyLevels": [{"level": 1, "days": 0}] + [
            {"level": one.level, "days": one.days_exceeded} for one in source.repo(BreedingShinyLevelFacts).as_list
        ],
        "arenaWaves": [
            {"wave": at, "enemies": [monster(enemy) for enemy in one.enemies], "health": list(one.hp_by_cycle)}
            for at, one in enumerate(source.repo(BreedingInfiniteTerritoryRepo).as_list, start=1)
        ],
    }


#: An upgrade's picture the wiki draws with its own art, by the game's sprite: an editor's crop of
#: PetUpg11, not the sprite's bytes. Every other upgrade's is the wiki file holding its sprite.
EDITORS_PICTURES = {"PetUpg11": "Grand Martial of Shinytown Icon.png"}


def upgrade_picture(sprite: str) -> str | None:
    """An upgrade's picture: the wiki's own art where it has one, else the file holding its sprite."""
    return EDITORS_PICTURES.get(sprite) or asset_file(f"assets/data/{sprite}.png") if sprite else None

#: A shiny bonus split as the game's text splits it: the amount (the word
#: holding the game's mark), then what it is.
SHINY = re.compile(r"^(\S*[{}]\S*)\s+(.*)$")


class Breeding(Subject):
    """Breeding's genetics, territories, arena, mobs, upgrades, eggs, hearts and shiny levels.

    Every table is laid out by ``Module:Breeding``; the rows are data.
    """

    place = Place("Breeding")

    genetics = Table("gene_rows", key="name")
    # A territory's name is the wiki's: a note's territory= on this table.
    territories = Table("territory_rows", key="group")
    # Territory i forages spice i (the game sets it to CookingSpice<i>).
    spices = Table("territory_rows", key="group")
    arena = Table("arena_rows", key="rank_key")
    # The Crucible Mode's bonuses (1.23): the Arena's harder second mode, a Menagerie unlock.
    crucible = Table("crucible_rows", key="rank_key", values="crucible_values")
    # A rarity's name is the wiki's: a note's egg= on this table.
    eggs = Table("egg_rows", key="rarity", pictures=("picture",))
    hearts = Table("heart_rows", key="heart", pictures=("picture",))
    shinyLevels = Table("shiny_rows", key="level")
    max_levels = Table("_no_rows", key="key", notes=False, values="max_level_values")
    arenaWaves = Table("wave_rows", key="wave")
    # A world's mobs unlock in order, each bred once the one before it is found:
    # `from` is that mob; a world's first is its note's from=.
    mobs = Table("mob_rows", key="name", pictures=("normal_file", "shiny_file"))
    # The Upgrade Tab: the Breeding level each upgrade opens at, the bot's cost
    # formulas for each currency, and its bonus: the bot's curve for the game's }.
    upgrades = Table("upgrade_rows", key="name", pictures=("picture",))

    def mob_rows(self) -> list[dict[str, Any]]:
        out = []
        for one in _payload(self.source)["mobs"]:
            shiny = one.get("shiny")
            split = SHINY.match(shiny) if shiny is not None else None
            out.append({
                "world": one["world"], "name": one["name"], "gene": one.get("gene"), "from": one.get("from"),
                "normal_file": f"{one['name']} Walking.gif", "shiny_file": f"{one['name']} Shiny.gif",
                "shiny_amount": split.group(1) if split else None, "shiny_per_level": one.get("shinyPerLevel"),
                "shiny_kind": None if shiny is None else ("split" if split else "whole"),
                "shiny_what": split.group(2) if split else shiny,
            })
        return out

    def upgrade_rows(self) -> list[dict[str, Any]]:
        out = []
        # Slot 0 is the game's "No Upgrade Selected", not an upgrade.
        for one in _payload(self.source)["upgrades"][1:]:
            curved = bool(one.get("curve") and one.get("effectText"))
            bonus = one["effectText"] if curved else one["effect"]
            unit = re.search(r"}(.*)$", one.get("effectText") or "")
            achievement = one.get("achievement")
            out.append({
                "name": one["name"], "picture": upgrade_picture(one.get("sprite") or ""),
                "unlock": one["unlock"], "max": one["max"],
                "dna": one["dna"], "dna_formula": one.get("dnaCostFormula"),
                "meal": one.get("meal"), "meal_cost": one.get("mealCost") if one.get("meal") else None,
                "meal_formula": one.get("mealCostFormula") if one.get("meal") else None,
                "meal_unit": f"x {one['meal']}" if one.get("meal") else None,
                "description": one["description"],
                "bonus_kind": None if bonus == "" else ("curve" if curved else "plain"), "effect": bonus,
                "curve": one.get("curve"), "at_max": one["atMax"],
                "bonus_formula": one.get("bonusFormula"), "bonus_unit": unit.group(1) if unit else None,
                "achievement_times": achievement["times"] if achievement else None,
                "achievement_after": f"x with the {achievement['name']} achievement: Max " if achievement else None,
                "achievement_max": achievement["atMax"] if achievement else None,
                "minehead_line": "<br/>''Max level raised by a Minehead bonus.''" if one.get("mineheadMax") else None,
            })
        return out

    def gene_rows(self) -> list[dict[str, Any]]:
        return list(_payload(self.source)["genes"])

    def territory_rows(self) -> list[dict[str, Any]]:
        """Every battle but the game's placeholder (``BRuh``), which the two
        territory tables leave out; the ``territories`` list Module:Alchemy reads
        by position keeps it."""
        placeholders = {spaced(one.battle_name) for one in self.source.repo(BreedingTerritoryFightRepo).as_list
                        if one.placeholder}
        return [one | {"health": sum(float(enemy["health"]) for enemy in one["enemies"])}
                for one in _payload(self.source)["territories"] if one["group"] not in placeholders]

    def _bonus_rows(self, crucible: bool) -> list[dict[str, Any]]:
        return [
            {key: value for key, value in one.items() if key != "crucible"}
            | {"rank_key": f"{float(one['rank']) + 1:.0f}", "reward": one["text"].replace("|", " ")}
            for one in _payload(self.source)["arena"] if bool(one["crucible"]) == crucible
        ]

    def arena_rows(self) -> list[dict[str, Any]]:
        return self._bonus_rows(False)

    def crucible_rows(self) -> list[dict[str, Any]]:
        return self._bonus_rows(True)

    def crucible_values(self) -> dict[str, Any]:
        """The Menagerie unlock the Crucible Mode needs, as the Menagerie draws it."""
        rules = self.source.repo(BreedingArenaBonusRepo).fact(CRUCIBLE_RULES)
        if rules is None:
            return {}
        unlock = self.source.repo(MenagerieUnlockRepo).by_key.get(str(rules.unlock))
        if unlock is None:
            return {}
        return {"unlock_text": str(unlock.text), "unlock_details": unlock.hover, "unlock_rank": unlock.rank}

    def egg_rows(self) -> list[dict[str, Any]]:
        return [one | {"picture": f"Egg_Rarity_{said_value(one['rarity'])}.png"} for one in _payload(self.source)["eggs"]]

    def heart_rows(self) -> list[dict[str, Any]]:
        return [one | {"picture": f"Breeding_Heart_{one['heart']}.png"} for one in _payload(self.source)["hearts"]]

    def _no_rows(self) -> list[dict[str, Any]]:
        return []

    def max_level_values(self) -> dict[str, Any]:
        """What raises the shiny level's max past its base (:mod:`core.wiki.max_levels`), where a build has it."""
        unlocks = self.source.repo(MenagerieRules).only(MenagerieMaxLevelsFacts)
        if unlocks is None or SHINY_RULE not in unlocks.rules:
            # A build before the Menagerie raises nothing: the entry is there, empty.
            return {"shiny": None}
        return {"shiny": max_level(self.source, SHINY_RULE)}

    def shiny_rows(self) -> list[dict[str, Any]]:
        return list(_payload(self.source)["shinyLevels"])

    def wave_rows(self) -> list[dict[str, Any]]:
        return list(_payload(self.source)["arenaWaves"])

    def module_keys(self) -> dict[str, Any]:
        """The territories, which ``Module:Alchemy`` reads."""
        return {"territories": _payload(self.source)["territories"]}
