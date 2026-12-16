"""The books the game's code hands out: the Flurbo shop, the liquid shop and the handlers that grant one."""

from __future__ import annotations

from typing import TYPE_CHECKING, Any

from idleonwikibot.facts.talents.talent_book_library.talent_book_conditions import (
    TALENT_BOOK_CONDITIONS,
)
from idleonwikibot.facts.world_2.alchemy.liquid_shop_book_levels import (
    LIQUID_SHOP_BOOK_LEVELS,
)
from idleonwikibot.models._core.plain_values import Plain, Record
from idleonwikibot.models._core.source_kind import SourceKind
from idleonwikibot.models._core.source_named_by import SourceNamedBy
from idleonwikibot.models._core.units import Percent
from idleonwikibot.models.talents.talent_book_library.talent_book import (
    TalentBook,
    book_level,
    book_slot,
)
from idleonwikibot.repos._core.declared_sections import rows_of
from idleonwikibot.repos._core.handler_sections import (
    SCENE_PREFIX,
)
from idleonwikibot.repos._core.overrides import code_grant_names

if TYPE_CHECKING:
    from pydantic import BaseModel

    from idleonwikibot.core.extract.facts import Fact
    from idleonwikibot.models._core.source_named_by import SourceNamedBy
    from idleonwikibot.repos._core.version import Version
    from idleonwikibot.repos.general.maps.map_repo import MapRepo
    from idleonwikibot.repos.plumbing.game_lists.rando_list_repo import RandoListRepo
    from idleonwikibot.repos.world_1.dungeons.flurbo_shop.dungeon_flurbo_shop_repo import (
        DungeonFlurboShopRepo,
    )
    from idleonwikibot.repos.world_2.alchemy.alchemy_liquid_shop_cost_repo import (
        AlchemyLiquidShopCostRepo,
    )
    from idleonwikibot.repos.world_2.alchemy.alchemy_rules_facts import (
        AlchemyShopRewardFacts,
    )
    from idleonwikibot.repos.world_2.island_expeditions.island_expedition_facts import (
        IslandExpeditionFacts,
    )


class TalentBookCodeBooks:
    """The books the game's code hands out: the Flurbo shop, the liquid shop and the handlers that grant one."""

    if TYPE_CHECKING:
        def _monster(self, reference: str) -> tuple[str, SourceNamedBy]: ...
        def _actor_names(self) -> dict[int, str]: ...
        def _talent(self, slot: int | None) -> int | None: ...
        def fact[M: BaseModel](self, fact: Fact[M]) -> M | None: ...
        flurbo: DungeonFlurboShopRepo | None
        islands: IslandExpeditionFacts | None
        liquid_costs: AlchemyLiquidShopCostRepo | None
        liquid_rewards: AlchemyShopRewardFacts | None
        lists: RandoListRepo
        maps: MapRepo
        version: Version

    def _flurbo(self, found: dict[int, list[TalentBook]], names: dict[int, str]) -> None:
        """Every Flurbo Shop book: its talent from the shop's list, its levels from the purchase.

        The purchase builds the code from ``RANDOlist[44]`` indexed by the row
        bought, so the talents are that list's slots in the shop's order, read
        through ``TalentOrder`` as every book is, and the levels
        are the code grants that read the list (``4 * randomInt(1, 25)``, and a
        rare ``101``). Each row's own name must be its talent's, or the shop and
        the list disagree and the row is refused.
        """
        entry = self.lists.get(FLURBO_TALENTS)
        rows = (
            [row for row in self.flurbo.as_list if str(row.int_id) == BOOK]
            if self.flurbo
            else []
        )
        if entry is None or not rows:
            return
        listed = f"RANDOlist[{entry.index}]"
        levels = [
            grant for grant in self._grants() if grant.get("code_chosen_from") == listed
        ]
        if len(rows) != len(entry.elements):
            self.version.problem(
                f"TalentBookRepo: the Flurbo Shop sells {len(rows)} books and {listed} lists "
                f"{len(entry.elements)} talents, so its books are not read"
            )
            return
        for row, element in zip(rows, entry.elements, strict=True):
            talent = self._talent(int(element))
            shown = str(row.display_name)
            if talent is None:
                self.version.problem(
                    f"TalentBookRepo: {listed} lists slot {element}, which no tab has"
                )
                continue
            if not shown.endswith(FLURBO_SUFFIX) or shown[
                : -len(FLURBO_SUFFIX)
            ] != names.get(talent):
                self.version.problem(
                    f"TalentBookRepo: the Flurbo Shop row {shown!r} is listed as talent {talent} "
                    f"({names.get(talent)!r}); the row is not read"
                )
                continue
            for grant in levels:
                low, high = _levels(grant)
                found[talent].append(
                    TalentBook(
                        kind=SourceKind.FlurboShop,
                        reference=shown,
                        name="Flurbo Shop",
                        named_by=SourceNamedBy.Row,
                        low=low,
                        high=high,
                        cost=row.cost,
                        origin="DungeonFlurboShopRepo",
                    )
                )

    def _grants(self) -> list[dict[str, Plain]]:
        if not self.version.has_section(GRANTS):
            return []
        return [row.values for row in rows_of(self.version, Record, GRANTS).values() if row.values.get("item") == BOOK]

    def _code(self, found: dict[int, list[TalentBook]]) -> None:
        """Every book the game's own code hands over, named by what its handler is.

        A grant whose talent is chosen at run time belongs to the route that
        reads its list and is left to it. A handler is named as `ItemSourceRepo`
        names one: a person's entry in `overrides/names/code_grants.toml`, whose
        actor name is checked against Stencyl's table, or a scene's map.
        """
        handlers = self._handler_names()
        for grant in self._grants():
            if grant.get("code_chosen"):
                continue
            code = str(grant.get("code") or "")
            talent = self._talent(book_slot(code))
            reference = (
                str(grant.get("bundle") or "")
                or f"{grant.get('module')}.{grant.get('route')}"
            )
            if talent is None:
                self.version.problem(
                    f"TalentBookRepo: the code grant at {reference} names no talent ({code!r})"
                )
                continue
            low, high = _levels(grant)
            name, named_by = handlers.get(reference, ("", SourceNamedBy.Unnamed))
            climbs = self._liquid_climbs(name, named_by) if reference.endswith(LIQUID_SHOP) else []
            if climbs:
                low, high = climbs[0].low, climbs[0].high
                climbs = climbs[1:]
            found[talent].append(
                TalentBook(
                    kind=SourceKind.Code,
                    reference=reference,
                    name=name,
                    named_by=named_by,
                    low=low,
                    high=high,
                    origin="_grants",
                    **self._conditions(talent, book_slot(code)),
                    **(self._liquid_price() if reference.endswith(LIQUID_SHOP) else {}),
                )
            )
            found[talent].extend(climbs)

    def _liquid_climbs(self, name: str, named_by: SourceNamedBy) -> list[TalentBook]:
        """The Liquid Shop book's levels (``liquid_shop_book_levels``): its own range first, then each
        climb a completed dream allows, with the chance of a purchase landing in it. Empty for a build
        that predates the fact."""
        fact = self.fact(LIQUID_SHOP_BOOK_LEVELS)
        if fact is None:
            return []
        climb, top = Percent.to_fraction(fact.climb_chance), Percent.to_fraction(fact.top_chance)
        dream = fact.dream + 1

        def book(reference: str, low: int, high: int, chance: float | None = None) -> TalentBook:
            return TalentBook(kind=SourceKind.Code, reference=reference, name=name, named_by=named_by, low=low,
                              high=high, chance=chance, dream=None if chance is None else dream,
                              origin=LIQUID_SHOP_BOOK_LEVELS.name)

        return [
            book(LIQUID_SHOP, fact.step, fact.step * fact.rolls),
            book(f"{LIQUID_SHOP} dream", fact.climb_low, fact.climb_high, round(climb * (1 - top), 6)),
            book(f"{LIQUID_SHOP} dream top", fact.top_low, fact.top_high, round(climb * top, 6)),
        ]

    def _liquid_price(self) -> dict[str, Any]:
        """The Liquid Shop row that gives a book: its first purchase's price and the liquid it is paid in."""
        if self.liquid_rewards is None or self.liquid_costs is None:
            return {}
        row = next((one for one in self.liquid_rewards.as_list if one.item == BOOK), None)
        price = self.liquid_costs.get(f"{row.index}:0") if row is not None else None
        if price is None or not price.costs or not price.liquids:
            return {}
        return {"cost": price.costs[0], "currency": price.liquids[0]}

    def _conditions(self, talent: int, slot: int | None) -> dict[str, Any]:
        """What the code checks before it hands this book over (``talent_book_conditions``)."""
        fact = self.fact(TALENT_BOOK_CONDITIONS)
        if fact is None:
            return {}
        for one in fact.chat:
            if int(str(one["talent"])) == talent:
                return {"phrase": str(one["phrase"])}
        for kill in fact.kills:
            codes = [book_slot(str(code)) for code in kill["codes"]]
            if slot is not None and slot in codes:
                names = [self._monster(str(each))[0] or str(each) for each in kill["monsters"]]
                return {"monsters": names, "merit_shop": int(str(kill["shop"])), "merit_row": int(str(kill["row"])),
                        "chance": float(str(kill["chance"])) / len(codes),
                        "per_purchase": float(str(kill["per_purchase"]))}
        for place in fact.islands:
            if slot is not None and book_slot(str(place["code"])) == slot:
                chance = place.get("chance")
                island = self.islands.get(str(place["island"])) if self.islands is not None else None
                return {"island": str(island.name) if island is not None else ""} | (
                    {"chance": float(str(chance))} if chance else {})
        return {}

    def _handler_names(self) -> dict[str, tuple[str, SourceNamedBy]]:
        """Every code handler a person or a map names, as `ItemSourceRepo` reads them."""
        actors = self._actor_names()
        scenes = self.version.scene_names()
        resolved: dict[str, tuple[str, SourceNamedBy]] = {}
        for one in code_grant_names().values():
            table = scenes if one.handler.startswith(SCENE_PREFIX) else actors
            number = _numbered(one.handler)
            shipped = table.get(number) if number is not None else None
            if shipped is None or shipped == one.actor:
                resolved[one.handler] = (one.name, SourceNamedBy.Handler)
        for grant in self._grants():
            reference = f"{grant.get('module')}.{grant.get('route')}"
            number = _numbered(reference)
            if (
                reference in resolved
                or not reference.startswith(SCENE_PREFIX)
                or number is None
            ):
                continue
            row = self.maps.get(scenes.get(number, "")) if scenes.get(number) else None
            if row is not None:
                resolved[reference] = (str(row.name), SourceNamedBy.Scene)
        return resolved


#: The item every talent book is.
BOOK = "TalentBook1"


#: The section the game's code grants are written to.
GRANTS = "_grants"


#: The Liquid Shop's purchase handler, which a grant names as its route.
LIQUID_SHOP = "_customEvent_AlchShopPurchase"


#: The `RANDOlist` entry the Flurbo Shop reads its books' talents from, by its
#: name in `overrides/tables/randolist.toml`.
FLURBO_TALENTS = "id_talent_books_from_flurbo"


#: How the Flurbo Shop's row names the talent its book is for: ``<talent> Talent``.
FLURBO_SUFFIX = " Talent"


def _levels(grant: dict[str, Any]) -> tuple[int | None, int | None]:
    """The level a code grant gives, or its range: the code's own digits, its tail, or its bounds."""
    level = book_level(str(grant.get("code") or ""))
    if level is None and str(grant.get("code_tail") or "").isdigit():
        level = int(str(grant["code_tail"]))
    if level is not None:
        return level, level
    low, high = grant.get("code_low"), grant.get("code_high")
    return (int(low) if low is not None else None), (
        int(high) if high is not None else None
    )


def _numbered(handler: str) -> int | None:
    """The id in ``scripts.ActorEvents_124._customBlock_dungeonKill`` or ``scripts.SceneEvents_53.init``."""
    for prefix in ("scripts.ActorEvents_", SCENE_PREFIX):
        if handler.startswith(prefix):
            number = handler[len(prefix) :].split(".", 1)[0]
            return int(number) if number.isdigit() else None
    return None
