"""``Module:MasterclassDrops/data.json``: what each fighting monster drops for the Death Bringer and the Arcane
Cultist (`ClassRollDropsRepo`): each class's chance per kill and the most one kill drops, and each fighting
monster whose kill rolls that class's drop, by world in the game's order, with its map, HP, coins and the base
quantity (before the player's own bonuses). A fighting monster on no map (a boss, a miniboss) is under
``unplaced``.

``Module:MasterclassDrops`` draws the drops as tiles, one world at a time, the way ``Module:WindWalker`` draws
the Wind Walker's.
"""

from __future__ import annotations

from idleonwikibot.core.wiki import declare as d
from idleonwikibot.core.wiki.source import Source
from idleonwikibot.repos.enemies import index as enemies

#: The pages' name for the class each roll drops for (`ClassDrops`' fields), and for every class but the one the
#: Parchment's rule names.
CLASS_OF_ROLL = {"bones": "Death Bringer", "dust": "Wind Walker", "tachyons": "Arcane Cultist", "others": "Other classes"}


class RollShown(d.Shown[enemies.ClassRollDrops]):
    """A roll keyed by its class's name, as ``Module:MasterclassDrops`` is called (``class=Death Bringer``)."""

    master_class: str

    @classmethod
    def of(cls, one: enemies.ClassRollDrops, source: Source, **given: object) -> RollShown:
        return super().of(one, source, master_class=CLASS_OF_ROLL[one.roll])


class MasterclassDrops(d.Subject):
    """The Death Bringer's bones and the Arcane Cultist's tachyons, monster by monster."""

    place = d.Place("Enemies")

    drops = d.Values(enemies.ClassRollDropsRepo, key="master_class", row=RollShown, table="drops")
