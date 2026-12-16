"""How often each Pet Mart counter offered each companion."""

from __future__ import annotations

from collections.abc import Sequence

from idleonwikibot.models.account.gem_shop.pet_mart_day import PetMartOffer, PetMartStat
from idleonwikibot.repos._core.base import Repository
from idleonwikibot.repos._core.places import Place
from idleonwikibot.repos.account.pet_mart.pet_mart_offer_repo import (
    MARTS,
    PetMartOfferRepo,
)


class PetMartStatRepo(Repository[PetMartStat]):
    """Each companion of `PetMartOfferRepo` by counter, keyed ``mart:name``: ``Pet Mart``'s then ``Pet Mart+``'s,
    the most often seen first, then by name. Shares are of the recorded days of either counter; a gap is
    counted only where every day between two appearances was recorded (`recorded_gaps`)."""

    place = Place("Pet Mart")

    offers: PetMartOfferRepo

    def build(self) -> None:
        days = list(self.offers.recorded())
        for mart in MARTS:
            by_name: dict[str, list[PetMartOffer]] = {}
            for one in self.offers.of(mart):
                by_name.setdefault(one.name, []).append(one)
            for name, seen in sorted(by_name.items(), key=most_seen):
                gaps = recorded_gaps([one.day for one in seen], days)
                badges = [one.discount for one in seen if one.discount is not None]
                self.add(f"{mart}:{name}", PetMartStat(
                    mart=mart, name=name, base=seen[-1].base, seen=len(seen), share=len(seen) / len(days),
                    discounted=len(badges), deepest=max(badges, default=None), last=seen[-1].date,
                    mean_gap=sum(gaps) / len(gaps) if gaps else None,
                    longest_gap=max(gaps, default=None), days=len(days)))


def most_seen(pair: tuple[str, list[PetMartOffer]]) -> tuple[int, str]:
    """The most often seen companion first, then by name."""
    return -len(pair[1]), pair[0]


def recorded_gaps(appeared: Sequence[int], recorded: Sequence[int]) -> list[int]:
    """The days between each two appearances, where every day between them was recorded.

    A gap spanning a day nobody read could be shorter than it looks, so it is
    left out rather than counted long.
    """
    held = set(recorded)
    found: list[int] = []
    for before, after in zip(appeared, appeared[1:], strict=False):
        if all(day in held for day in range(before + 1, after)):
            found.append(after - before)
    return found
