"""``Module:PetMart/data.json``: the Pet Mart's latest offer, what it has offered, and how often.

The shop is the tournament's: the server sends five companions a day with a
full price and a price, and the screen badges a discount (``pet_mart_rules``).
Pet Mart+ sells companion level-ups the same way, once a player owns all five
of the day's companions. **The server chooses the offer**; nothing in the
game's files holds the pool or the shop's full prices, so every row here is a
day the server was read (``TournamentShopHistoryRepo``,
``TournamentLevelUpHistoryRepo``).

A day that was never recorded is unknown, not empty: shares are of recorded
days, and a gap between two appearances is counted only where every day
between them was recorded.
"""

from __future__ import annotations

import functools
from collections.abc import Sequence
from typing import Any

from idleonwikibot.core.wiki import columns as col
from idleonwikibot.core.wiki.pacific import pacific_date
from idleonwikibot.core.wiki.schedule import readings_of
from idleonwikibot.core.wiki.subject import Subject, Table
from idleonwikibot.models.plumbing.server.tournament_level_up_history import (
    TournamentLevelUpHistory,
)
from idleonwikibot.models.plumbing.server.tournament_shop_history import (
    TournamentShopHistory,
)
from idleonwikibot.overrides.constants import bot_parameter, wiki_choice
from idleonwikibot.repos._core.places import Place
from idleonwikibot.repos.account.gem_shop.gem_shop_evolving_bundle_repo import (
    GemShopEvolvingBundleRepo,
)
from idleonwikibot.repos.account.pet_mart.pet_mart_rules_record_facts import (
    PetMartRulesRecordFacts,
)
from idleonwikibot.repos.account.pets.companion_repo import CompanionRepo
from idleonwikibot.repos.plumbing.server.server_var_repo import ServerVarRepo
from idleonwikibot.repos.plumbing.server.tournament_level_up_history_repo import (
    TournamentLevelUpHistoryRepo,
)
from idleonwikibot.repos.plumbing.server.tournament_shop_history_repo import (
    TournamentShopHistoryRepo,
)

#: The two counters, as the game's own screens name them.
SHOP = "Pet Mart"
LEVEL_UPS = "Pet Mart+"

#: How many recorded days a graph waits for: fewer give a share too noisy to draw.
GRAPH_FROM = bot_parameter(30, why="a bound, step or probe of the bot's own search, not a value of the game")

#: A day's offer, from either history.
Offered = TournamentShopHistory | TournamentLevelUpHistory

PICTURE = "{name} Idle.gif"
#: The server variable listing the bundles the panel offers, by row of `EvolvingBundles`,
#: in the order it offers them.
BUNDLE_ORDER = "GemEvoOrder"
#: The cents of a bundle's price: the panel draws a `*` after the dollars, which the Gem Shop's
#: other prices show as .99.
BUNDLE_CENTS = wiki_choice(0.99, why="the cents the wiki writes for a bundle price the panel shows as dollars and a `*`")
#: How the game's own text opens for a companion it has not released.
UNRELEASED = "Not officially in the game"
CURRENCY = "x {{ItemDisplay|Pet Crystal}}"


class PetMart(Subject):
    """The Pet Mart's and Pet Mart+'s latest offer, pool and statistics, each filtered by ``mart``."""

    place = Place("Pet Mart")

    offer = Table(
        "offer_rows", key="name", filters=("mart",), caption="Shop Day {day} ({date})",
        values="offer_values",
        columns=[
            col.picture("Pet", file=PICTURE, size=60, name="name", id="picture"),
            col.number("Price", "price", commas=True, after=CURRENCY,
                       under=[col.number(field="was", commas=True, before="<s>", after="</s>", empty="")]),
            col.amount("Discount", "discount", after="% off", empty=""),
        ],
    )
    pool = Table(
        "pool_rows", key="name", filters=("mart",), caption="Offered Since {since}", sortable=True,
        form="table",
        columns=[
            col.picture("Pet", file=PICTURE, size=40, name="name", id="picture"),
            col.number("Full Price", "base", commas=True, after=CURRENCY),
            col.plain("First Seen", "first"),
        ],
    )
    stats = Table(
        "stat_rows", key="name", filters=("mart",), caption="{days} Recorded Days", sortable=True,
        form="table", values="stat_values",
        columns=[
            col.picture("Pet", file=PICTURE, size=40, name="name", id="picture"),
            col.number("Full Price", "base", commas=True),
            col.amount("Days Seen", "seen"),
            col.chance("Share of Days", "share"),
            col.amount("Discounted", "discounted"),
            col.amount("Deepest Discount", "deepest", after="% off", empty="&mdash;"),
            col.plain("Last Seen", "last"),
            col.amount("Mean Gap", "mean_gap", empty="&mdash;"),
            col.amount("Longest Gap", "longest_gap", empty="&mdash;"),
        ],
    )
    discounts = Table(
        "discount_rows", key="discount", filters=("mart",), caption="Discounts", form="table",
        columns=[
            col.amount("Discount", "discount", after="% off"),
            col.amount("Times", "times"),
            col.chance("Share of Offers", "share"),
        ],
    )

    bundles = Table(
        "bundle_rows", key="bundle", caption="Pet Mart Bundles", sortable=True,
        columns=[
            col.plain("Bundle", "bundle"),
            col.picture("Pet", file="{pet} Idle.gif", size=60, name="pet", id="picture"),
            col.amount("Offer Order", "offered", empty="&mdash;"),
            col.amount("Gems", "gems", after="x {{ItemDisplay|Gem}}"),
            col.amount("Pet Crystals", "crystals", after=CURRENCY),
            col.number("Price", "price", format="%.2f", before="$"),
        ],
    )

    updates = Table("_no_rows", key="key", notes=False, values="update_values")

    # -- what the history holds --------------------------------------------

    def _no_rows(self) -> list[dict[str, Any]]:
        return []

    update_values = readings_of(TournamentShopHistoryRepo)

    @functools.cached_property
    def _days(self) -> dict[str, list[Offered]]:
        """Each counter's offers, oldest day first."""
        shop: list[Offered] = list(self.source.repo(TournamentShopHistoryRepo).as_list)
        ups: list[Offered] = list(self.source.repo(TournamentLevelUpHistoryRepo).as_list)
        return {SHOP: sorted(shop, key=lambda one: one.shop_day),
                LEVEL_UPS: sorted(ups, key=lambda one: one.shop_day)}

    @functools.cached_property
    def _recorded(self) -> dict[int, str]:
        """Every recorded shop day and the Pacific date it was read."""
        found: dict[int, str] = {}
        for offers in self._days.values():
            for one in offers:
                found.setdefault(one.shop_day, pacific_date(one.taken))
        return dict(sorted(found.items()))

    def _name(self, one: Offered) -> str:
        companions = self.source.repo(CompanionRepo)
        known = companions.get(one.companion_id) if one.companion_id else None
        if known is None:
            self.source.version.problem(f"Pet Mart: no companion {one.companion_id or one.companion!r}")
            return str(one.companion_id or one.companion)
        return str(known.display_name or one.companion_id)

    def _badge(self, one: Offered) -> int | None:
        """The percent off the screen badges, or None where it shows no badge."""
        rules = self.source.repo(PetMartRulesRecordFacts).row()
        shown = round(one.price / one.base_price * 100) if one.base_price else 100
        if rules is None or shown not in rules.badges:
            return None
        return 100 - shown

    # -- the tables ---------------------------------------------------------

    def offer_rows(self) -> list[dict[str, Any]]:
        rows: list[dict[str, Any]] = []
        last = max(self._recorded, default=None)
        for mart, offers in self._days.items():
            for slot, one in enumerate([one for one in offers if one.shop_day == last], 1):
                rows.append({
                    "mart": mart,
                    "slot": slot,
                    "name": self._name(one),
                    "price": one.price,
                    "was": one.base_price if one.price != one.base_price else None,
                    "discount": self._badge(one),
                    "day": one.shop_day,
                    "date": pacific_date(one.taken),
                })
        return rows

    def offer_values(self) -> dict[str, Any]:
        rules = self.source.repo(PetMartRulesRecordFacts).row()
        last = max(self._recorded, default=None)
        return {
            "day": last,
            "date": self._recorded.get(last) if last is not None else None,
            "badges": [100 - one for one in rules.badges] if rules else [],
            "slots": rules.slots if rules else None,
            "leastCompanions": rules.least_companions if rules else None,
        }

    def bundle_rows(self) -> list[dict[str, Any]]:
        """Each evolving bundle whose pet the game has opened, with its pet, gems, Pet Crystals and
        price, and its place in the order the server offers them (`offered`, from 1), or none where
        the server's order does not name it. A bundle whose pet the game's own text calls "Not
        officially in the game" is left out. Offered bundles come first, in the server's order."""
        var = self.source.repo(ServerVarRepo).get(BUNDLE_ORDER)
        order = [int(part) for part in str(var.value).split(",") if part.strip()] if var is not None else []
        companions = {one.order: one for one in self.source.repo(CompanionRepo).as_list}
        rows: list[dict[str, Any]] = []
        for position, bundle in enumerate(self.source.repo(GemShopEvolvingBundleRepo).as_list):
            pet = companions.get(bundle.companion)
            if pet is not None and str(pet.desc).startswith(UNRELEASED):
                continue
            rows.append({
                "bundle": str(bundle.name).rstrip(":").title(),
                "pet": str(pet.display_name or pet.id) if pet is not None else "",
                "gems": bundle.gems,
                "crystals": bundle.pet_crystals,
                "price": bundle.price_dollars - 1 + BUNDLE_CENTS,
                "offered": order.index(position) + 1 if position in order else None,
            })
        return sorted(rows, key=lambda one: (one["offered"] is None, one["offered"] or 0))

    def pool_rows(self) -> list[dict[str, Any]]:
        rows: list[dict[str, Any]] = []
        since = self._recorded.get(min(self._recorded)) if self._recorded else None
        for mart, offers in self._days.items():
            first: dict[str, Offered] = {}
            latest: dict[str, Offered] = {}
            for one in offers:
                name = self._name(one)
                first.setdefault(name, one)
                latest[name] = one
            for name in sorted(latest, key=lambda one: (latest[one].base_price, one)):
                rows.append({
                    "mart": mart,
                    "name": name,
                    "base": latest[name].base_price,
                    "first": pacific_date(first[name].taken),
                    "since": since,
                })
        return rows

    def stat_rows(self) -> list[dict[str, Any]]:
        rows: list[dict[str, Any]] = []
        days = list(self._recorded)
        for mart, offers in self._days.items():
            by_name: dict[str, list[Offered]] = {}
            for one in offers:
                by_name.setdefault(self._name(one), []).append(one)
            for name, seen in sorted(by_name.items(), key=lambda pair: (-len(pair[1]), pair[0])):
                gaps = recorded_gaps([one.shop_day for one in seen], days)
                badges = [off for off in (self._badge(one) for one in seen) if off is not None]
                rows.append({
                    "mart": mart,
                    "name": name,
                    "base": seen[-1].base_price,
                    "seen": len(seen),
                    "share": len(seen) / len(days),
                    "discounted": len(badges),
                    "deepest": max(badges, default=None),
                    "last": pacific_date(seen[-1].taken),
                    "mean_gap": round(sum(gaps) / len(gaps), 1) if gaps else None,
                    "longest_gap": max(gaps, default=None),
                    "days": len(days),
                })
        return rows

    def stat_values(self) -> dict[str, Any]:
        days = list(self._recorded)
        return {
            "days": len(days),
            "firstDate": self._recorded[days[0]] if days else None,
            "lastDate": self._recorded[days[-1]] if days else None,
            "graphFrom": GRAPH_FROM,
        }

    def discount_rows(self) -> list[dict[str, Any]]:
        rules = self.source.repo(PetMartRulesRecordFacts).row()
        rows: list[dict[str, Any]] = []
        for mart, offers in self._days.items():
            counted = [self._badge(one) for one in offers]
            for shown in rules.badges if rules else []:
                off = 100 - shown
                times = counted.count(off)
                rows.append({
                    "mart": mart,
                    "discount": off,
                    "times": times,
                    "share": times / len(offers) if offers and times else None,
                })
        return rows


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

