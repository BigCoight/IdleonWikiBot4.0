"""Every companion each Pet Mart counter has offered."""

from __future__ import annotations

from idleonwikibot.models.account.gem_shop.pet_mart_day import (
    PetMartOffer,
    PetMartPoolEntry,
)
from idleonwikibot.repos._core.base import Repository
from idleonwikibot.repos._core.places import Place
from idleonwikibot.repos.account.pet_mart.pet_mart_offer_repo import (
    MARTS,
    PetMartOfferRepo,
)


class PetMartPoolRepo(Repository[PetMartPoolEntry]):
    """Each companion of `PetMartOfferRepo` by counter, keyed ``mart:name``: ``Pet Mart``'s then ``Pet Mart+``'s,
    each by its newest full price, then name."""

    place = Place("Pet Mart")

    offers: PetMartOfferRepo

    def build(self) -> None:
        since = next(iter(self.offers.recorded().values()), None)
        for mart in MARTS:
            first: dict[str, PetMartOffer] = {}
            latest: dict[str, PetMartOffer] = {}
            for one in self.offers.of(mart):
                first.setdefault(one.name, one)
                latest[one.name] = one
            for one in sorted(latest.values(), key=by_price):
                self.add(f"{mart}:{one.name}", PetMartPoolEntry(
                    mart=mart, name=one.name, base=one.base, first=first[one.name].date, since=since))


def by_price(one: PetMartOffer) -> tuple[int, str]:
    """Cheapest full price first, then by name."""
    return one.base, one.name
