"""The books a monster, a drop table or a quest hands out."""

from __future__ import annotations

from typing import TYPE_CHECKING, Any

from idleonwikibot.models._core.component_kind import ComponentKind
from idleonwikibot.models._core.drop_kind import DropKind
from idleonwikibot.models._core.source_kind import SourceKind
from idleonwikibot.models._core.source_named_by import SourceNamedBy
from idleonwikibot.models.talents.talent_book_library.talent_book import (
    TalentBook,
    book_level,
    book_slot,
)
from idleonwikibot.repos.enemies.drop_table_repo import DropTableRepo
from idleonwikibot.repos.enemies.drop_table_source_repo import DropTableSourceRepo
from idleonwikibot.repos.enemies.monster_drop_repo import MonsterDropRepo
from idleonwikibot.repos.items.item_source_repo import rolled_chance
from idleonwikibot.repos.npcs.npc_repo import NpcRepo

if TYPE_CHECKING:
    from idleonwikibot.models._core.source_named_by import SourceNamedBy
    from idleonwikibot.repos._core.version import Version
    from idleonwikibot.repos.enemies.drop_table_repo import DropTableRepo
    from idleonwikibot.repos.enemies.drop_table_source_repo import DropTableSourceRepo
    from idleonwikibot.repos.enemies.monster_drop_repo import MonsterDropRepo
    from idleonwikibot.repos.npcs.npc_repo import NpcRepo


class TalentBookSources:
    """The books a monster, a drop table or a quest hands out."""

    if TYPE_CHECKING:
        def _monster(self, reference: str) -> tuple[str, SourceNamedBy]: ...
        _order: list[int]
        enemies: MonsterDropRepo
        quests: NpcRepo | None
        sub_tables: DropTableSourceRepo
        tables: DropTableRepo
        version: Version

    def _talent(self, slot: int | None) -> int | None:
        """The talent in a tab slot, as the game reads a book: ``TalentOrder[slot]``."""
        if slot is None or not 0 <= slot < len(self._order):
            return None
        return self._order[slot]

    def _book(self, found: dict[int, list[TalentBook]], code: str, **fields: Any) -> None:
        """One book from a literal code, filed on its talent; a code naming none is reported.

        A drop with a chance of 0 is not a source: the game lists the shared book table on
        rows that never roll it (every Spelunking tunnel), and no player gets a book there.
        """
        if fields.get("chance") is not None and float(fields["chance"]) == 0:
            return
        talent, level = self._talent(book_slot(code)), book_level(code)
        if talent is None:
            self.version.problem(
                f"TalentBookRepo: the book code {code!r} names no talent ({fields})"
            )
            return
        found[talent].append(TalentBook(low=level, high=level, **fields))

    def _drops(self, found: dict[int, list[TalentBook]]) -> None:
        """Every book a monster's own list drops."""
        for table in self.enemies.as_list:
            name, named_by = self._monster(str(table.monster))
            for drop in table.drops:
                if str(drop.kind) != str(DropKind.Talent):
                    continue
                self._book(
                    found,
                    _code(drop.quantity),
                    kind=SourceKind.Drop,
                    reference=str(table.monster),
                    name=name,
                    named_by=named_by,
                    chance=drop.chance,
                    origin="MonsterDropRepo",
                )

    def _drop_tables(self, found: dict[int, list[TalentBook]]) -> None:
        """Every book a shared drop table gives, through every monster that rolls onto it.

        The chances multiply through the chain as `ItemSourceRepo` multiplies an
        item's: the number is the odds of that monster dropping that book.
        """
        for name, table in self.tables.items():
            reaching = self.sub_tables.get(name)
            if reaching is None:
                continue
            for drop in table.drops:
                if str(drop.kind) != str(DropKind.Talent):
                    continue
                for source in reaching.sources:
                    shown, named_by = self._monster(str(source.name))
                    chance = float(source.chance) * rolled_chance(
                        float(drop.chance), float(source.rolls)
                    )
                    self._book(
                        found,
                        _code(drop.quantity),
                        kind=SourceKind.Drop,
                        reference=str(source.name),
                        name=shown,
                        named_by=named_by,
                        chance=chance,
                        table=str(source.through) or name,
                        origin="DropTableRepo",
                    )

    def _quests(self, found: dict[int, list[TalentBook]]) -> None:
        """Every book an NPC hands over for finishing a quest."""
        for npc in self.quests.as_list if self.quests else []:
            for quest in npc.quests:
                for reward in quest.rewards:
                    if reward.kind is not ComponentKind.Talent:
                        continue
                    self._book(
                        found,
                        _code(reward.quantity),
                        kind=SourceKind.Quest,
                        reference=str(quest.internal_name or quest.name),
                        name=str(quest.name or quest.internal_name),
                        named_by=SourceNamedBy.Row,
                        giver=str(npc.name),
                        origin="NpcRepo",
                    )


def _code(quantity: object) -> str:
    """A packed code as its digits: the quantity a table carries it in is a number."""
    return str(int(float(str(quantity))))
