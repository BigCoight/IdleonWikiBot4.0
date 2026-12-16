"""The Daily Gifts rules' numbers on a fresh account: each reward's chance, each box's quantity,
each plushie level's copies, and the sets and levels open."""

from __future__ import annotations

from collections.abc import Mapping

from idleonwikibot.core.logic.rule_environment import GameValue
from idleonwikibot.facts.account.daily_gifts.daily_gift_rules import DAILY_GIFT_RULES
from idleonwikibot.overrides.constants.account.daily_gifts import NAMETAG_COPIES
from idleonwikibot.repos._core.bound_rules import ValuedRepo
from idleonwikibot.repos._core.declared_sections import KEY_PARTS
from idleonwikibot.repos._core.overrides.saves import named_slot
from idleonwikibot.repos._core.places import Place
from idleonwikibot.repos._core.rule_declaration import Mode, Rule
from idleonwikibot.repos.account.daily_gifts.daily_gift_row_repos import (
    DailyGiftBoxRepo,
    DailyGiftPlushieLevelRepo,
    DailyGiftRewardRepo,
)
from idleonwikibot.repos.account.daily_gifts.daily_gift_set_repo import DailyGiftSetRepo


class DailyGiftOddsRepo(ValuedRepo):
    """`RewardOdds(set, slot)`: a reward's chance in a gift box, before any gear is owned."""

    place = Place("Daily Gifts")
    declared = Rule(DAILY_GIFT_RULES, "RewardOdds", over=DailyGiftRewardRepo, terms=(("t", "set"), ("i", "slot")), mode=Mode.VALUED)


class DailyGiftQuantityRepo(ValuedRepo):
    """`RewardQTY(box)`: how many rewards a box type gives."""

    place = Place("Daily Gifts")
    declared = Rule(DAILY_GIFT_RULES, "RewardQTY", over=DailyGiftBoxRepo, terms=(("t", "box"),), mode=Mode.VALUED)


class DailyGiftLevelCopiesRepo(ValuedRepo):
    """`PlushieLvREQ(level)`: the copies a plushie level needs."""

    place = Place("Daily Gifts")
    declared = Rule(DAILY_GIFT_RULES, "PlushieLvREQ", over=DailyGiftPlushieLevelRepo, terms=(("t", "level"),), mode=Mode.VALUED)


class DailyGiftSetsOpenRepo(ValuedRepo):
    """`SetsAvailable`: how many sets the calendar draws from."""

    place = Place("Daily Gifts", plumbing=True)
    declared = Rule(DAILY_GIFT_RULES, "SetsAvailable", mode=Mode.VALUED)


class DailyGiftTopLevelRepo(ValuedRepo):
    """`PlushieLvMax`: a plushie's top level."""

    place = Place("Daily Gifts", plumbing=True)
    declared = Rule(DAILY_GIFT_RULES, "PlushieLvMax", mode=Mode.VALUED)


class DailyGiftOddsHatOwnedRepo(ValuedRepo):
    """`RewardOdds(set, slot)` once each set's hat is on the Hat Rack: its share moves to the rarest reward."""

    sets: DailyGiftSetRepo
    place = Place("Daily Gifts")
    declared = DailyGiftOddsRepo.declared

    def given(self) -> Mapping[tuple[str, tuple[int | str, ...]], GameValue]:
        return {named_slot("Hats on the Hat Rack"): [one.hat for one in self.sets.as_list]}


class DailyGiftOddsCapeOwnedRepo(ValuedRepo):
    """`RewardOdds(set, slot)` once each set's cape is on the Cape Vine: its share moves to the rarest reward."""

    sets: DailyGiftSetRepo
    place = Place("Daily Gifts")
    declared = DailyGiftOddsRepo.declared

    def given(self) -> Mapping[tuple[str, tuple[int | str, ...]], GameValue]:
        return {named_slot("Capes on the Cape Vine"): [one.cape for one in self.sets.as_list]}


class DailyGiftOddsNametagOwnedRepo(ValuedRepo):
    """`RewardOdds(set, slot)` once each set's nametag has `NAMETAG_COPIES` copies: its share moves to the
    rarest reward."""

    sets: DailyGiftSetRepo
    place = Place("Daily Gifts")
    declared = DailyGiftOddsRepo.declared

    def given(self) -> Mapping[tuple[str, tuple[int | str, ...]], GameValue]:
        return {named_slot("Nametag copies owned"): NAMETAG_COPIES}

    def build(self) -> None:
        super().build()
        held = dict(self.items())
        kept = [str(one.set) for one in self.sets.as_list
                if (found := held.get(f"{one.set}{KEY_PARTS}{one.rewards().index(one.nametag)}")) is not None
                and found.value != 0]
        if kept:
            self.version.problem(f"RewardOdds keeps the nametag's odds at {NAMETAG_COPIES} copies in set(s) {', '.join(kept)}")
