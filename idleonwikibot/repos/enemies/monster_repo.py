"""Monsters."""

from __future__ import annotations

from idleonwikibot.core.extract.game_values import JsonLike
from idleonwikibot.models._core.plain_values import Entry
from idleonwikibot.models.enemies.monster import Monster
from idleonwikibot.repos._core.base import Repository
from idleonwikibot.repos._core.declared_sections import KeyedSection
from idleonwikibot.repos._core.places import Place
from idleonwikibot.repos.plumbing.game_lists.rando_list_repo import listed

#: The `RANDOlist` entry naming the monsters drawn with a boss health bar.
BOSS_BARS = "monsters_boss_hp_bar"

#: The registration key the shims add; not part of the monster.
REGISTERED_BY = "registeredBy"

#: The game's field names, in the order the model declares them.
FIELDS = {
    "Name": "name",
    "AFKtype": "afk_type",
    "MonsterFace": "monster_face",
    "MonsterOffsetX": "monster_offset_x",
    "MonsterOffsetY": "monster_offset_y",
    "HeightOfMonster": "height_of_monster",
    "MonsterMoving": "monster_moving",
    "MovingFrame": "moving_frame",
    "DeathFrame": "death_frame",
    "RespawnTime": "respawn_time",
    "MonsterHPTotal": "monster_hp_total",
    "Type": "type",
    "SpecialType": "special_type",
    "ExpGiven": "exp_given",
    "ExpType": "exp_type",
    "Defence": "defence",
    "MoveSPEED": "move_speed",
    "Damages": "damages",
}


class MonsterRepo(Repository[Monster]):
    """Every monster the game defines, keyed by its registration name.

    `EnemyRepo` carries this whole row as its ``details`` field, so a reader
    with an enemy in hand needs no second lookup. This stays the place to come
    with a registration key and nothing else.
    """

    definitions = KeyedSection(Entry, "scripts.MonsterDefinitions")
    place = Place("Enemies")

    def build(self) -> None:
        found = listed(self, BOSS_BARS)
        bars = None if found is None else set(found)
        for key, held in self.definitions.items():
            entry = held.values
            unknown = set(entry) - set(FIELDS) - {REGISTERED_BY}
            if unknown:
                # A new field is data going missing, which is exactly what the
                # patch-day report exists to catch.
                self.version.problem(
                    f"Monster {key} has fields this does not model: {sorted(unknown)}"
                )
            # Still the game's entry, its fields under the model's names.
            values: dict[str, JsonLike] = {
                "internal_name": key,
                **{field: entry[game] for game, field in FIELDS.items() if game in entry},
                "boss_hp_bar": None if bars is None else key in bars,
            }
            try:
                monster = Monster.from_entry(values)
            except ValueError as error:
                self.version.problem(f"Monster {key}: {error}")
                continue
            self.add(key, monster)
