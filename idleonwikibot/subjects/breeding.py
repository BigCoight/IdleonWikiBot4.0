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

Every table is declared; the Unlockable Mobs are a tab per world. The keys
the unconverted ``Module:Breeding`` reads are published beside the declared
tables until nothing reads them.
"""

from __future__ import annotations

import math
import re
from typing import Any

from idleonwikibot.core.wiki import columns as col
from idleonwikibot.core.wiki.columns import Field, Noted
from idleonwikibot.core.wiki.source import Source
from idleonwikibot.core.wiki.subject import Subject, Table, Tabs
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


#: The game's gene types, as the wiki names them. The fourth type (Shiny's) has
#: no name anyone has settled on, and is a dash.
TYPES = {"Red": "Fighter", "Green": "Forager", "Special": "Special", "Unsure": "&mdash;"}


def times(value: float) -> str:
    """A multiplier: to two decimals below 100 (1.25x), whole and grouped from 100 (1,379x)."""
    if value >= 100:
        return f"{math.floor(value + 0.5):,}x"
    return f"{value:.2f}".rstrip("0").rstrip(".") + "x"


#: Each upgrade's picture, by the game's sprite: the wiki's own files, found by
#: the sprite's SHA-1 (Grand Martial's is an editor's crop of PetUpg11).
UPGRADE_PICTURES = {
    "PetUpg0": "Genetic Splicing Icon.png", "PetUpg1": "Egg Capacity Icon.png",
    "PetUpg2": "Breedability Pulse Icon.png", "PetUpg3": "Fence Extension Icon.png",
    "PetUpg4": "Rarity of the Egg Icon.png", "PetUpg5": "Blooming Axe Icon.png",
    "PetUpg6": "Pastpresent Brood Icon.png", "PetUpg7": "Paint Bucket Icon.png",
    "PetUpg8": "Overwhelmed Golden Egg Icon.png", "PetUpg9": "Failsafe Restitution Cloud Icon.png",
    "PetUpg10": "Shattershell Iteration Icon.png", "PetUpg11": "Grand Martial of Shinytown Icon.png",
}

#: A shiny bonus split as the page splits it: the amount (the word holding the
#: game's mark), then what it is.
SHINY = re.compile(r"^(\S*[{}]\S*)\s+(.*)$")


class Breeding(Subject):
    """Breeding's genetics, territories, arena, mobs, upgrades, eggs, hearts and shiny levels."""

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

    # The Unlockable Mobs, a tab per world. A world's mobs unlock in order, each
    # bred once the one before it is found: Unlocked From is that mob, by its
    # note's name= where the wiki renames it; a world's first is its note's from=.
    mobs = Table(
        "mob_rows", key="name", caption="Unlockable Mobs", collapsible=True, tabs=Tabs("world", "World {value}"),
        columns=[
            col.plain("Name", "name"),
            col.picture("Normal", file="{name} Walking.gif", size=48, link=False, id="normal"),
            col.picture("Shiny", file="{name} Shiny.gif", size=48, link=False, id="shiny"),
            col.template("Genetic", "Icons", "{gene} Genetics", id="gene", field="gene", text="{gene}"),
            col.text('colspan="2"|Shiny Effect', "shiny_amount", id="amount",
                     fill={"{": col.per_level(field="shiny_per_level")}),
            col.choose(None, by=Field("shiny_kind"), id="what", kinds={
                "split": col.plain(field="shiny_what"), "whole": col.text(field="shiny_what")}),
            col.plain("Unlocked From", "from", noted=Noted("name", key="from"), empty=""),
        ],
    )
    # The Upgrade Tab: the Breeding level each upgrade opens at, what all its
    # levels cost (typed a level, each currency's cost from it: the bot's
    # formulas), and its bonus: the game's } filled from the bot's curve, so the
    # level box computes it, with the bonus at its max level; a bonus with no
    # curve keeps its notation and gains a line at the typed level.
    upgrades = Table(
        "upgrade_rows", key="name", caption="Upgrades", max_level="max",
        columns=[
            col.amount("Level<br/>Unlocked", "unlock", id="level"),
            col.picture("Upgrade", file=lambda row: UPGRADE_PICTURES.get(row["sprite"] or ""), size=48, id="name",
                        after=" ", then=[col.plain(field="name")]),
            col.amount("Max Level", "max"),
            col.costs("Total Upgrade Costs", formula="dna_formula", max="max", unit="x Dead DNA", id="costs",
                      today=col.amount(field="dna", after="x [[File:PetDeadCell.png|32px|link=]] Dead DNA", then=[
                          col.amount(field="meal_cost", before="<br/>", after="x ", then=[
                              col.template(None, "Icons", "{meal}", "32", "Cooking#Meals", text="{meal}",
                                           noted=Noted("name", table="meals", key="meal", page="Data:Cooking Notes",
                                                       args="|32|Cooking#Meals"))])]),
                      then=[col.costs(formula="meal_formula", max="max", unit=Field("meal_unit"))]),
            col.text("Description", "description", then=[
                col.choose(by=Field("bonus_kind"), before="<br/>'''(", after=") Max: ", kinds={
                    "curve": col.text(field="effect", fill={"}": col.per_level(field="curve")}),
                    "plain": col.plain(field="effect")},
                    then=[col.amount(field="at_max", after="'''")]),
                col.costs(formula="bonus_formula", lines=[["Bonus", "next"]], unit=Field("bonus_unit")),
                col.amount(field="achievement_times", before="<br/>''", after=Field("achievement_after"),
                           then=[col.amount(field="achievement_max", after="''")]),
                col.plain(field="minehead_line"),
            ]),
        ],
    )

    def mob_rows(self) -> list[dict[str, Any]]:
        out = []
        for one in _payload(self.source)["mobs"]:
            shiny = one.get("shiny")
            split = SHINY.match(shiny) if shiny is not None else None
            out.append({
                "world": one["world"], "name": one["name"], "gene": one.get("gene"), "from": one.get("from"),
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
                "name": one["name"], "sprite": one.get("sprite"), "unlock": one["unlock"], "max": one["max"],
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
        """The territories, which ``Module:Alchemy`` reads."""
        return {"territories": _payload(self.source)["territories"]}
