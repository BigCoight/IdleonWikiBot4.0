"""Everything the game knows about one monster, in one place."""

from __future__ import annotations

from idleonwikibot.models._core.base import Model
from idleonwikibot.models._core.types import ShippedName
from idleonwikibot.models.enemies.bosses.boss_details import BossDetails
from idleonwikibot.models.enemies.enemy_nav import EnemyNav
from idleonwikibot.models.enemies.enemy_table import EnemyTable
from idleonwikibot.models.enemies.map_data import MapData
from idleonwikibot.models.enemies.monster import Monster


class Enemy(Model):
    """A monster, joined to everything keyed by its registration name.

    An aggregator: the join lives where it can fail loudly rather than being
    left to whatever reads the export. Every part is
    optional because not every monster has one -- only 18 are bosses, and a
    monster with no map is a real thing the tables disagree about.
    """

    internal_name: str
    display_name: ShippedName = None

    details: Monster | None = None
    drops: EnemyTable | None = None
    map_data: MapData | None = None
    navigation: EnemyNav | None = None
    boss: BossDetails | None = None

    class Meta:
        match_on = "internal_name"
        #: Which enemy the navigation puts either side of this one. A property
        #: of the *page order* rather than of the monster: it moves whenever
        #: anything is inserted anywhere near it, and a reader is already
        #: looking at whatever it would send them to.
        hide = ("navigation", "internal_name")
        #: A monster's own columns, carried in from `MonsterRepo`. They are what
        #: this row is, so `Details` is a heading between the reader and every
        #: one of them.
        lift = ("details",)
        #: The name and the health are the monster's, and each table that carries them says them again.
        follows = {"details": ("display_name",), "drops": ("display_name",), "map_data": ("display_name",),
                   "boss": ("display_name", "details")}

    def render(self) -> str:
        return str(self.display_name or self.internal_name)
