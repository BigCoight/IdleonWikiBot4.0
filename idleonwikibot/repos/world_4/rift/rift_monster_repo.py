"""The monsters the Rift spawns."""

from __future__ import annotations

from idleonwikibot.models._core.plain_values import Texts, whole_of
from idleonwikibot.models.world_4.rift.rift_monster import RiftMonster
from idleonwikibot.repos._core.base import Repository
from idleonwikibot.repos._core.names import NameSource
from idleonwikibot.repos._core.overrides import section_indexes
from idleonwikibot.repos._core.places import Place
from idleonwikibot.repos._core.section import Section

#: Which of the section's seven lists hold the ladder. The game indexes both
#: with the same number.
MONSTERS, HUES = section_indexes("RiftStuff", "WormholeMob", "RiftMonsterHues")


class RiftMonsterRepo(Repository[RiftMonster]):
    """`RiftStuff`'s monster ladder, keyed by the monster's registration key.

    Two of the section's lists read together: the game spawns
    ``RiftStuff[2][n]`` and tints it with ``RiftStuff[3][n]``, where *n* is
    ``save.Rift[0] % 70``.

    **The ladder repeats.** Six monsters hold more than one rung -- ``rift1``
    holds four -- so a repeat is ordinary rather than a fault. The first rung a
    monster holds takes the key and the rest are ordered-only, which keeps the
    duplicate report for the case that really is one and stops ten problems
    appearing on a clean build.
    """

    sections = ("RiftStuff",)
    monster_names = Section(Texts, "RiftStuff", entry=MONSTERS, one=True, optional=True)
    hue_values = Section(Texts, "RiftStuff", entry=HUES, one=True, optional=True)
    place = Place("Rift")
    names_from = NameSource.MONSTER

    def build(self) -> None:
        held_monsters, held_hues = self.monster_names, self.hue_values
        if held_monsters is None or held_hues is None:
            self.version.problem(f"RiftStuff has no list {HUES}; the ladder is lists {MONSTERS} and {HUES}")
            return
        monsters, hues = held_monsters.values, held_hues.values
        if len(monsters) < len(hues):
            self.version.problem(
                f"RiftStuff has {len(monsters)} rift monster(s) against "
                f"{len(hues)} hue(s); the two are read side by side"
            )
            return
        seen: set[str] = set()
        for index, monster in enumerate(monsters):
            key = str(monster)
            rung = RiftMonster(index=index, monster=key, hue=whole_of(hues[index]) if index < len(hues) else None)
            if key in seen:
                self.append_named(key, rung)
                continue
            seen.add(key)
            self.add(key, rung)
