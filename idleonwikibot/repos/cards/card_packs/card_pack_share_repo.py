"""Each card pack's pulls in sum, and each card set's and boss card's share of the packs' pulls."""

from __future__ import annotations

from collections import defaultdict

from idleonwikibot.core.text import distinct
from idleonwikibot.models.cards.card_packs.card_pack_odds import (
    BossCardShares,
    CardPackOdds,
    CardPackSummary,
    CardSetShares,
    CardShare,
    PackShare,
    SetShare,
)
from idleonwikibot.repos._core.base import Repository
from idleonwikibot.repos._core.places import Place
from idleonwikibot.repos.cards.card_packs.card_pack_entry_repo import CardPackEntryRepo
from idleonwikibot.repos.cards.card_packs.card_pack_odds_repo import CardPackOddsRepo
from idleonwikibot.repos.cards.card_repo import CardRepo

#: The card set whose cards are the boss cards, as `overrides/tables/item_tables.toml` names the sets.
BOSS_SET = "Bosses"


class CardPackSummaryRepo(Repository[CardPackSummary]):
    """One row per pack, keyed by its item id: each roll's passes, each pass's chance of a boss card, its first
    roll's sets and first card's borders, and its last roll's boss cards by their share of its boss pulls."""

    sections = ()
    place = Place("Card Packs", plumbing=True)

    packs: CardPackEntryRepo
    odds: CardPackOddsRepo
    cards: CardRepo

    def build(self) -> None:
        rolls: defaultdict[str, defaultdict[int, list[CardPackOdds]]] = defaultdict(lambda: defaultdict(list))
        for one in self.odds.as_list:
            rolls[one.pack][one.roll].append(one)
        for pack in self.packs.as_list:
            self.add(pack.pack, _summary(pack.pack, pack.passes, list(rolls[pack.pack].values()), self.cards))


def _summary(pack: str, passes: int, rolls: list[list[CardPackOdds]], cards: CardRepo) -> CardPackSummary:
    """One pack's summary from its rolls' cards, in roll order."""
    first = rolls[0] if rolls else []
    sets: defaultdict[str, float] = defaultdict(float)
    for one in first:
        sets[one.category] += one.chance
    later = [one.category for roll in rolls[1:] for one in roll if one.category not in sets]
    boss = [sum(one.chance for one in roll if one.category == BOSS_SET) for roll in rolls]
    by_pass = [0.0] * passes
    for roll, chance in zip(rolls, boss, strict=True):
        for at in roll[0].passes:
            by_pass[at] = chance
    last = rolls[-1] if rolls else []
    total = sum(one.chance for one in last if one.category == BOSS_SET)
    lead = first[0] if first else None
    card = cards.get(lead.item.removeprefix("Cards")) if lead is not None else None
    return CardPackSummary(
        pack=pack, passes=passes, rolls=[roll[0].passes for roll in rolls], boss_by_pass=by_pass,
        first_sets=[SetShare(category=name, chance=chance) for name, chance in sets.items()],
        later_sets=distinct(later),
        first_card=lead.item if lead is not None else None,
        first_requirement=card.tier_requirement if card is not None else None,
        first_pulls=lead.pulls if lead is not None else [],
        last_bosses=[CardShare(item=one.item, chance=one.chance / total)
                     for one in last if one.category == BOSS_SET and total > 0],
    )


class CardPackSetRepo(Repository[CardSetShares]):
    """One row per card set some pack's first pulls give, in the card album's order, keyed by the set: its
    share of each pack's first pulls, in the packs' order."""

    sections = ()
    place = Place("Card Packs")

    packs: CardPackSummaryRepo
    cards: CardRepo

    def build(self) -> None:
        held = [_shares_by_set(one) for one in self.packs.as_list]
        for name in distinct(one.category for one in self.cards.as_list if one.category):
            if any(name in shares for shares in held):
                self.add(name, CardSetShares(category=name, shares=[PackShare(chance=shares.get(name)) for shares in held]))


def _shares_by_set(pack: CardPackSummary) -> dict[str, float]:
    """The pack's first roll's share of each set it gives."""
    found: dict[str, float] = {}
    for one in pack.first_sets:
        found[one.category] = one.chance
    return found


class CardPackBossRepo(Repository[BossCardShares]):
    """One row per boss card some pack's last roll gives, keyed by its item id, in the order the packs first
    give it: its share of each pack's last roll's boss pulls, in the packs' order."""

    sections = ()
    place = Place("Card Packs", plumbing=True)

    packs: CardPackSummaryRepo

    def build(self) -> None:
        held = [_shares_by_card(one) for one in self.packs.as_list]
        for item in distinct(item for shares in held for item in shares):
            self.add(item, BossCardShares(item=item, shares=[PackShare(chance=shares.get(item)) for shares in held]))


def _shares_by_card(pack: CardPackSummary) -> dict[str, float]:
    """The pack's last roll's share of its boss pulls each boss card takes."""
    found: dict[str, float] = {}
    for one in pack.last_bosses:
        found[one.item] = one.chance
    return found
