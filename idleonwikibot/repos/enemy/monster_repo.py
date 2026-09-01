"""Monsters."""

from __future__ import annotations

from typing import Any

from idleonwikibot.models.enemy.monster import Monster
from idleonwikibot.repos.base import Repository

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

    **Built for other repositories and written to no file.** `EnemyRepo` embeds
    this whole row as its ``details`` field -- identically, in all 409 rows -- so
    a second file of the same bytes only made a reader choose between two names
    for one thing. `EnemyRepo.<name>.details` is where these rows are published.

    Five repositories read this one in Python, which is why it is still built.
    The TypeScript interface is still emitted too: `EnemyRepo`'s rows reference
    the monster model, so a consumer's types resolve exactly as before.
    """

    sections = ("scripts.MonsterDefinitions",)
    category = "Enemies"
    exported = False

    def build(self) -> None:
        for key, entry in self.section().items():
            unknown = set(entry) - set(FIELDS) - {REGISTERED_BY}
            if unknown:
                # A new field is data going missing, which is exactly what the
                # patch-day report exists to catch.
                self.version.problem(
                    f"Monster {key} has fields this does not model: {sorted(unknown)}"
                )
            values: dict[str, Any] = {
                field: entry[game] for game, field in FIELDS.items() if game in entry
            }
            try:
                monster = Monster.model_validate({"internal_name": key, **values})
            except ValueError as error:
                self.version.problem(f"Monster {key}: {error}")
                continue
            self.add(key, monster)
