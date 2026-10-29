"""The one place a name is resolved: what the game calls a thing."""

from __future__ import annotations

from typing import Any

from idleonwikibot.core.extract.errors import SectionNotFound
from idleonwikibot.core.extract.game_values import listed
from idleonwikibot.models.cards.card import Card
from idleonwikibot.models.plumbing.text.display_name import DecidedBy, DisplayName
from idleonwikibot.repos._core.base import AnyRepository, Repository
from idleonwikibot.repos._core.loader import Loader
from idleonwikibot.repos._core.names import NameSource
from idleonwikibot.repos._core.overrides import is_placeholder
from idleonwikibot.repos._core.places import Place
from idleonwikibot.repos.enemies.monster_repo import MonsterRepo
from idleonwikibot.repos.items.item_detail_repo import ItemDetailRepo
from idleonwikibot.repos.npcs.npc_repo import NpcRepo

#: What the item table calls a row it has not written. 278 items carry it, all
#: cards, which are named after what they depict instead.
UNWRITTEN = "DONTFILL"

#: The prefix a card's item id carries: `CardsA0` is card `A0`.
CARD_PREFIX = "Cards"

#: The section holding every card, as lists of rows by set.
CARD_SECTION = "CardStuff"

#: The `Type` values `MonsterDefinitions` gives the things that are registered
#: as monsters but are really resource nodes -- an ore vein, a tree, a fish, a
#: bug. **A card of one of these is named after what it yields**, not after the
#: node: the copper vein is called `Copper` and its card is the `Copper Ore`
#: card. Every other card is named after the monster.
#:
#: This is the game saying so, in a field it ships: 76 of 410 registrations are
#: one of these four and the other 334 are `Monster`. It replaces a
#: hand-written table of three crystal ids, which had gone stale -- `Crystal4`,
#: `Crystal5` and `Crystal6` arrived later and were published as `Magma Geode`,
#: `Spirit Diamond` and `Gem to W7`, gemstones that merely share an id with
#: them -- the game's two id namespaces colliding, live in the export.
#:
#: 58 of 273 card subjects exist in both namespaces, so this is not a detail:
#: asking the item table first and falling back got six of them wrong.
RESOURCE_TYPES = frozenset({"Ore", "Tree", "Fish", "Bug"})


class DisplayNameRepo(Repository[DisplayName]):
    """Every id the game names, and the name it gives it.

    Four namespaces: items, monsters, NPCs, and cards. Anything that needs a
    name asks here, and there is no second way to get one.

    **What this is not.** It is not what the wiki prints. A wiki has one page
    per title and the game does not care -- it ships `Goldfish` for the fish you
    keep and for the dungeon copy both. Those decisions are the renderer's, made
    on top of this, so the exported data keeps saying what the game says and the
    two never have to be reconciled.

    **Cards are read from the section, not from `CardRepo`.** The only thing the
    rule needs is which subject a card depicts, and `CardStuff` holds it -- read
    through `Card.from_row`, the same parser `CardRepo` uses, so the two cannot
    disagree about what the game contains. Going through the repository instead
    would invert the dependency: `CardRepo` takes its names from here like every
    other repository, and a card of a resource type is named after an *item*, so
    asking it for the card list is the cycle this arrangement exists to avoid.
    Measured before it did: `SpecificItemRepo -> CardRepo -> SpecificItemRepo`.

    Names are resolved in two passes because a card is named after something
    else: everything the game names directly goes in first, and the cards are
    named from that.
    """

    sections = ()
    place = Place("Text")
    #: It reaches other repositories through the loader.
    source = "derived"
    ts_keyed = True

    #: The three are fetched in `build` rather than declared, and each is
    #: skipped where its version has no section for it. A declared dependency is
    #: resolved before `build` runs and cannot be skipped, so naming anything on
    #: a build predating one of these tables would fail on the table rather than
    #: leaving those names missing, which is what is true. The loader still
    #: reports a cycle, so nothing is given up by not declaring them.

    def build(self) -> None:
        loader = Loader.for_version(self.version)
        self._types: dict[str, str] = {}
        for internal_name, detail in self._rows(loader, ItemDetailRepo):
            # A card's row is added once, by `_name_the_cards`. The item table
            # calls every one of them `DONTFILL`, so recording that first would
            # be a duplicate key holding the placeholder the second pass exists
            # to replace.
            if internal_name.startswith(CARD_PREFIX):
                continue
            self._record(
                NameSource.ITEM,
                internal_name,
                str(detail.display_name or ""),
                DecidedBy.GAME,
            )
        for internal_name, monster in self._rows(loader, MonsterRepo):
            self._types[internal_name] = str(monster.type or "")
            self._record(
                NameSource.MONSTER, internal_name, str(monster.name), DecidedBy.GAME
            )
        for name, npc in self._rows(loader, NpcRepo):
            self._record(
                NameSource.NPC, str(npc.internal_name), str(name), DecidedBy.GAME
            )
        self._name_the_cards()

    def _name_the_cards(self) -> None:
        """A card is *of* something, and takes that thing's name plus ` Card`.

        Recorded twice, under the card's own id and under the item id the game
        drops -- `A0` and `CardsA0` are the same card asked for by the two
        halves of the game that mention it, and a caller should not have to know
        which half it is holding.
        """
        for card in self._cards():
            kind = self._types.get(card.monster, "")
            source = (
                NameSource.ITEM if kind in RESOURCE_TYPES else NameSource.MONSTER
            )
            subject = self.resolved(source, card.monster)
            if not subject or is_placeholder(subject):
                continue
            named = f"{subject} Card"
            self._record(NameSource.CARD, card.id, named, DecidedBy.CARD)
            self._record(
                NameSource.ITEM, f"{CARD_PREFIX}{card.id}", named, DecidedBy.CARD
            )

    def _cards(self) -> list[Card]:
        """Every real card in `CardStuff`, or nothing where a build has none.

        Each set is padded to a fixed length with rows reading `Blank A0 10`,
        which carry a real card's id -- so padding is recognised by its subject,
        the way `CardRepo` recognises it, and not by the id.
        """
        try:
            groups = self.version.section_list(CARD_SECTION)
        except SectionNotFound:
            return []
        found: list[Card] = []
        for group in groups:
            for row in listed(group, CARD_SECTION):
                try:
                    card = Card.from_row(listed(row, CARD_SECTION))
                except (ValueError, IndexError):
                    continue
                if not is_placeholder(card.monster):
                    found.append(card)
        return found

    def _rows(self, loader: Loader, repo_cls: type[AnyRepository]) -> list[Any]:
        """One source repository's rows, or nothing where this build lacks it."""
        if not repo_cls(self.version).sections_present():
            return []
        return list(loader.get(repo_cls).items())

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
        """The name the game gives one id, or None where it names it nothing.

        None rather than the id: a row nothing names is a fact worth seeing, and
        handing the id back would hide it behind something that reads like an
        answer.
        """
        row = self.get(f"{source.value}:{key}")
        if row is None or row.display_name == UNWRITTEN:
            return None
        return row.display_name

    def count(self, source: NameSource) -> int:
        """How many ids that namespace can name. For reports."""
        prefix = f"{source.value}:"
        return sum(1 for key, _ in self.items() if key.startswith(prefix))
