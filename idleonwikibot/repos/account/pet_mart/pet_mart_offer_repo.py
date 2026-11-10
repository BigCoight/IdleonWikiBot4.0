"""Each companion the Pet Mart and Pet Mart+ offered, by recorded shop day."""

from __future__ import annotations

from collections.abc import Sequence

from idleonwikibot.core.extract.evaluate_values import js_round
from idleonwikibot.core.store.published import pacific_day
from idleonwikibot.models._core.units import Percent
from idleonwikibot.models.account.gem_shop.pet_mart_day import PetMartOffer
from idleonwikibot.models.plumbing.server.tournament_level_up_history import (
    TournamentLevelUpHistory,
)
from idleonwikibot.models.plumbing.server.tournament_shop_history import (
    TournamentShopHistory,
)
from idleonwikibot.repos._core.base import Repository
from idleonwikibot.repos._core.places import Place
from idleonwikibot.repos.account.pet_mart.pet_mart_rules_record_facts import (
    PetMartRulesRecordFacts,
)
from idleonwikibot.repos.account.pets.companion_repo import CompanionRepo
from idleonwikibot.repos.plumbing.server.tournament_level_up_history_repo import (
    TournamentLevelUpHistoryRepo,
)
from idleonwikibot.repos.plumbing.server.tournament_shop_history_repo import (
    TournamentShopHistoryRepo,
)

#: The two counters, as the game's own screens name them.
SHOP = "Pet Mart"
LEVEL_UPS = "Pet Mart+"
MARTS = (SHOP, LEVEL_UPS)

#: A day's offer, from either history.
Offered = TournamentShopHistory | TournamentLevelUpHistory


class PetMartOfferRepo(Repository[PetMartOffer]):
    """Every offer of `TournamentShopHistoryRepo` (``Pet Mart``) and then `TournamentLevelUpHistoryRepo`
    (``Pet Mart+``), each counter's oldest day first, keyed ``mart:day:slot``. A companion is named by its
    `CompanionRepo` row; the badge is the percent off where the price's share of the full price is one the
    screen badges (`PetMartRulesRecordFacts`). A day that was never recorded has no rows."""

    place = Place("Pet Mart")

    shop: TournamentShopHistoryRepo
    level_ups: TournamentLevelUpHistoryRepo
    companions: CompanionRepo
    screen_rules: PetMartRulesRecordFacts

    def build(self) -> None:
        days: dict[str, list[Offered]] = {SHOP: by_day(self.shop.as_list), LEVEL_UPS: by_day(self.level_ups.as_list)}
        latest = max((one.shop_day for offers in days.values() for one in offers), default=None)
        for mart, offers in days.items():
            slots: dict[int, int] = {}
            for one in offers:
                slot = slots[one.shop_day] = slots.get(one.shop_day, 0) + 1
                self.add(f"{mart}:{one.shop_day}:{slot}", PetMartOffer.from_record(
                    one, mart=mart, day=one.shop_day, slot=slot, name=self._name(one), base=one.base_price,
                    was=one.base_price if one.price != one.base_price else None, discount=self._badge(one),
                    date=pacific_day(one.taken), latest=one.shop_day == latest))

    def recorded(self) -> dict[int, str | None]:
        """Every recorded shop day, oldest first, and its US Pacific date (its first offer's)."""
        found: dict[int, str | None] = {}
        for one in self.as_list:
            found.setdefault(one.day, one.date)
        return dict(sorted(found.items()))

    def of(self, mart: str) -> list[PetMartOffer]:
        """A counter's offers, oldest day first."""
        return [one for one in self.as_list if one.mart == mart]

    def _name(self, one: Offered) -> str:
        known = self.companions.get(one.companion_id) if one.companion_id else None
        if known is None:
            self.version.problem(f"Pet Mart: no companion {one.companion_id or one.companion!r}")
            return str(one.companion_id or one.companion)
        return known.shown_name

    def _badge(self, one: Offered) -> int | None:
        rules = self.screen_rules.row()
        # The screen's ``round(price / full price * 100)``: JavaScript's Math.round.
        shown = int(js_round(Percent.of_fraction(one.price / one.base_price))) if one.base_price else 100
        if rules is None or shown not in rules.badges:
            return None
        return 100 - shown


def by_day(offers: Sequence[Offered]) -> list[Offered]:
    """Offers, oldest shop day first, each day's in the server's order."""
    return sorted(offers, key=shop_day_of)


def shop_day_of(one: Offered) -> int:
    """An offer's shop day."""
    return one.shop_day
