"""The boss fights as their doors offer them, the world bosses' spawns, and the Emperor's showdowns."""

from __future__ import annotations

from idleonwikibot.models._core.bonus_face import counted
from idleonwikibot.models._core.types import ItemId
from idleonwikibot.models._core.units import Milliseconds
from idleonwikibot.models.enemies.bosses.boss_entry import (
    BossAttack,
    BossCard,
    BossDifficulty,
    BossEntry,
    BossHit,
    KeyItem,
    ShowdownBonus,
    ShowdownReward,
    Showdowns,
    SpawnStep,
    WorldBossEntry,
)
from idleonwikibot.models.enemies.bosses.boss_rules import BossFight, BossRules
from idleonwikibot.overrides.constants import bot_parameter
from idleonwikibot.repos._core.base import Repository
from idleonwikibot.repos._core.overrides import (
    bosses,
    difficulties,
    maps_per_world,
    worlds,
)
from idleonwikibot.repos._core.places import Place
from idleonwikibot.repos.enemies.bosses.boss_detail_repo import BossDetailRepo
from idleonwikibot.repos.enemies.bosses.boss_rules_facts import BossRulesFacts
from idleonwikibot.repos.enemies.enemy_entry_repo import EnemyEntryRepo
from idleonwikibot.repos.enemies.enemy_repo import EnemyRepo
from idleonwikibot.repos.enemies.monster_drop_repo import MonsterDropRepo
from idleonwikibot.repos.general.maps.map_name_repo import MapNameRepo
from idleonwikibot.repos.world_6.emperor.emperor_bonus_repo import EmperorBonusRepo

#: How many cycles of showdowns are listed.
CYCLES = bot_parameter(2, why="a bound, step or probe of the bot's own search, not a value of the game")


class BossEntryRepo(Repository[BossEntry]):
    """Each boss fight of a boss `BossDetailRepo` lists, keyed by the boss's prefix, one difficulty per monster
    its door offers.

    A difficulty's health, defence and EXP are the fight's (`EnemyEntryRepo`'s boss fights): the row's, times
    Kattlekruk's multiplier, or the Emperor's first showdown; the Emperor's defence, EXP and keys, which his fight
    takes from another slot or no fight reads, are None. Hits are the game's damage by position; a boss whose scene
    loads another boss's list, or whose hits are a rule, has a ``hit`` instead (`BossHit`).
    """

    place = Place("Bosses")

    boss_rules: BossRulesFacts
    details: BossDetailRepo
    monsters: EnemyEntryRepo
    enemies: EnemyRepo
    drops: MonsterDropRepo
    maps: MapNameRepo

    def build(self) -> None:
        rules = self.boss_rules.row()
        if rules is None:
            return
        for fight in rules.fights:
            if fight.boss < len(bosses()):
                entry = self.entry_of(fight, rules)
                if entry is not None:
                    self.add(entry.boss, entry)

    def entry_of(self, fight: BossFight, rules: BossRules) -> BossEntry | None:
        prefix = bosses()[fight.boss]
        monsters = [f"{prefix}{letter}" for letter in difficulties()[:fight.difficulties]]
        rows = [self.difficulty(fight, monster, at) for at, monster in enumerate(monsters)]
        found = [one for one in rows if one is not None]
        if len(found) < len(rows):
            return None
        kill = rules.kill(monsters[0]) or next(
            ((one, 0) for one in rules.kills if one.monsters[0].startswith(prefix)), None)
        key = next((one.item for one in kill[0].splices if one.item.startswith("Key")), None) if kill else None
        place = self.maps.as_list[fight.map] if fight.map is not None else None
        world = fight.map // maps_per_world() if fight.map is not None else len(worlds())
        showdowns = fight.health.kind == "showdowns"
        return BossEntry(boss=prefix, area=str(place.name) if place is not None else None,
                         world=worlds()[world] if world < len(worlds()) else None,
                         key_item=KeyItem(item=key, name=ItemId(key)) if key and not showdowns else None,
                         rolls=kill[0].rolls if kill else None,
                         hit=None if fight.damage_row == fight.boss else self.hit(fight, rules), difficulties=found)

    def difficulty(self, fight: BossFight, monster: str, at: int) -> BossDifficulty | None:
        row, entry = self.details.get(monster), self.monsters.get(monster)
        if row is None or entry is None:
            return None
        showdowns = fight.health.kind == "showdowns"
        return BossDifficulty(
            id=monster, entry=entry,
            health_times=fight.health.times[at] if fight.health.kind == "row_times" else None,
            keys=None if showdowns else row.keys,
            attacks=[BossAttack(damage=one.damage, defence0=self.monsters.defence0(float(one.damage)))
                     for one in row.attacks] if fight.damage_row == fight.boss else [],
            card=self.card(monster))

    def card(self, monster: str) -> BossCard | None:
        entry = self.monsters.get(monster)
        if entry is None or entry.card is None:
            return None
        table = self.drops.get(monster)
        drop = next((one for one in table.drops if one.item == entry.card.item), None) if table is not None else None
        return BossCard(card=entry.card, chance=drop.chance if drop is not None else None)

    def hit(self, fight: BossFight, rules: BossRules) -> BossHit | None:
        if fight.map == rules.round_ends_on_map:
            return BossHit(kind="round")
        heal = rules.minion_heal
        if heal.boss == fight.boss:
            minion = self.enemies.get(heal.monster)
            damages = minion.details.damages if minion is not None and minion.details is not None else []
            damage = float(damages[0]) if damages else None
            return BossHit(kind="minions", id=heal.monster, damage=damage, defence0=self.monsters.defence0(damage),
                           seconds=Milliseconds.to_seconds(float(heal.delay)), heal=list(heal.percent))
        if fight.health.kind == "showdowns":
            hit = rules.emperor_hit
            return BossHit(kind="share", share=1 / float(hit.max_hp_divisor), cap=hit.cap, heal=hit.heal)
        return None


class WorldBossRepo(Repository[WorldBossEntry]):
    """Each world boss, keyed by its monster: the first day each number of spawns is reached, up to the cap."""

    place = Place("Bosses")

    boss_rules: BossRulesFacts

    def build(self) -> None:
        rules = self.boss_rules.row()
        for spawn in rules.spawns if rules is not None else []:
            schedule = [SpawnStep(spawns=count, days=spawn.first_day(count)) for count in range(1, spawn.cap + 1)]
            self.add(spawn.monster, WorldBossEntry(id=spawn.monster, cap=spawn.cap, schedule=schedule))


class ShowdownsRepo(Repository[Showdowns]):
    """The Emperor's showdowns, one row keyed ``showdowns``: each reward by its position in a cycle
    (`EmperorBonusRepo`), and the health of each showdown of `CYCLES` cycles (`BossRulesFacts`)."""

    place = Place("Bosses")

    boss_rules: BossRulesFacts
    rewards: EmperorBonusRepo

    def build(self) -> None:
        rules = self.boss_rules.row()
        fight = next((one for one in rules.fights if one.health.kind == "showdowns"), None) if rules else None
        awarded = [(bonus, int(position)) for _, bonus in self.rewards.items() for position in bonus.awarded_at]
        if fight is None or not awarded:
            return
        cycle = max(position for _, position in awarded) + 1
        bonuses = [ShowdownBonus(text=bonus.bonus, per_cycle=len(bonus.awarded_at),
                                 curve=counted(bonus.bonus_curve, "award"))
                   for _, bonus in self.rewards.items() if bonus.awarded_at]
        self.add("showdowns", Showdowns(
            base=fight.health.base or 0, ratio=fight.health.ratio or 1, cycle=cycle,
            rewards=[next((ShowdownReward(text=str(bonus.bonus), value=bonus.value)
                           for bonus, position in awarded if position == won), None) for won in range(cycle)],
            bonuses=bonuses,
            healths=[fight.health.after(won) for won in range(cycle * CYCLES)]))
