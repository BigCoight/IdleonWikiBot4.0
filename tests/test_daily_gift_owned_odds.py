"""Owning a set's hat, cape or nametag moves that reward's odds onto the set's rarest reward."""

from __future__ import annotations

from collections.abc import Callable

from idleonwikibot.models.account.daily_gifts.daily_gift_set import DailyGiftSet
from idleonwikibot.repos._core.bound_rules import ValuedRepo
from idleonwikibot.repos._core.loader import Loader
from idleonwikibot.repos._core.version import Version
from idleonwikibot.repos.account.daily_gifts.daily_gift_set_repo import DailyGiftSetRepo
from idleonwikibot.repos.account.daily_gifts.daily_gift_value_repos import (
    DailyGiftOddsCapeOwnedRepo,
    DailyGiftOddsHatOwnedRepo,
    DailyGiftOddsNametagOwnedRepo,
    DailyGiftOddsRepo,
)


def _moves_to_the_rarest(version: Version, repository: type[ValuedRepo], owned: Callable[[DailyGiftSet], str]) -> None:
    loader = Loader.for_version(version)
    base = {key: one.value for key, one in loader.get(DailyGiftOddsRepo).items()}
    moved = {key: one.value for key, one in loader.get(repository).items()}
    for gift_set in loader.get(DailyGiftSetRepo).as_list:
        slot = gift_set.rewards().index(owned(gift_set))
        assert moved[f"{gift_set.set}:{slot}"] == 0
        assert moved[f"{gift_set.set}:0"] == base[f"{gift_set.set}:0"] + base[f"{gift_set.set}:{slot}"]


def _hat(one: DailyGiftSet) -> str:
    return str(one.hat)


def _cape(one: DailyGiftSet) -> str:
    return str(one.cape)


def _nametag(one: DailyGiftSet) -> str:
    return str(one.nametag)


def test_an_owned_hat_gives_its_odds_to_the_rarest(newest: Callable[[], Version]) -> None:
    _moves_to_the_rarest(newest(), DailyGiftOddsHatOwnedRepo, _hat)


def test_an_owned_cape_gives_its_odds_to_the_rarest(newest: Callable[[], Version]) -> None:
    _moves_to_the_rarest(newest(), DailyGiftOddsCapeOwnedRepo, _cape)


def test_enough_nametag_copies_give_its_odds_to_the_rarest(newest: Callable[[], Version]) -> None:
    _moves_to_the_rarest(newest(), DailyGiftOddsNametagOwnedRepo, _nametag)
