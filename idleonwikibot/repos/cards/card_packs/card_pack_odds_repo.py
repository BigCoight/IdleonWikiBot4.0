"""Each card a card pack's roll can give a new account, with its chance and the amounts a pull gives."""

from __future__ import annotations

from collections import defaultdict
from dataclasses import dataclass, field

from idleonwikibot.core.logic.run_rule import RuleRefused
from idleonwikibot.core.text import distinct
from idleonwikibot.models.account.guild_bonuses.roll_outcome import RollOutcome
from idleonwikibot.models.cards.card_packs.card_pack_odds import (
    CardPack,
    CardPackOdds,
    CardPull,
    PlayerStateChance,
    RolledCard,
)
from idleonwikibot.repos._core.base import Repository
from idleonwikibot.repos._core.names import NameSource
from idleonwikibot.repos._core.places import Place
from idleonwikibot.repos.cards.card_packs.card_pack_entry_repo import CardPackEntryRepo
from idleonwikibot.repos.cards.card_packs.pack_tests import PackTests, pack_cards
from idleonwikibot.repos.cards.card_repo import CardRepo
from idleonwikibot.repos.plumbing.text.display_name_repo import DisplayNameRepo

#: What a pull's amount is keyed by: its code, else its literal.
type AmountKey = tuple[str | None, float | None]

#: A player state an outcome tests, by the tests' code: the outcome naming it, and the chance under it.
type Tested = dict[tuple[str, ...], tuple[RollOutcome, float]]


def _amounts() -> defaultdict[AmountKey, float]:
    return defaultdict(float)


@dataclass
class _Pass:
    """One pass's cards, in the order its outcomes name them: each card's chance, its chance by the amount a
    pull gives, and its chance under each player state its outcomes test."""

    order: list[str] = field(default_factory=list[str])
    chance: defaultdict[str, float] = field(default_factory=lambda: defaultdict(float))
    given: defaultdict[str, defaultdict[AmountKey, float]] = field(default_factory=lambda: defaultdict(_amounts))
    states: defaultdict[str, Tested] = field(default_factory=lambda: defaultdict(dict))


class CardPackOddsRepo(Repository[CardPackOdds]):
    """One row per pack, roll and card a new account can draw, keyed ``pack:roll:card``.

    **The odds are a new account's.** Each test on an outcome's path is run in the rule environment
    (`PackTests`): the pass number bound to each pass in turn, a card's level 0, an account slot the
    fresh-account profile's. A set's chance is shared evenly by its cards. The passes that give the same
    cards at the same odds are one roll, named by its first pass.

    **A pull gives one card or a tier's worth**: a second draw (the card's border) sets the copies, 1 or
    ``N * k^2 + 1`` with ``N`` the card's first-star requirement; each card carries the amounts and the
    share of its pulls that give each. A card a new account cannot draw is left out, as is one the game
    gives no name (``CardsF1``, a placeholder); a test the environment cannot run is reported and its
    outcome counted as not given.
    """

    sections = ()
    place = Place("Card Packs", plumbing=True)

    packs: CardPackEntryRepo
    cards: CardRepo
    names: DisplayNameRepo

    def build(self) -> None:
        tests = PackTests(self)
        for pack in self.packs.as_list:
            reads_cards = sorted({test.card for one in pack.outcomes for test in one.card_tests})
            reads_slots = sorted({test.slot for one in pack.outcomes for test in one.account_tests})
            for passes, drawn in self._rolls(pack, tests):
                borders = [one.share for one in drawn[0].pulls] if drawn else []
                for one in drawn:
                    self.add(f"{pack.pack}:{passes[0]}:{one.item}", CardPackOdds.from_record(
                        one, pack=pack.pack, roll=passes[0], passes=passes, borders=borders,
                        reads_cards=reads_cards, reads_slots=reads_slots))

    def _rolls(self, pack: CardPack, tests: PackTests) -> list[tuple[list[int], list[RolledCard]]]:
        """The pack's distinct rolls, each with the passes it covers, in pass order."""
        found: list[tuple[list[int], list[RolledCard]]] = []
        for at in range(pack.passes):
            drawn = self._cards(self._pass(pack, tests, at), tests)
            same = next((passes for passes, held in found if held == drawn), None)
            if same is not None:
                same.append(at)
            else:
                found.append(([at], drawn))
        return found

    def _pass(self, pack: CardPack, tests: PackTests, at: int) -> _Pass:
        """Pass ``at``'s cards, each outcome's chance shared evenly by its cards."""
        drawn = _Pass()
        for one in pack.outcomes:
            cards = pack_cards(one)
            try:
                if not cards or not tests.pass_holds(one, at):
                    continue
                tested = tuple(tests.player_tests(one))
                given = all(tests.holds(test, at) for test in tested)
            except RuleRefused as error:
                self.refused(f"card pack {pack.pack} {one.index}", error)
                continue
            drawn.order += cards
            share = (one.chance or 0) / len(cards)
            for card in cards:
                if given:
                    drawn.chance[card] += share
                    drawn.given[card][_amount_key(one)] += share
                if tested:
                    held = drawn.states[card].get(tested, (one, 0.0))
                    drawn.states[card][tested] = (held[0], held[1] + share)
        return drawn

    def _cards(self, drawn: _Pass, tests: PackTests) -> list[RolledCard]:
        """Each card the pass gives a new account, in the order its outcomes name it."""
        rows: list[RolledCard] = []
        for item in distinct(drawn.order):
            chance = drawn.chance.get(item, 0.0)
            if chance <= 0 or self.names.resolved(NameSource.ITEM, item) is None:
                continue
            card = self.cards.get(item.removeprefix("Cards"))
            requirement = float(card.tier_requirement) if card is not None else None
            pulls = sorted((CardPull(cards=tests.amount(code, literal, requirement), share=share / chance, code=code)
                            for (code, literal), share in drawn.given[item].items()), key=_pull_order)
            states = [PlayerStateChance(account_tests=one.account_tests, card_tests=one.card_tests, chance=share)
                      for one, share in drawn.states[item].values()]
            rows.append(RolledCard(item=item, category=card.category if card is not None else "", chance=chance,
                                   pulls=pulls, player_states=states))
        return rows


def _amount_key(one: RollOutcome) -> AmountKey:
    """What the outcome's pull gives, as its code states it: the code, else the literal (1 where none)."""
    if one.quantity_computed:
        return one.quantity_computed, None
    return None, float(one.quantity) if one.quantity is not None else 1.0


def _pull_order(one: CardPull) -> tuple[bool, float]:
    """Fewest copies first; an amount the environment cannot work out last."""
    return one.cards is None, one.cards or 0.0
