"""``Module:Breeding/data.json``: Breeding's genetics, territories and arena bonuses.

- **Genetics** (`BreedingGeneRepo`): each gene, its type, ability cooldown, and its
  fighting and secondary effects.
- **Territories** (`BreedingTerritoryFightRepo`, `MonsterRepo`): each territory's group,
  the foraging it needs, and its enemies by name with their health.
- **Arena bonuses** (`BreedingArenaBonusRepo`): each reward, in the game's order, and the round it unlocks at.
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
"""

from __future__ import annotations

import json

from idleonwikibot.core.wiki.source import Source
from idleonwikibot.core.wiki.subjects.breeding_tables import mobs, upgrades
from idleonwikibot.core.wiki.subjects.shared import JSON_MODEL, NOTICE, DataPage
from idleonwikibot.models.types import GameText
from idleonwikibot.repos.enemy.monster_repo import MonsterRepo
from idleonwikibot.repos.world4.breeding_arena_bonus_repo import BreedingArenaBonusRepo
from idleonwikibot.repos.world4.breeding_egg_rarity_facts import BreedingEggRarityFacts
from idleonwikibot.repos.world4.breeding_gene_repo import BreedingGeneRepo
from idleonwikibot.repos.world4.breeding_heart_facts import BreedingHeartFacts
from idleonwikibot.repos.world4.breeding_infinite_territory_repo import (
    BreedingInfiniteTerritoryRepo,
)
from idleonwikibot.repos.world4.breeding_shiny_level_facts import BreedingShinyLevelFacts
from idleonwikibot.repos.world4.breeding_territory_fight_repo import (
    BreedingTerritoryFightRepo,
)


def said(text: object) -> str:
    """The game's text with its underscores made spaces."""
    raw = text.raw if isinstance(text, GameText) else str(text)
    return raw.replace("_", " ")


def breeding_data(source: Source, version: str) -> DataPage:
    """Breeding's genetics, territories, arena, mobs, upgrades, eggs, hearts and shiny levels."""
    monsters = source.repo(MonsterRepo)

    def monster(key: str) -> str:
        one = monsters.get(key)
        return said(one.name) if one is not None else key

    payload = {
        "_generated": {"by": "IdleonWikiBot", "from": version, "notice": NOTICE},
        "genes": [
            {
                "name": said(one.name),
                "type": one.ability_type.name,
                "cooldown": one.ability_cooldown,
                "fighting": said(one.description),
                "secondary": said(one.combat_description),
            }
            for _key, one in source.repo(BreedingGeneRepo).items()
        ],
        "territories": [
            {
                "group": said(one.battle_name),
                "forage": one.trek_req,
                "enemies": [
                    {"name": monster(enemy.id), "health": enemy.health}
                    for enemy in one.enemies
                ],
            }
            for _key, one in source.repo(BreedingTerritoryFightRepo).items()
        ],
        "arena": [
            {"rank": one.rank, "text": said(one.description), "round": one.round}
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
    return DataPage(
        title="Module:Breeding/data.json",
        text=json.dumps(payload, ensure_ascii=False, indent=1) + "\n",
        content_model=JSON_MODEL,
        filename="Breeding-data.json",
    )
