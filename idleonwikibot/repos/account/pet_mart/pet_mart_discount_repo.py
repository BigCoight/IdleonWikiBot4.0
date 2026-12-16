"""How often each Pet Mart counter wore each discount badge."""

from __future__ import annotations

from idleonwikibot.models.account.gem_shop.pet_mart_day import PetMartDiscount
from idleonwikibot.repos._core.base import Repository
from idleonwikibot.repos._core.places import Place
from idleonwikibot.repos.account.pet_mart.pet_mart_offer_repo import (
    MARTS,
    PetMartOfferRepo,
)
from idleonwikibot.repos.account.pet_mart.pet_mart_rules_record_facts import (
    PetMartRulesRecordFacts,
)


class PetMartDiscountRepo(Repository[PetMartDiscount]):
    """Each badge the screen draws (`PetMartRulesRecordFacts`) by counter, keyed ``mart:discount``, and how many of
    the counter's offers in `PetMartOfferRepo` wore it."""

    place = Place("Pet Mart")

    offers: PetMartOfferRepo
    screen_rules: PetMartRulesRecordFacts

    def build(self) -> None:
        rules = self.screen_rules.row()
        for mart in MARTS:
            counted = [one.discount for one in self.offers.of(mart)]
            for shown in rules.badges if rules else []:
                off = 100 - shown
                times = counted.count(off)
                self.add(f"{mart}:{off}", PetMartDiscount(
                    mart=mart, discount=off, times=times, share=times / len(counted) if counted and times else None))
