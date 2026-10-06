"""``Module:Breeding/data.json``: Breeding's genetics, territories and arena bonuses.

- **Genetics** (`BreedingGeneRepo`): each gene, its type, ability cooldown, and its
  fighting and secondary effects.
- **Territories** (`BreedingTerritoryFightRepo`, `MonsterRepo`): each territory's group,
  the foraging it needs, and its enemies by name with their health.
- **Arena bonuses** (`BreedingArenaBonusRepo`): each reward, in the game's order, and the round it unlocks at.
- **Mobs** and **upgrades**: the Unlockable Mobs and the Upgrade Tab, built in
  :mod:`.breeding_tables`.
- **Eggs** (`BreedingEggRarityRepo`): each rarity's EXP and power factors, its
  factor on the chance to breed the next pet, and its base chance to rise a
  rarity; the game names no rarity.
- **Hearts** (`BreedingHeartRepo`): each breedability heart, the multiplier it
  needs and the breedability that reaches it.
- **Shiny levels** (`BreedingShinyLevelRepo`): the days each shiny level needs;
  a shiny pet starts at level 1, with none.
- **Arena waves** (`BreedingInfiniteTerritoryRepo`): the fifty waves the arena
  repeats, their enemies by name and their health summed for each of the first
  four cycles.

The Unlockable Mobs (a tab per world) and the Upgrade Tab stay drawn by
``Module:Breeding``. The keys the unconverted module reads are published
beside the declared tables until nothing reads them.
"""

from __future__ import annotations

import math
from typing import Any

from idleonwikibot.core.wiki import columns as col
from idleonwikibot.core.wiki.columns import Noted
from idleonwikibot.core.wiki.source import Source
from idleonwikibot.core.wiki.subject import Subject, Table
from idleonwikibot.models.types import GameText
from idleonwikibot.repos.enemy.monster_repo import MonsterRepo
from idleonwikibot.repos.world4.breeding_arena_bonus_repo import BreedingArenaBonusRepo
from idleonwikibot.repos.world4.breeding_egg_rarity_repo import BreedingEggRarityRepo
from idleonwikibot.repos.world4.breeding_gene_repo import BreedingGeneRepo
from idleonwikibot.repos.world4.breeding_heart_repo import BreedingHeartRepo
from idleonwikibot.repos.world4.breeding_infinite_territory_repo import (
    BreedingInfiniteTerritoryRepo,
)
from idleonwikibot.repos.world4.breeding_shiny_level_repo import BreedingShinyLevelRepo
from idleonwikibot.repos.world4.breeding_territory_fight_repo import (
    BreedingTerritoryFightRepo,
)
from idleonwikibot.subjects.breeding_tables import mobs, upgrades


def said(text: object) -> str:
    """The game's text with its underscores made spaces."""
    raw = text.raw if isinstance(text, GameText) else str(text)
    return raw.replace("_", " ")


def _payload(source: Source) -> dict[str, Any]:
    """Breeding's genetics, territories, arena, mobs, upgrades, eggs, hearts and shiny levels."""
    monsters = source.repo(MonsterRepo)

    def monster(key: str) -> str:
        one = monsters.get(key)
        return said(one.name) if one is not None else key

    return {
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
            for one in source.repo(BreedingEggRarityRepo).as_list
        ],
        "hearts": [
            {"heart": one.heart + 1, "multi": one.multi_required, "breedability": one.breedability_required}
            for one in source.repo(BreedingHeartRepo).as_list
        ],
        "shinyLevels": [{"level": 1, "days": 0}] + [
            {"level": one.level, "days": one.days_exceeded} for one in source.repo(BreedingShinyLevelRepo).as_list
        ],
        "arenaWaves": [
            {"wave": at, "enemies": [monster(enemy) for enemy in one.enemies], "health": list(one.hp_by_cycle)}
            for at, one in enumerate(source.repo(BreedingInfiniteTerritoryRepo).as_list, start=1)
        ],
    }


#: The game's gene types, as the wiki names them. The fourth type (Shiny's) has
#: no name anyone has settled on, and is a dash.
TYPES = {"Red": "Fighter", "Green": "Forager", "Special": "Special", "Unsure": "&mdash;"}


def times(value: float) -> str:
    """A multiplier: to two decimals below 100 (1.25x), whole and grouped from 100 (1,379x)."""
    if value >= 100:
        return f"{math.floor(value + 0.5):,}x"
    return f"{value:.2f}".rstrip("0").rstrip(".") + "x"


class Breeding(Subject):
    """Breeding's genetics, territories, arena, eggs, hearts and shiny levels; the mobs and upgrades stay
    drawn by ``Module:Breeding``."""

    genetics = Table(
        "gene_rows", key="name", caption="Genetics", sortable=True, collapsible=True,
        columns=[
            col.template('style="min-width:160px;"|Genetic', "Icons", "{name} Genetics", id="genetic", text="{name}"),
            col.plain("Type", "type_shown", id="type"),
            col.amount("Cooldown", "cooldown"),
            col.text("Genetic Effects", "fighting", id="effects", before="'''Fighting/Primary: '''",
                     then=[col.text(field="secondary", before="<br/>'''Secondary: '''")]),
        ],
    )
    # A territory's name is the wiki's: a note's territory= on this table.
    territories = Table(
        "territory_rows", key="group", caption="Territory Fights", collapsed=True,
        columns=[
            col.note("Territory Name", id="territory"),
            col.plain("Group Name", "group"),
            col.amount("Total Health", "health"),
            col.plain("Enemies", "enemy_names", id="enemies"),
        ],
    )
    # Territory i forages spice i (the game sets it to CookingSpice<i>); the spice
    # and its picture are named after the territory's note.
    spices = Table(
        "territory_rows", key="group", caption="Territory & Spices", collapsed=True,
        columns=[
            col.plain("Territory Name", id="territory", noted=Noted("territory", table="territories")),
            col.amount("Forage Amount", "forage"),
            col.picture("Foraged Spice", file=lambda row: "", id="spice",
                        noted=Noted("territory", table="territories", format="{} Spice.png"),
                        then=[col.plain(noted=Noted("territory", table="territories", format="{} Spice"),
                                        before=" ")]),
        ],
    )
    arena = Table(
        "arena_rows", key="rank_key", caption="Arena Bonuses",
        columns=[
            col.amount("Rounds Defeated", "round", id="rounds", empty=""),
            # The game writes these in capitals, a bar for a line break.
            col.name("Reward Unlocked", "reward"),
        ],
    )
    # A rarity's name is the wiki's: a note's egg= on this table.
    eggs = Table(
        "egg_rows", key="rarity", caption="Egg Rarity", collapsible=True,
        columns=[
            col.picture("Egg", file="Egg_Rarity_{rarity}.png", id="rarity", link=False,
                        then=[col.plain(field="rarity_name", noted=Noted("egg"), before=" ")]),
            col.number("Base Exp", "exp", format="%.2f"),
            col.plain("Mob Power Cap", "power_times", id="power"),
            col.plain("Next Mob Chance", "next_times", id="nextPet"),
            col.chance("Chance To Rank Up", "rank_up", id="rankUp"),
        ],
    )
    hearts = Table(
        "heart_rows", key="heart", caption="Breedability", form="table", collapsible=True,
        columns=[
            col.picture("Image", file="Breeding_Heart_{heart}.png", id="image"),
            col.number("Heart", "heart", format="%d"),
            col.number("Multi Required", "multi", format="%.2f"),
            col.amount("Days to Obtain", "breedability"),
        ],
    )
    shinyLevels = Table(
        "shiny_rows", key="level", caption="Shiny Mobs", per_row=5,
        columns=[col.number("Level", "level", format="%d"), col.amount("Days to Obtain", "days")],
    )
    arenaWaves = Table(
        "wave_rows", key="wave", caption="Pet Arena First 200 Waves", head=False,
        class_name="wikitable mw-collapsed mw-collapsible",
        head_rows=["!rowspan='2'|Wave!!rowspan='2'|Enemies!!colspan='4'|Wave Adjusted HP Totals",
                   "!+0!!+50!!+100!!+150"],
        columns=[
            col.number(None, "wave", format="%d"),
            col.plain(None, "enemy_names", id="enemies"),
            col.spread("health", heads=["+0", "+50", "+100", "+150"], each=col.amount, id="hp"),
        ],
    )

    def gene_rows(self) -> list[dict[str, Any]]:
        return [one | {"type_shown": TYPES.get(one["type"], one["type"])} for one in _payload(self.source)["genes"]]

    def territory_rows(self) -> list[dict[str, Any]]:
        return [
            one | {"health": sum(float(enemy["health"]) for enemy in one["enemies"]),
                   "enemy_names": ", ".join(enemy["name"] for enemy in one["enemies"])}
            for one in _payload(self.source)["territories"]
        ]

    def arena_rows(self) -> list[dict[str, Any]]:
        return [
            one | {"rank_key": f"{float(one['rank']) + 1:.0f}", "reward": one["text"].replace("|", " ")}
            for one in _payload(self.source)["arena"]
        ]

    def egg_rows(self) -> list[dict[str, Any]]:
        return [
            one | {"rarity_name": f"Rarity {int(one['rarity'])}", "power_times": times(float(one["power"])),
                   "next_times": times(float(one["nextPet"])), "rank_up": one["rankUp"]}
            for one in _payload(self.source)["eggs"]
        ]

    def heart_rows(self) -> list[dict[str, Any]]:
        return list(_payload(self.source)["hearts"])

    def shiny_rows(self) -> list[dict[str, Any]]:
        return list(_payload(self.source)["shinyLevels"])

    def wave_rows(self) -> list[dict[str, Any]]:
        return [one | {"enemy_names": ", ".join(one["enemies"])} for one in _payload(self.source)["arenaWaves"]]

    def module_keys(self) -> dict[str, Any]:
        """The keys ``Module:Breeding`` reads until its tables are drawn from ``_tables``."""
        return _payload(self.source)
