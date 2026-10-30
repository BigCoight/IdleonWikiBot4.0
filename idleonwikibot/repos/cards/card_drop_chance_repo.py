"""How often each card drops: from its own monster, or the best other source."""

from __future__ import annotations

from typing import Any

from idleonwikibot.models._core.plain_values import Figures, TextRows
from idleonwikibot.models.cards.card_drop_chance import CardDropChance
from idleonwikibot.overrides.constants import bot_parameter, section_column
from idleonwikibot.repos._core.base import Repository
from idleonwikibot.repos._core.declared_sections import KeyedSection
from idleonwikibot.repos._core.names import NameSource
from idleonwikibot.repos._core.places import Place
from idleonwikibot.repos.cards.card_repo import CardRepo
from idleonwikibot.repos.enemies.monster_drop_repo import MonsterDropRepo

#: Which lists of a `FishPools` entry hold the cards and their chances. The
#: entry is six parallel lists -- fish, three ladders of numbers, then these two
#: -- and only position says which is which.
POOL_CARDS = section_column(4)
POOL_CHANCES = bot_parameter(5, why="a bound, step or probe of the bot's own search, not a value of the game")

#: Where a `DungMobs` row keeps its card chance: the last column of an
#: eight-column row, and the only one that lines up with the overworld table's
#: card entries.
DUNGEON_CHANCE = section_column(7)

#: Item names for cards begin with this. The drop tables list cards alongside
#: ordinary loot, and there is nothing else marking one.
CARD_PREFIX = "Cards"

#: The kinds of source a chance is read from, as `SourceKind` names them.
DROP, DUNGEON = "Drop", "Dungeon"


class CardDropChanceRepo(Repository[CardDropChance]):
    """Card drop chances, keyed by the card item's internal name.

    The card's own monster's row in `MonsterDropRepo` (which holds what each
    fight really rolls) where it has one; otherwise the highest chance of the
    other drop lists, the fishing pools and the dungeons, with that source
    recorded. See :class:`CardDropChance`.

    ``dungeon_chances`` holds each card's dungeon card chance by card item,
    for the source rows that draw a dungeon.
    """

    pools = KeyedSection(TextRows, "FishPools")
    mobs = KeyedSection(Figures, "DungMobs")
    place = Place("Cards")
    ts_keyed = True
    names_from = NameSource.ITEM

    cards: CardRepo
    drops: MonsterDropRepo

    dungeon_chances: dict[str, float]

    def build(self) -> None:
        offers: dict[str, list[tuple[float, str, str]]] = {}
        own: dict[str, float] = {}
        monster_of = {f"{CARD_PREFIX}{key}": str(card.monster) for key, card in self.cards.items()}
        for table in self.drops.as_list:
            for drop in table.drops:
                item = str(drop.item)
                if not item.startswith(CARD_PREFIX) or item.startswith("CardPack"):
                    continue
                if monster_of.get(item) == str(table.monster) and float(drop.chance) > 0:
                    own.setdefault(item, float(drop.chance))
                else:
                    self._offer(offers, item, drop.chance, str(table.monster), DROP)
        self._read_fish_pools(offers)
        self.dungeon_chances = self._read_dungeons(offers)
        for item in sorted(set(own) | set(offers)):
            if item in own:
                self.add(item, CardDropChance(drop_chance=own[item]))
                continue
            chance, reference, kind = max(offers[item], key=lambda one: one[0])
            self.add(item, CardDropChance(drop_chance=chance, source=reference, source_kind=kind))

    @staticmethod
    def _offer(offers: dict[str, list[tuple[float, str, str]]], item: str, chance: Any, reference: str,
               kind: str) -> None:
        value = float(chance)
        if value > 0:
            offers.setdefault(item, []).append((value, reference, kind))

    def _read_fish_pools(self, offers: dict[str, list[tuple[float, str, str]]]) -> None:
        for pool, held in self.pools.items():
            lists = held.values
            if len(lists) <= POOL_CHANCES:
                self.version.problem(
                    f"FishPools[{pool}] holds {len(lists)} list(s); expected the "
                    f"cards at [{POOL_CARDS}] and their chances at "
                    f"[{POOL_CHANCES}]"
                )
                continue
            names, chances = lists[POOL_CARDS], lists[POOL_CHANCES]
            if len(names) != len(chances):
                self.version.problem(
                    f"FishPools[{pool}] lists {len(names)} card(s) against "
                    f"{len(chances)} chance(s)"
                )
            for name, chance in zip(names, chances, strict=False):
                self._offer(offers, str(name), chance, str(pool), DROP)

    def _read_dungeons(self, offers: dict[str, list[tuple[float, str, str]]]) -> dict[str, float]:
        # The dungeon table is keyed by monster, not by card, so it needs the
        # card list to say which card each monster drops. Monsters with no card
        # -- 9 of the 49 in 1.19 -- are simply not carded, which is not a fault.
        by_monster = {card.monster: card.id for _, card in self.cards.items()}
        found: dict[str, float] = {}
        for monster, mob in self.mobs.items():
            row = mob.values
            card = by_monster.get(monster)
            if card is None:
                continue
            if len(row) <= DUNGEON_CHANCE:
                self.version.problem(
                    f"DungMobs[{monster}] has {len(row)} column(s); expected a "
                    f"card chance at [{DUNGEON_CHANCE}]"
                )
                continue
            item = f"{CARD_PREFIX}{card}"
            self._offer(offers, item, row[DUNGEON_CHANCE], str(monster), DUNGEON)
            if float(row[DUNGEON_CHANCE]) > 0:
                found[item] = float(row[DUNGEON_CHANCE])
        return found
