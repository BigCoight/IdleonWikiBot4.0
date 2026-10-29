"""Monsters."""

from __future__ import annotations

from idleonwikibot.models.enemies.monster import Monster
from idleonwikibot.repos._core.base import Repository
from idleonwikibot.repos._core.declared_sections import KeyedSection, Reads
from idleonwikibot.repos._core.membership import Membership
from idleonwikibot.repos._core.places import Place
from idleonwikibot.repos.plumbing.game_lists.rando_list_repo import membership

#: The `RANDOlist` entry naming the monsters drawn with a boss health bar.
BOSS_BARS = "monsters_boss_hp_bar"


def boss_bars(reads: Reads) -> Membership[str]:
    """The monsters the game draws a boss health bar over; unknown on a build without the list."""
    return membership(reads, BOSS_BARS)


class MonsterRepo(Repository[Monster]):
    """Every monster the game defines, keyed by its registration name.

    `EnemyRepo` carries this whole row as its ``details`` field, so a reader
    with an enemy in hand needs no second lookup. This stays the place to come
    with a registration key and nothing else.
    """

    definitions = KeyedSection(
        Monster, "scripts.MonsterDefinitions", position="internal_name", joined={"boss_hp_bar": boss_bars}
    )
    place = Place("Enemies")

    def build(self) -> None:
        for key, monster in self.definitions.items():
            self.add(key, monster)
