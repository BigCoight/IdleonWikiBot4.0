"""A card pack's odds for a new account: each roll's cards, the shares of each pack's sets and boss cards."""

from __future__ import annotations

from idleonwikibot.models._core.base import Model
from idleonwikibot.models._core.types import Count, Numeric
from idleonwikibot.models.account.guild_bonuses.roll_outcome import (
    AccountTest,
    CardTest,
    RollOutcome,
)


class CardPack(Model):
    """One pack the inventory opens: how many cards it pulls and the outcomes of one pull."""

    #: The pack's item id (``CardPack3``).
    pack: str
    passes: Count
    outcomes: list[RollOutcome]

    def render(self) -> str:
        return self.pack


class CardPull(Model):
    """One amount a card's pull gives, and the share of the card's pulls that give it."""

    #: The copies; None where the amount's code reads a term the rule environment does not answer.
    cards: Numeric | None
    share: Numeric
    #: The amount's code, where the pull computes it rather than stating a literal.
    code: str | None = None

    class Meta:
        hide = ("code",)


class PlayerStateChance(Model):
    """A card's chance on a roll while the player's state its outcome tests holds: each account slot and
    card level tested, as the code compares them."""

    account_tests: list[AccountTest] = []
    card_tests: list[CardTest] = []
    chance: Numeric


class RolledCard(Model):
    """One card one pass of a pack can give a new account: its chance, the amounts its pulls give, and its
    chance under each player state its outcomes test."""

    #: The card's item id.
    item: str
    #: The card's set, as the card album heads it.
    category: str
    chance: Numeric
    #: Each amount a pull gives, fewest first; one computed from code the environment refuses last.
    pulls: list[CardPull]
    #: The card's chance under each player state its outcomes test, past the pass's own tests.
    player_states: list[PlayerStateChance] = []

    def render(self) -> str:
        return self.item


class CardPackOdds(RolledCard):
    """One card one roll of a pack can give a new account.

    A roll is the passes that give the same cards at the same odds, named by its first pass.
    """

    pack: str
    roll: Count
    passes: list[Count]
    #: The roll's border shares: those of its first card's pulls.
    borders: list[Numeric]
    #: What the pack's odds depend on: the cards whose level a test reads, and the account slots.
    reads_cards: list[str] = []
    reads_slots: list[Count] = []

    class Meta:
        hide = ("reads_cards", "reads_slots")

    def render(self) -> str:
        return f"{self.pack} {self.roll}: {self.item}"


class SetShare(Model):
    """A card set's share of a roll's pulls."""

    category: str
    chance: Numeric


class CardShare(Model):
    """One card's share of a pack's boss pulls."""

    item: str
    chance: Numeric


class CardPackSummary(Model):
    """One pack's pulls in sum: the passes of each roll, each pass's boss chance, its first roll's sets and
    borders, and its last roll's boss cards."""

    pack: str
    passes: Count
    #: The passes each roll covers, in roll order.
    rolls: list[list[Count]]
    #: Each pass's chance of a card from the boss set.
    boss_by_pass: list[Numeric]
    #: The first roll's share of each set, in the order its cards come.
    first_sets: list[SetShare]
    #: The sets only a later roll gives, in the order their cards come.
    later_sets: list[str]
    #: The first roll's first card, its first-star requirement, and the amounts its pulls give.
    first_card: str | None = None
    first_requirement: Numeric | None = None
    first_pulls: list[CardPull] = []
    #: Each boss card's share of the last roll's boss pulls.
    last_bosses: list[CardShare] = []

    def render(self) -> str:
        return self.pack


class PackShare(Model):
    """A share in one pack, in the packs' order; None where the pack gives none."""

    chance: Numeric | None


class CardSetShares(Model):
    """One card set's share of each pack's first pulls."""

    category: str
    shares: list[PackShare]

    def render(self) -> str:
        return self.category


class BossCardShares(Model):
    """One boss card's share of each pack's last roll's boss pulls."""

    item: str
    shares: list[PackShare]

    def render(self) -> str:
        return self.item
