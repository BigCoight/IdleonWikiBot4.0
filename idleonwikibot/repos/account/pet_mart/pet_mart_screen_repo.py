"""The Pet Mart's screen on its newest recorded day, and the days recorded."""

from __future__ import annotations

from idleonwikibot.models.account.gem_shop.pet_mart_day import (
    PetMartRecord,
    PetMartScreen,
)
from idleonwikibot.repos._core.base import Repository
from idleonwikibot.repos._core.places import Place
from idleonwikibot.repos.account.pet_mart.pet_mart_offer_repo import PetMartOfferRepo
from idleonwikibot.repos.account.pet_mart.pet_mart_rules_record_facts import (
    PetMartRulesRecordFacts,
)


class PetMartScreenRepo(Repository[PetMartScreen]):
    """One row, ``screen``: the newest day of `PetMartOfferRepo` and its date, and the screen's badges as percents
    off, its slots and when Pet Mart+ opens (`PetMartRulesRecordFacts`; None where the build has no rules)."""

    place = Place("Pet Mart", plumbing=True)

    offers: PetMartOfferRepo
    screen_rules: PetMartRulesRecordFacts

    def build(self) -> None:
        rules = self.screen_rules.row()
        recorded = self.offers.recorded()
        last = max(recorded, default=None)
        self.add("screen", PetMartScreen(
            day=last, date=recorded.get(last) if last is not None else None,
            badges=[100 - one for one in rules.badges] if rules else [],
            slots=rules.slots if rules else None, least_companions=rules.least_companions if rules else None))


class PetMartRecordRepo(Repository[PetMartRecord]):
    """One row, ``record``: how many days `PetMartOfferRepo` holds, and the first's and the last's date."""

    place = Place("Pet Mart", plumbing=True)

    offers: PetMartOfferRepo

    def build(self) -> None:
        dates = list(self.offers.recorded().values())
        self.add("record", PetMartRecord(days=len(dates), first_date=dates[0] if dates else None,
                                         last_date=dates[-1] if dates else None))
