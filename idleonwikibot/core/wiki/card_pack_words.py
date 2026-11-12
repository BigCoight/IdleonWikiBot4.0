"""How the card pack pages word a pack: its one-line summary, what its odds depend on, the player states a
card's chance is told under, and the packs' column heads."""

from __future__ import annotations

import math
from collections.abc import Callable, Sequence

from idleonwikibot.core.wiki.numbers import chance_text, to_places
from idleonwikibot.core.wiki.words import listed, ordinal
from idleonwikibot.models._core.base import Model
from idleonwikibot.models._core.types import Numeric
from idleonwikibot.models._core.units import Percent
from idleonwikibot.models.account.guild_bonuses.roll_outcome import AccountTest, CardTest
from idleonwikibot.models.cards.card_packs.card_pack_odds import (
    CardPackSummary,
    CardPull,
    PlayerStateChance,
    SetShare,
)
from idleonwikibot.overrides.constants import bot_parameter
from idleonwikibot.repos._core.overrides.saves import confirmed_name

#: The save attribute the account's slots are read from.
ACCOUNT = "OptionsListAccount"

#: How near 1 a pass's chance of a boss card is to count as always one: the float sum's own noise.
ALWAYS = bot_parameter(1e-9, why="the float noise in a sum of shares that the code makes exactly 1")


class CardAtom(Model):
    """A card's level compared with a number, as a page reads a state: ``Radiant Amarok < 4``."""

    card: str
    op: str
    level: Numeric


class AccountAtom(Model):
    """An account slot compared with a number, with the name the save indexes confirm for it."""

    account: int
    name: str | None
    op: str
    value: Numeric


class Given(Model):
    """The copies one of a card's pulls gives."""

    cards: Numeric | None


class StateShown(Model):
    """A card's chance while the player's state its outcome tests holds: each account slot, then each card."""

    when: list[AccountAtom | CardAtom]
    chance: Numeric


def pulls_given(pulls: Sequence[CardPull]) -> list[Given]:
    """The copies each of a card's pulls gives, fewest first."""
    return [Given(cards=one.cards) for one in pulls]


def states_shown(enemy_name: Callable[[str], str], states: Sequence[PlayerStateChance]) -> list[StateShown]:
    """A card's chance under each player state, its tests as the page reads them."""
    return [StateShown(when=[*map(account_atom, one.account_tests),
                             *(card_atom(enemy_name, test) for test in one.card_tests)], chance=one.chance)
            for one in states]


def set_heading(category: str) -> str:
    """A card set's heading, as the card album writes it: ``Blunder Hills Cards``."""
    return f"{category} Cards"


def card_atom(enemy_name: Callable[[str], str], test: CardTest) -> CardAtom:
    """A card test as the page reads it: the card by its monster's name."""
    return CardAtom(card=enemy_name(test.card), op=test.comparison.value, level=test.level)


def account_atom(test: AccountTest) -> AccountAtom:
    """An account test as the page reads it, named where the save indexes confirm the slot."""
    return AccountAtom(account=test.slot, name=confirmed_name(ACCOUNT, (test.slot,)), op=test.comparison.value,
                       value=test.value)


def depends_on(enemy_name: Callable[[str], str], cards: Sequence[str], slots: Sequence[int]) -> str:
    """What a pack's odds depend on, in words: each card whose level a test reads and each account slot."""
    said = [f"the {enemy_name(card)} Card's level" for card in cards] + [f"account slot {slot}" for slot in slots]
    return listed(sorted(said))


def whole_percent(fraction: float) -> str:
    """A fraction as a whole percent, as the shop's pictures write a share: ``0.2857`` is ``29%``."""
    return f"{Percent.of_fraction(fraction):.0f}%"


def border_shares(borders: Sequence[float]) -> str:
    """A roll's border shares: ``50% / 35% / 15%``."""
    return " / ".join(whole_percent(one) for one in borders)


def roll_key(pack: str, roll: int) -> str:
    """A roll's note key: the pack and its first pass (``CardPack3:3``)."""
    return f"{pack}:{roll}"


def boss_head(name: str, pack: CardPackSummary) -> str:
    """A pack's column head in the boss cards' table: its name, and how often a first pull is a boss card."""
    boss = pack.boss_by_pass[0] if pack.boss_by_pass else 0.0
    return name + (f"<br><small>a boss card: {chance_text(boss)}</small>" if boss > 0 else "")


def card_level(amount: float, requirement: float) -> int:
    """The card level a pull's copies reach: ``N * k^2 + 1`` copies is level ``k + 1``."""
    return 1 + int(to_places(math.sqrt(max(amount - 1, 0) / requirement), 0)) if requirement else 1


def summary_of(pack: CardPackSummary | None) -> str | None:
    """The pack's one line (:func:`pack_summary`), where there is a pack."""
    return None if pack is None else pack_summary(pack)


def pack_summary(pack: CardPackSummary) -> str:
    """The pack in one line, for a new account.

    How many cards it gives, from which sets (largest share of the first pulls first), whether a pass is
    always a boss card or else how often one card at least is, and each border's share with the card level
    its copies reach. The game's shop shows the same as a picture, rounded (Spirit: 30% / 35% / 35% against
    the code's 29% / 35% / 36%).
    """
    named = [one.category for one in sorted(pack.first_sets, key=_largest_first)] + pack.later_sets
    sentence = [f"Contains {pack.passes} cards from these sets: {listed(named)}." if len(named) > 1
                else f"Contains {pack.passes} cards from the {listed(named)} set."]
    always = [at for at, chance in enumerate(pack.boss_by_pass) if chance >= 1 - ALWAYS]
    if always:
        sentence.append(f"The {' and '.join(ordinal(at + 1) for at in always)} is always a Boss card.")
    elif any(pack.boss_by_pass):
        none = math.prod(1 - chance for chance in pack.boss_by_pass)
        sentence.append(f"At least one is a Boss card {whole_percent(1 - none)} of the time.")
    if pack.first_card is not None and pack.first_requirement is not None:
        borders = [_border(one, pack.first_requirement) for one in pack.first_pulls if one.cards is not None]
        sentence.append(f"Borders: {', '.join(borders)}.")
    return " ".join(sentence)


def _largest_first(one: SetShare) -> float:
    return -one.chance


def _border(one: CardPull, requirement: float) -> str:
    return f"{whole_percent(one.share)} Lv {card_level(one.cards or 0.0, requirement)}"
