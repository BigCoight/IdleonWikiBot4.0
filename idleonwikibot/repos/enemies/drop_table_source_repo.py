"""Which monsters reach each shared drop table."""

from __future__ import annotations

from idleonwikibot.models._core.drop_kind import DropKind
from idleonwikibot.models.enemies.drop_table_source import (
    DropTableSource,
    DropTableSourceEntry,
)
from idleonwikibot.repos._core.base import Repository
from idleonwikibot.repos._core.places import Place
from idleonwikibot.repos.enemies.drop_table_repo import DropTableRepo
from idleonwikibot.repos.enemies.monster_drop_repo import MonsterDropRepo

#: A mega-rare table. The only thing separating one from an ordinary rare table
#: is this prefix on its name, which is also what the wiki labels them by.
MEGA_PREFIX = "Super"


class DropTableSourceRepo(Repository[DropTableSource]):
    """Every source of every shared drop table, keyed by the table.

    The drop tables read one way -- what does this monster drop -- and this is
    the same data read the other, which is what a drop table's own wiki page
    shows.

    Built in two passes, and the second is the point of the repository. A
    monster's list names a rare table; that rare table's list names a mega-rare
    one. So the monster reaches the mega-rare table too, at the two chances
    multiplied together, and nothing in the game's data states that directly.

    Reads the built repositories rather than the sections, so the obols and the
    other engine inserts are already in place. Nothing they add is a table link
    today, but a table added to a table is exactly the kind of change that
    should not need this repository edited to be seen.
    """

    place = Place("Enemies", plumbing=True)

    tables: DropTableRepo
    enemies: MonsterDropRepo

    def build(self) -> None:
        for monster, table in self.enemies.items():
            for drop in table.drops:
                if drop.kind is DropKind.SubTable:
                    self._record(
                        drop.item,
                        monster,
                        float(drop.chance),
                        float(drop.quantity),
                        through=drop.item,
                    )
                    # The row's third column is how many times the table is
                    # rolled. `_record` takes it as such.
        self._propagate()

    def _propagate(self) -> None:
        """Carry each rare table's sources through to the mega-rare table it feeds.

        Iterated in the section's own order so the result does not depend on
        anything but the game's data.
        """
        for name, table in self.tables.items():
            source = self.get(name)
            if source is None:
                continue
            for drop in table.drops:
                if drop.kind is not DropKind.SubTable:
                    continue
                if name.startswith(MEGA_PREFIX):
                    # A mega-rare table feeding another table is a third level,
                    # and this pass is one deep: whether it were carried through
                    # would depend on which table the section listed first.
                    # Measured: no such link exists in 1.19 or 1.21.
                    self.version.problem(
                        f"{name} is a mega-rare table and drops {drop.item!r}; "
                        f"a chain this long is not carried through"
                    )
                    continue
                if not drop.item.startswith(MEGA_PREFIX):
                    # Measured: all 38 table-to-table links in 1.19 point at a
                    # mega-rare table. A rare table feeding another rare one is
                    # a shape this pass does not model -- it could double-count
                    # a monster that also reaches the second table directly --
                    # so it is reported rather than quietly propagated or
                    # quietly dropped.
                    self.version.problem(
                        f"{name} drops {drop.item!r}, which is not a mega-rare "
                        f"table; its sources are not carried through"
                    )
                    continue
                for reached in list(source.sources):
                    # Rolls multiply down the chain as chances do: a monster
                    # rolling the rare table twice, each roll reaching the
                    # mega-rare table once, rolls the mega-rare table twice.
                    self._record(
                        drop.item,
                        reached.name,
                        float(drop.chance) * reached.chance,
                        float(drop.quantity) * reached.rolls,
                        through=str(reached.through) or name,
                    )

    def _record(
        self, table: str, source: str, chance: float, rolls: float, through: str
    ) -> None:
        entry = self.get(table)
        if entry is None:
            entry = DropTableSource(name=table, sources=[])
            self.add(table, entry)
        entry.sources.append(
            DropTableSourceEntry(name=source, chance=chance, rolls=rolls, through=through)
        )
