"""How often each card drops, gathered from every table that mentions one."""

from __future__ import annotations

from typing import Any

from idleonwikibot.models.item.card_drop_chance import CardDropChance
from idleonwikibot.repos.base import Repository
from idleonwikibot.repos.card.card_repo import CardRepo
from idleonwikibot.repos.names import NameSource

#: Columns of a `MonsterDrops` row: what drops, how often, how many, and a
#: fourth the tables fill with `N/A`.
DROP_ITEM, DROP_CHANCE = 0, 1

#: Which lists of a `FishPools` entry hold the cards and their chances. The
#: entry is six parallel lists -- fish, three ladders of numbers, then these two
#: -- and only position says which is which.
POOL_CARDS, POOL_CHANCES = 4, 5

#: Where a `DungMobs` row keeps its card chance. 3.0 read `[7]` with no comment;
#: it is the last column of an eight-column row and the only one that lines up
#: with the overworld table's card entries.
DUNGEON_CHANCE = 7

#: Item names for cards begin with this. The drop tables list cards alongside
#: ordinary loot, and there is nothing else marking one.
CARD_PREFIX = "Cards"


class CardDropChanceRepo(Repository[CardDropChance]):
    """Card drop chances, keyed by the card item's internal name.

    Three tables list cards and they disagree with each other, so the highest
    chance wins -- see :class:`CardDropChance` for why, and for what 3.0's
    read-order-dependent answer cost. Gathering into a dictionary first also
    keeps the base class's duplicate-key reporting quiet: a card appearing in
    several tables is ordinary, not a fault in the game's data.
    """

    sections = ("MonsterDrops", "FishPools", "DungMobs")
    category = "Item"
    ts_keyed = True
    names_from = NameSource.ITEM

    cards: CardRepo

    def build(self) -> None:
        best: dict[str, float] = {}
        self._read_monsters(best)
        self._read_fish_pools(best)
        self._read_dungeons(best)
        for name, chance in best.items():
            self.add(name, CardDropChance(drop_chance=chance))

    @staticmethod
    def _offer(best: dict[str, float], name: str, chance: Any) -> None:
        value = float(chance)
        if value > best.get(name, -1.0):
            best[name] = value

    def _read_monsters(self, best: dict[str, float]) -> None:
        for monster, drops in self.section("MonsterDrops").items():
            for index, row in enumerate(drops):
                if len(row) <= DROP_CHANCE:
                    self.version.problem(
                        f"MonsterDrops[{monster}][{index}] has {len(row)} "
                        f"column(s), too few to hold a drop chance"
                    )
                    continue
                if not str(row[DROP_ITEM]).startswith(CARD_PREFIX):
                    continue
                self._offer(best, row[DROP_ITEM], row[DROP_CHANCE])

    def _read_fish_pools(self, best: dict[str, float]) -> None:
        for pool, lists in self.section("FishPools").items():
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
                self._offer(best, name, chance)

    def _read_dungeons(self, best: dict[str, float]) -> None:
        # The dungeon table is keyed by monster, not by card, so it needs the
        # card list to say which card each monster drops. Monsters with no card
        # -- 9 of the 49 in 1.19 -- are simply not carded, which is not a fault.
        by_monster = {card.monster: card.id for _, card in self.cards.items()}
        for monster, row in self.section("DungMobs").items():
            card = by_monster.get(monster)
            if card is None:
                continue
            if len(row) <= DUNGEON_CHANCE:
                self.version.problem(
                    f"DungMobs[{monster}] has {len(row)} column(s); expected a "
                    f"card chance at [{DUNGEON_CHANCE}]"
                )
                continue
            self._offer(best, f"{CARD_PREFIX}{card}", row[DUNGEON_CHANCE])
