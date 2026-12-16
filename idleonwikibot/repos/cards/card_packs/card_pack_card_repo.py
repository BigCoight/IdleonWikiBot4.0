"""Each card a card pack gives, with the odds of one pack giving it."""

from __future__ import annotations

import math

from idleonwikibot.models.cards.card_packs.card_pack_card import CardPackCard
from idleonwikibot.models.cards.card_packs.card_pack_odds import CardPack, CardPackOdds
from idleonwikibot.repos._core.base import Repository
from idleonwikibot.repos._core.places import Place
from idleonwikibot.repos.cards.card_packs.card_pack_entry_repo import CardPackEntryRepo
from idleonwikibot.repos.cards.card_packs.card_pack_odds_repo import CardPackOddsRepo


class CardPackCardRepo(Repository[CardPackCard]):
    """One row per pack and card, keyed ``pack:card``, for a new account.

    Read from the pack's rolls (`CardPackOddsRepo`): the card's chance on each pass is that of the roll
    covering it, and ``chance`` that of at least one copy from one pack, ``1 - prod(1 - p)`` over its
    passes: each pass is its own roll. ``quantity`` is the copies every pull of the card states, where they
    state one literal; None where a pull computes its amount (a border's tier).
    """

    sections = ()
    place = Place("Card Packs", plumbing=True)

    packs: CardPackEntryRepo
    odds: CardPackOddsRepo

    def build(self) -> None:
        for pack in self.packs.as_list:
            rows: dict[str, list[CardPackOdds]] = {}
            for one in self.odds.as_list:
                if one.pack == pack.pack:
                    rows.setdefault(one.item, []).append(one)
            for item, held in rows.items():
                self.add(f"{pack.pack}:{item}", _card(pack, item, held))


def _card(pack: CardPack, item: str, rows: list[CardPackOdds]) -> CardPackCard:
    """One card of the pack from the rolls that give it."""
    per_pass = [0.0] * pack.passes
    for one in rows:
        for at in one.passes:
            per_pass[at] = one.chance
    stated = {pull.cards if pull.code is None else None for one in rows for pull in one.pulls}
    return CardPackCard(pack=pack.pack, item=item, passes=pack.passes, per_pass=per_pass,
                        chance=1 - math.prod(1 - chance for chance in per_pass),
                        quantity=next(iter(stated)) if len(stated) == 1 else None)
