"""The one place a name is decided, for the ids the wiki writes pages about."""

from __future__ import annotations

from typing import Any

from idleonwikibot.models.misc.display_name import DecidedBy, DisplayName
from idleonwikibot.repos.base import Loader, Repository
from idleonwikibot.repos.card.card_repo import CardRepo
from idleonwikibot.repos.enemy.monster_repo import MonsterRepo
from idleonwikibot.repos.item.item_detail_repo import ItemDetailRepo
from idleonwikibot.repos.names import NameSource
from idleonwikibot.repos.npc.npc_repo import NpcRepo
from idleonwikibot.repos.overrides import display_names

#: What the item table calls a row it has not written. 278 items carry it, all
#: of them cards, which are named after what they depict instead.
UNWRITTEN = "DONTFILL"

#: The prefix every card's id carries. The rest of it is the card's own key in
#: `CardRepo`.
CARD_PREFIX = "Cards"


class DisplayNameRepo(Repository[DisplayName]):
    """Every id the wiki names, and the name to print for it.

    Three namespaces -- items, monsters and NPCs -- because those are what the
    wiki writes pages about, and everything else that carries a display name
    either reads one of these or names something the wiki does not publish
    (`AssetRepo` names artwork, whose filenames are a separate contract).

    **Why this exists rather than each repository resolving its own.** The
    correction was written three times and reached three different sets of
    consumers: cards escaped `DONTFILL` in `CardRepo` and so only
    `SpecificItemRepo` saw a real name, leaving 684 rows across four other
    repositories printing the placeholder; the override table was applied in
    `SpecificItemRepo` alone; `name_conflicts` is applied in `CardRepo` alone.
    A name resolved in one place is a name every reader agrees on.

    **`CardRepo` must not read this repository.** A card of a resource type is
    named after an *item*, so it asks `ShippedNames` for the game's raw string
    -- and this repository asks `CardRepo` for the 278 names the item table
    does not hold. Point `CardRepo` here and the two wait on each other:
    measured, `DependencyCycle: SpecificItemRepo -> CardRepo -> SpecificItemRepo`.
    The raw layer exists for exactly this, and the split is the reason both can
    be right.
    """

    sections = ()
    category = "Misc"
    ts_keyed = True

    #: The four are fetched in `build` rather than declared as dependencies, and
    #: each is skipped where its version has no section for it. A declared
    #: dependency is resolved before `build` runs and cannot be skipped, so
    #: naming *anything* on 1.00 would fail on the card table that build does
    #: not ship. It is the rule `ShippedNames` already applies one level along:
    #: the absence belongs to the version, not to the repository that asked.
    #:
    #: The loader still detects a cycle, which is how the `CardRepo` one was
    #: found, so nothing is given up by not declaring them.

    def build(self) -> None:
        loader = Loader.for_version(self.version)
        self._cards = dict(self._rows(loader, CardRepo))
        overrides = display_names()
        for internal_name, detail in self._rows(loader, ItemDetailRepo):
            shipped = str(detail.display_name or "")
            named, how = self._item(internal_name, shipped)
            instead = overrides.get(internal_name)
            if instead:
                named, how = instead, DecidedBy.OVERRIDE
            self._record(NameSource.ITEM, internal_name, named, how)
        for internal_name, monster in self._rows(loader, MonsterRepo):
            self._record(
                NameSource.MONSTER, internal_name, str(monster.name), DecidedBy.GAME
            )
        for name, npc in self._rows(loader, NpcRepo):
            self._record(
                NameSource.NPC, str(npc.internal_name), str(name), DecidedBy.GAME
            )

    def _rows(self, loader: Loader, repo_cls: type[Repository[Any]]) -> list[Any]:
        """One source repository's rows, or nothing where this build lacks it."""
        if not repo_cls(self.version).sections_present():
            return []
        return list(loader.get(repo_cls).items())

    def _item(self, internal_name: str, shipped: str) -> tuple[str, DecidedBy]:
        """An item's name, and the card's own where the table has none.

        Only a card is looked up, and only where the table says `DONTFILL`: an
        item the game did name keeps that name even if some card happens to
        share its id.
        """
        if shipped != UNWRITTEN or not internal_name.startswith(CARD_PREFIX):
            return shipped, DecidedBy.GAME
        card = self._cards.get(internal_name.removeprefix(CARD_PREFIX))
        if card is None or not card.display_name:
            return shipped, DecidedBy.GAME
        return str(card.display_name), DecidedBy.CARD

    def _record(
        self, source: NameSource, internal_name: str, named: str, how: DecidedBy
    ) -> None:
        key = f"{source.value}:{internal_name}"
        self.add(
            key,
            DisplayName(
                key=key,
                namespace=source.value,
                internal_name=internal_name,
                display_name=named,
                decided_by=how,
            ),
        )

    def resolved(self, source: NameSource, key: str) -> str | None:
        """The name to print for one id, or None where nothing names it.

        None rather than the id: a row nothing names is a fact worth seeing, and
        handing the id back would hide it behind something that reads like an
        answer.
        """
        row = self.get(f"{source.value}:{key}")
        return row.display_name if row is not None else None
