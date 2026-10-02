"""``Module:Breeding/data.json``: Breeding's genetics, territories and arena bonuses.

- **Genetics** (`BreedingGeneRepo`): each gene, its type, ability cooldown, and its
  fighting and secondary effects.
- **Territories** (`BreedingTerritoryFightRepo`, `MonsterRepo`): each territory's group,
  the foraging it needs, and its enemies by name with their health.
- **Arena bonuses** (`BreedingArenaBonusRepo`): each reward, in the game's order, and the round it unlocks at.
- **Mobs** and **upgrades**: the Unlockable Mobs and the Upgrade Tab, built in
  :mod:`.breeding_tables`.
"""

from __future__ import annotations

import json

from idleonwikibot.core.wiki.source import Source
from idleonwikibot.core.wiki.subjects.breeding_tables import mobs, upgrades
from idleonwikibot.core.wiki.subjects.shared import JSON_MODEL, NOTICE, DataPage
from idleonwikibot.models.types import GameText
from idleonwikibot.repos.enemy.monster_repo import MonsterRepo
from idleonwikibot.repos.world4.breeding_arena_bonus_repo import BreedingArenaBonusRepo
from idleonwikibot.repos.world4.breeding_gene_repo import BreedingGeneRepo
from idleonwikibot.repos.world4.breeding_territory_fight_repo import (
    BreedingTerritoryFightRepo,
)


def said(text: object) -> str:
    """The game's text with its underscores made spaces."""
    raw = text.raw if isinstance(text, GameText) else str(text)
    return raw.replace("_", " ")


def breeding_data(source: Source, version: str) -> DataPage:
    """Breeding's genetics, territories and arena bonuses."""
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
    }
    return DataPage(
        title="Module:Breeding/data.json",
        text=json.dumps(payload, ensure_ascii=False, indent=1) + "\n",
        content_model=JSON_MODEL,
        filename="Breeding-data.json",
    )
