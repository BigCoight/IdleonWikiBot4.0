"""Monsters."""

from __future__ import annotations

from idleonwikibot.models.enemies.monster import Monster
from idleonwikibot.repos._core.base import Repository
from idleonwikibot.repos._core.declared_sections import Reads
from idleonwikibot.repos._core.membership import Membership
from idleonwikibot.repos._core.places import Place
from idleonwikibot.repos._core.section import Section
from idleonwikibot.repos.plumbing.game_lists.rando_list_repo import rando_list_names

#: The `RANDOlist` entry naming the monsters drawn with a boss health bar.
BOSS_BARS = "monsters_boss_hp_bar"


def boss_bars(reads: Reads) -> Membership[str]:
    """The monsters the game draws a boss health bar over; unknown on a build without the list.

    The game keeps this outside the monster definitions: `RANDOlist` is a list of plain lists, and the entry
    named `BOSS_BARS` (named in `overrides/tables/randolist.toml`) holds registration names. Read once per build
    through `RandoListRepo`, so the entry is found by its checked name rather than its position.
    """
    return rando_list_names(reads, BOSS_BARS)


class MonsterRepo(Repository[Monster]):
    """Every monster the game defines, keyed by its registration name.

    `EnemyRepo` carries this whole row as its ``details`` field, so a reader
    with an enemy in hand needs no second lookup. This stays the place to come
    with a registration key and nothing else.
    """

    #: Each definition keyed by its registration name. ``boss_hp_bar`` is not in a definition: it is joined from
    #: `boss_bars`, the list's answer for the row's key put into the row before it is validated: `True` where
    #: the list names the monster, `False` where it does not, `None` on a build without the list.
    definitions = Section(
        Monster, "scripts.MonsterDefinitions", position="internal_name", joined={"boss_hp_bar": boss_bars}, keyed=True)
    place = Place("Enemies")

    def name_of(self, key: str) -> str:
        """A monster's name as it reads, or its key where none is defined."""
        one = self.get(key)
        return str(one.name) if one is not None else key
