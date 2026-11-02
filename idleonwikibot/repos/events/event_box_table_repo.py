"""Each event box's loot table, folded from its leaves."""

from __future__ import annotations

from idleonwikibot.models.events.event_box_outcome import EventBoxOutcome
from idleonwikibot.models.events.event_box_table import EventBoxTable
from idleonwikibot.repos._core.base import Repository
from idleonwikibot.repos._core.places import Place
from idleonwikibot.repos.enemies.monster_repo import MonsterRepo
from idleonwikibot.repos.events.event_box_facts import EventBoxFacts
from idleonwikibot.repos.events.event_box_fold import fold
from idleonwikibot.repos.events.event_box_rules import without_event


class EventBoxTableRepo(Repository[EventBoxTable]):
    """One row per box the build opens, keyed by the box's item id.

    `EventBoxFacts`'s leaves folded (:mod:`.event_box_fold`): the rows a reader
    is told, and the rules stated beside them. A box whose leaves cannot be
    folded without guessing holds the reason (``refused``) and nothing else; a
    box with no outcome has no row.
    """

    sections = ()
    place = Place("Events")
    #: Whether the boxes are read as opened with no event running.
    idle = False

    boxes: EventBoxFacts
    monsters: MonsterRepo

    def build(self) -> None:
        by_box: dict[str, list[EventBoxOutcome]] = {}
        for row in self.boxes.as_list:
            by_box.setdefault(row.box, []).append(row)
        for box, rows in by_box.items():
            rows = without_event(rows) if self.idle else rows
            self.add(box, fold(box, rows, lambda one: self.monsters.get(one) is not None))
