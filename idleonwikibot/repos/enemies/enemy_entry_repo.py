"""Every monster the player fights, and every other that drops anything, as the game has it; and the shared drop
tables' drops."""

from __future__ import annotations

from dataclasses import dataclass

from idleonwikibot.models._core.drop_kind import DropKind
from idleonwikibot.models._core.types import ItemId
from idleonwikibot.models.enemies.drop import Drop, talent_index
from idleonwikibot.models.enemies.enemy import Enemy
from idleonwikibot.models.enemies.enemy_entry import (
    CrystalStats,
    DropEntry,
    EnemyCard,
    EnemyEntry,
)
from idleonwikibot.models.enemies.enemy_rules import EnemyRules
from idleonwikibot.repos._core.base import Repository
from idleonwikibot.repos._core.overrides import (
    bosses,
    crystals,
    difficulties,
    is_placeholder,
    worlds,
)
from idleonwikibot.repos._core.places import Place
from idleonwikibot.repos.cards.card_repo import CardRepo
from idleonwikibot.repos.enemies.bosses.boss_detail_repo import BossDetailRepo
from idleonwikibot.repos.enemies.bosses.boss_rules_facts import BossRulesFacts
from idleonwikibot.repos.enemies.class_drop_repo import FIGHTING, ClassDropRepo, coins_of
from idleonwikibot.repos.enemies.drop_table_repo import DropTableRepo
from idleonwikibot.repos.enemies.enemy_repo import EnemyRepo
from idleonwikibot.repos.enemies.enemy_rules_facts import EnemyRulesFacts
from idleonwikibot.repos.enemies.monster_map_repo import MonsterMapRepo
from idleonwikibot.repos.enemies.scene_spawn_facts import SceneSpawnFacts
from idleonwikibot.repos.enemies.tempest_drops_facts import TempestDropsFacts
from idleonwikibot.repos.talents.talent_repo import TalentRepo
from idleonwikibot.repos.world_1.anvil.anvil_recipe_repo import AnvilRecipeRepo
from idleonwikibot.repos.world_6.compass.windwalker_rules_facts import (
    WindwalkerRulesFacts,
)

#: Map names the game fills a slot with, which place no monster.
FILLER_MAPS = frozenset({"Unused", "fillername"})

#: A code-held drop that is handed over only while the player holds none of it.
NONE_HELD = "none_held"

#: The condition an item a boss's kill adds once, after rolling its list, is gated by.
PER_KILL = "per_kill"


@dataclass(frozen=True)
class Fought:
    """A monster's health, defence and EXP as its fight has them, how the game scales them, and the items a
    boss's kill adds once."""

    health: float
    defence: float | None
    exp: float | None
    scaled: str | None
    once: frozenset[str] = frozenset()


@dataclass(frozen=True)
class DropNames:
    """What a drop's names are read from: the talents a talent book grants, the recipes the anvil holds."""

    talents: TalentRepo
    recipes: AnvilRecipeRepo

    def entries(self, drops: list[Drop], of_table: str | None = None, once: frozenset[str] = frozenset()) -> list[DropEntry]:
        """The drops a list rolls, each as the page lists it: none that never drops; an item a boss's kill adds
        once is ``per_kill``."""
        return [self.entry(one, of_table, PER_KILL if str(one.item) in once else None)
                for one in drops if float(one.chance) > 0]

    def entry(self, drop: Drop, of_table: str | None, condition: str | None) -> DropEntry:
        """One drop: a shared table's reference, coins, a card, a talent book, a recipe or an item."""
        kind, chance, item, quantity = drop.kind, float(drop.chance), str(drop.item), float(drop.quantity)
        gate = drop.quest_link or None
        if kind is DropKind.SubTable:
            return DropEntry(kind=kind, chance=chance, table=item, rolls=quantity, of_table=of_table, quest_link=gate,
                             condition=condition)
        if kind is DropKind.Coin:
            return DropEntry(kind=kind, chance=chance, quantity=quantity, of_table=of_table, quest_link=gate,
                             condition=condition)
        if kind is DropKind.Card:
            return DropEntry(kind=kind, chance=chance, item=item, of_table=of_table, quest_link=gate, condition=condition)
        if kind is DropKind.Talent:
            talent = self.talents.get(str(talent_index(int(quantity))))
            return DropEntry(kind=kind, chance=chance, of_table=of_table, named=str(talent.name) if talent else "",
                             quest_link=gate, condition=condition)
        if kind is DropKind.Recipe:
            tab = int(item.removeprefix("SmithingRecipes") or 0)
            slots = [str(one.display_name or one.internal_name) for one in self.recipes.as_list if one.tab == tab]
            named = slots[int(quantity)] if 0 <= int(quantity) < len(slots) else ""
            return DropEntry(kind=kind, chance=chance, tab=tab, of_table=of_table, named=named, quest_link=gate,
                             condition=condition)
        return DropEntry(kind=kind, chance=chance, item=item, quantity=quantity, of_table=of_table, quest_link=gate,
                         condition=condition)


class DropTableEntryRepo(Repository[DropEntry]):
    """Each shared drop table's drops with a chance above nothing (`DropTableRepo`), table by table, keyed
    ``<table>/<n>``: the same drops a monster's are (`DropNames`)."""

    place = Place("Enemies", plumbing=True)

    tables: DropTableRepo
    talents: TalentRepo
    recipes: AnvilRecipeRepo

    def build(self) -> None:
        for name, table in self.tables.items():
            self.add_table(str(name), list(table.drops))

    def add_table(self, name: str, drops: list[Drop]) -> None:
        for position, one in enumerate(DropNames(self.talents, self.recipes).entries(drops, of_table=name), start=1):
            self.add(f"{name}/{position}", one)


class EnemyEntryRepo(Repository[EnemyEntry]):
    """Every monster the game fights (``afkType`` FIGHTING) and every other that drops anything (skill nodes,
    colosseum chests), in `EnemyRepo`'s order, keyed by its id; a boss difficulty no fight uses has no row.

    - **Stats**: attack, health, defence, speed, EXP, respawn; the accuracy it takes to hit it, its Weakness
      (`TempestDropsFacts`, `WindwalkerRulesFacts`) and the defence at which its hit does nothing
      (`EnemyRulesFacts`).
    - **Bosses**: a boss monster's health, defence and EXP are the fight's (`BossDetailRepo`, `BossRulesFacts`),
      not ``MonsterDefinitions``', which no fight reads; the Emperor's health is its first showdown's, and his
      defence and EXP, which the fight takes from Kattlekruk's slot, are left out. A boss's kill is its handler's,
      never a monster's: no attack, coins, Weakness or class drops, and the items it adds once are ``per_kill``.
    - **Drops**: the monster's list as the game splices it, then the drops the game's code hands over at a kill.
    - **Crystal**: for a monster whose world has one, the crystal's stats, the monster's times the multipliers.
    """

    place = Place("Enemies", plumbing=True)

    enemies: EnemyRepo
    cards: CardRepo
    maps: MonsterMapRepo
    spawns: SceneSpawnFacts
    class_drops: ClassDropRepo
    talents: TalentRepo
    recipes: AnvilRecipeRepo
    boss_details: BossDetailRepo
    enemy_rules: EnemyRulesFacts | None
    tempest: TempestDropsFacts | None
    windwalker: WindwalkerRulesFacts | None
    boss_rules: BossRulesFacts | None

    def build(self) -> None:
        fights, unfought = self.boss_fights()
        for enemy in self.enemies.as_list:
            if enemy.details is not None and str(enemy.internal_name) not in unfought and self.fought(enemy):
                self.add(str(enemy.internal_name), self.entry_of(enemy, fights.get(str(enemy.internal_name))))

    def fought(self, enemy: Enemy) -> bool:
        """Whether the monster is fought, or drops anything."""
        details = enemy.details
        return details is not None and (str(details.afk_type) == FIGHTING
                                        or any(float(one.chance) > 0 for one in self.drops_of(enemy)))

    def drops_of(self, enemy: Enemy) -> list[Drop]:
        return list(enemy.drops.drops) if enemy.drops is not None else []

    def boss_fights(self) -> tuple[dict[str, Fought], set[str]]:
        """Each fought boss monster's numbers at the fight, and the boss monsters no fight uses. Empty where the
        build predates the boss rules."""
        rules = self.boss_rules.row() if self.boss_rules is not None else None
        if rules is None:
            return {}, set()
        letters, prefixes = difficulties(), bosses()
        found: dict[str, Fought] = {}
        unfought: set[str] = set()
        for fight in rules.fights:
            if fight.boss >= len(prefixes):
                continue
            prefix = prefixes[fight.boss]
            unfought |= {f"{prefix}{letter}" for letter in letters[fight.difficulties:]}
            for difficulty, letter in enumerate(letters[:fight.difficulties]):
                monster = f"{prefix}{letter}"
                row = self.boss_details.get(monster)
                if row is None:
                    continue
                showdowns = fight.health.kind == "showdowns"
                handled = rules.kill(monster) or next(
                    ((one, 0) for one in rules.kills if one.monsters[0].startswith(prefix)), None)
                found[monster] = Fought(
                    health=fight.health.at(float(row.health), difficulty),
                    defence=None if showdowns else float(row.defence), exp=None if showdowns else float(row.exp),
                    scaled="showdowns" if showdowns else None,
                    once=frozenset(one.item for one in handled[0].splices) if handled else frozenset())
        return found, unfought

    def accuracy(self, defence: float | None) -> list[float] | None:
        """The accuracy it takes to hit 5% and 100% of the time."""
        tempest = self.tempest.row() if self.tempest is not None else None
        if tempest is None or defence is None:
            return None
        return [defence / float(tempest.accuracy_low_divide), defence * float(tempest.accuracy_high_times)]

    def defence0(self, attack: float | None) -> float | None:
        """The defence at which a hit of ``attack`` does nothing, by the game's damage rule."""
        rules = self.enemy_rules.row() if self.enemy_rules is not None else None
        return rules.damage.defence_for_no_damage(attack) if rules is not None and attack is not None else None

    def weakness(self, coins: float | None) -> str | None:
        tempest = self.tempest.row() if self.tempest is not None else None
        rules = self.windwalker.row() if self.windwalker is not None else None
        if coins is None or tempest is None or rules is None or not rules.elements:
            return None
        return str(rules.elements[tempest.weakness(coins) % len(rules.elements)])

    def code_drops(self, rules: EnemyRules | None, key: str, once: frozenset[str]) -> list[DropEntry]:
        """The drops the game's code hands over at a kill of this monster."""
        return [DropEntry(kind=DropKind.Item, chance=float(one.chance), item=one.item, quantity=float(one.quantity),
                          condition=PER_KILL if one.item in once else one.condition)
                for one in (rules.code_drops if rules else []) if one.condition == NONE_HELD and one.monster == key]

    def areas_of(self, key: str) -> list[str]:
        """Every map the monster is the AFK target of, in the game's map order."""
        found: list[str] = []
        for entry in self.maps.as_list:
            name = str(entry.map.name)
            if str(entry.enemy) == key and not is_placeholder(name) and name not in FILLER_MAPS and name not in found:
                found.append(name)
        return found

    def spawned_of(self, key: str) -> tuple[list[str], str | None]:
        """The maps whose scene spawns the monster, in scene order, and the first one's world."""
        maps: list[str] = []
        world: str | None = None
        for one in self.spawns.as_list:
            if str(one.enemy) == key:
                world = world or str(one.world)
                if str(one.map.name) not in maps:
                    maps.append(str(one.map.name))
        return maps, world

    def world_of(self, enemy: Enemy, crystal_id: str | None, rules: EnemyRules | None) -> str | None:
        """The map's world, else the world a crystal stands for: ``Crystal<n>`` spawns on world ``n``'s maps."""
        if enemy.map_data is not None:
            return str(enemy.map_data.world)
        if rules is None:
            return None
        key = str(enemy.internal_name)
        crystal = key if key.startswith(rules.crystal.prefix) else crystal_id
        number = crystal.removeprefix(rules.crystal.prefix) if crystal is not None else ""
        names = worlds()
        return names[int(number)] if number.isdigit() and int(number) < len(names) else None

    def entry_of(self, enemy: Enemy, boss: Fought | None) -> EnemyEntry:
        key, details = str(enemy.internal_name), enemy.details
        assert details is not None
        rules = self.enemy_rules.row() if self.enemy_rules is not None else None
        card = next((one for _, one in self.cards.items() if str(one.monster) == key), None)
        crystal_id = crystals().get(str(card.category)) if card is not None else None
        attack = float(details.damages[0]) if details.damages else 0.0
        scaled = ("crystal" if rules is not None and key.startswith(rules.crystal.prefix)
                  else "player" if rules and key in rules.player_scaled.monsters else None)
        fought = boss or Fought(health=float(details.monster_hp_total), defence=float(details.defence),
                                exp=float(details.exp_given), scaled=scaled)
        hit = None if boss is not None else attack
        # A boss's reward is its kill handler's, never `MonsterKill`'s: the actors hit are its parts, so the
        # Master Classes' roll and the Weakness, which read a killed monster's coins, never see it.
        coins = None if boss is not None else coins_of(enemy)
        killed = str(details.afk_type) == FIGHTING and boss is None
        walk, places = enemy.navigation, self.spawned_of(key)
        health, defence, exp, scaled = fought.health, fought.defence, fought.exp, fought.scaled
        return EnemyEntry(
            id=key, skill=str(details.afk_type), category=str(card.category) if card is not None else None,
            speed=float(details.move_speed), respawn=float(details.respawn_time), attack=hit, health=health,
            defence=defence, exp=exp, accuracy=self.accuracy(defence),
            defence0=self.defence0(hit), scaled=scaled, coins=coins, weakness=self.weakness(coins),
            card=EnemyCard(item=f"Cards{card.id}", name=ItemId(f"Cards{card.id}"), effect=str(card.effect),
                           bonus=float(card.bonus)) if card is not None else None,
            drops=DropNames(self.talents, self.recipes).entries(self.drops_of(enemy), once=fought.once)
            + self.code_drops(rules, key, fought.once),
            class_drops=[one for one in self.class_drops.as_list if one.monster == key] if killed else [],
            game_world=self.world_of(enemy, crystal_id, rules), areas=self.areas_of(key),
            spawned_areas=places[0], spawned_world=places[1],
            prev_monster=walk.prev if walk is not None else None, next_monster=walk.next if walk is not None else None,
            carded=walk is not None,
            crystal_stats=self.crystal_of(enemy, crystal_id, attack, fought, coins, rules))

    def crystal_of(self, enemy: Enemy, crystal_id: str | None, attack: float, fought: Fought, coins: float | None,
                   rules: EnemyRules | None) -> CrystalStats | None:
        """The crystal the monster can spawn, where its world has one: its stats the monster's times the game's."""
        if rules is None or enemy.navigation is None or not enemy.navigation.has_crystal or not crystal_id:
            return None
        rule = rules.crystal
        defence = float(fought.defence or 0) * float(rule.defence)
        return CrystalStats(attack=attack * float(rule.damage), health=fought.health * float(rule.hp), defence=defence,
                            exp=float(fought.exp or 0) * float(rule.exp), accuracy=self.accuracy(defence),
                            defence0=self.defence0(attack * float(rule.damage)), id=crystal_id,
                            exp_bonus=rule.exp_bonus, coins=coins * float(rule.coins) if coins is not None else None)
