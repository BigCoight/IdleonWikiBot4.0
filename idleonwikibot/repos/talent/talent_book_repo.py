"""Every talent book the game hands out, gathered by the talent it is for.

**A talent has no maximum level of its own.** The game keeps a maximum per
character and raises it when a book is used: ``TalentBook1`` is one item, and
the quantity argument of whatever hands it over is a packed code -- a digit
for the width of a slot's number, the number, the level -- and the game reads
the talent as ``TalentOrder[slot]``. ``3615100`` is slot 615, Cash Money, to
level 100. What a talent's maximum can reach is therefore
the highest level any of its books gives, and this repository is where that is
read: every route the game hands a book out by, each turned into a
`TalentBook` on the talent it names.

Six routes run, over repositories already built: a monster's own drops, the
shared drop tables monsters roll onto, quest rewards, the Flurbo Shop's book
rows, and what the game's own code hands over (the ``_grants`` section, whose
packed codes `core.extract.packed_codes` reads). The weekly boss's shop and the
Liquid Shop give their books in code, so they arrive as code grants.

**A code that names no talent is reported, never guessed at.** A code whose
talent is chosen when the game runs is resolved only where the list it is
chosen from belongs to a route that names its rows -- the Flurbo Shop reads
``RANDOlist[44]`` by the row bought, and its rows say which talent each is --
and the row's own name must agree with the list, or nothing is recorded.

**Three routes set a talent's most levels without a book** (the
``talent_max_routes`` fact), and are read here beside the books, each as the
level it gives: a merit shop row (each purchase raises the talent by its
amount, so its most is the amount times the row's most purchases), a dream
cloud, and an Upgrade Vault upgrade whose bonus is the level (its most: the
upgrade's amount per level times its most levels).

**The Talent Book Library's VIP shelf** lends each of its talents' books
once the player's VIP membership reaches the shelf's threshold for it
(`TalentLibraryVipRepo`), at the Library's highest book level: the
``library_book_max`` fact's base and terms, each at its own highest (an
artifact at its best form, a Salt Lick upgrade and a merit at their most
levels), with the summoning win bonus, which grows with wins, as ``more``.

**What is deliberately not here.** A merit shop row that raises a miniboss's chance to drop star
talents is a bonus to a drop, not a source of one -- the drops themselves are
code grants on the kill handler.
"""

from __future__ import annotations

from collections import defaultdict
from typing import Any

from idleonwikibot.facts.misc.library_book_max import LIBRARY_BOOK_MAX
from idleonwikibot.facts.misc.talent_book_conditions import TALENT_BOOK_CONDITIONS
from idleonwikibot.facts.misc.talent_max_routes import TALENT_MAX_ROUTES
from idleonwikibot.facts.world2.liquid_shop_book_levels import LIQUID_SHOP_BOOK_LEVELS
from idleonwikibot.models.enums.component_kind import ComponentKind
from idleonwikibot.models.enums.drop_kind import DropKind
from idleonwikibot.models.enums.source_kind import SourceKind
from idleonwikibot.models.enums.source_named_by import SourceNamedBy
from idleonwikibot.models.talent.talent_book import (
    TalentBook,
    TalentBooks,
    book_level,
    book_slot,
)
from idleonwikibot.repos.base import Repository
from idleonwikibot.repos.dungeons.dungeon_flurbo_shop_repo import DungeonFlurboShopRepo
from idleonwikibot.repos.enemy.drop_table_repo import DropTableRepo
from idleonwikibot.repos.enemy.drop_table_source_repo import DropTableSourceRepo
from idleonwikibot.repos.enemy.monster_drop_repo import MonsterDropRepo
from idleonwikibot.repos.enemy.monster_repo import MonsterRepo
from idleonwikibot.repos.item.item_source_repo import (
    RESOURCES_SECTION,
    SCENE_PREFIX,
    SCENES_SECTION,
    rolled_chance,
)
from idleonwikibot.repos.loader import Loader
from idleonwikibot.repos.misc.map_repo import MapRepo
from idleonwikibot.repos.misc.rando_list_repo import RandoListRepo
from idleonwikibot.repos.misc.talent_library_vip_repo import TalentLibraryVipRepo
from idleonwikibot.repos.misc.task_shop_upgrade_repo import TaskShopUpgradeRepo
from idleonwikibot.repos.misc.upgrades.vault_upgrade_repo import VaultUpgradeRepo
from idleonwikibot.repos.npc.npc_repo import NpcRepo
from idleonwikibot.repos.overrides import code_grant_names
from idleonwikibot.repos.places import Place
from idleonwikibot.repos.talent.talent_repo import TalentRepo
from idleonwikibot.repos.world2.alchemy_liquid_shop_cost_repo import (
    AlchemyLiquidShopCostRepo,
)
from idleonwikibot.repos.world2.alchemy_rules_facts import AlchemyShopRewardFacts
from idleonwikibot.repos.world2.island_expedition_facts import IslandExpeditionFacts
from idleonwikibot.repos.world3.salt_lick_repo import SaltLickRepo
from idleonwikibot.repos.world5.sailing_artifact_repo import SailingArtifactRepo
from idleonwikibot.repos.world6.summoning_win_bonus_repo import SummoningWinBonusRepo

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


class TalentBookRepo(Repository[TalentBooks]):
    """Every talent the game hands a book out for, with each book, keyed by talent id."""

    sections = ("TalentOrder",)
    place = Place("Talent Book Library")
    facts_optional = True

    talents: TalentRepo
    enemies: MonsterDropRepo
    monsters: MonsterRepo
    tables: DropTableRepo
    sub_tables: DropTableSourceRepo
    lists: RandoListRepo
    maps: MapRepo
    #: None for a build older than these tables; see `Repository.optional_dependencies`.
    quests: NpcRepo | None
    flurbo: DungeonFlurboShopRepo | None
    merits: TaskShopUpgradeRepo | None
    vault: VaultUpgradeRepo | None
    artifacts: SailingArtifactRepo | None
    salts: SaltLickRepo | None
    wins: SummoningWinBonusRepo | None
    islands: IslandExpeditionFacts | None
    liquid_rewards: AlchemyShopRewardFacts | None
    liquid_costs: AlchemyLiquidShopCostRepo | None

    def build(self) -> None:
        names = {int(one.id): str(one.name) for one in self.talents.as_list}
        self._order = [int(one) for one in self.section("TalentOrder")]
        found: dict[int, list[TalentBook]] = defaultdict(list)
        self._drops(found)
        self._drop_tables(found)
        self._quests(found)
        self._flurbo(found, names)
        self._code(found)
        self._raised(found)
        self._library(found)
        unknown = sorted(talent for talent in found if talent not in names)
        if unknown:
            self.version.problem(
                f"TalentBookRepo: books name talents the talent table does not hold: {unknown}"
            )
        for talent in sorted(found):
            if talent in names:
                self.add(
                    str(talent),
                    TalentBooks(
                        talent=talent, name=names[talent], books=_unique(found[talent])
                    ),
                )

    # ------------------------------------------------------------------
    # Routes
    # ------------------------------------------------------------------

    def _monster(self, reference: str) -> tuple[str, SourceNamedBy]:
        monster = self.monsters.get(reference)
        if monster is None:
            return "", SourceNamedBy.Unnamed
        return str(monster.name), SourceNamedBy.Monster

    def _talent(self, slot: int | None) -> int | None:
        """The talent in a tab slot, as the game reads a book: ``TalentOrder[slot]``."""
        if slot is None or not 0 <= slot < len(self._order):
            return None
        return self._order[slot]

    def _book(self, found: dict[int, list[TalentBook]], code: str, **fields: Any) -> None:
        """One book from a literal code, filed on its talent; a code naming none is reported.

        A drop with a chance of 0 is not a source: the game lists the shared book table on
        rows that never roll it (every Spelunking tunnel), and no player gets a book there.
        """
        if fields.get("chance") is not None and float(fields["chance"]) == 0:
            return
        talent, level = self._talent(book_slot(code)), book_level(code)
        if talent is None:
            self.version.problem(
                f"TalentBookRepo: the book code {code!r} names no talent ({fields})"
            )
            return
        found[talent].append(TalentBook(low=level, high=level, **fields))

    def _drops(self, found: dict[int, list[TalentBook]]) -> None:
        """Every book a monster's own list drops."""
        for table in self.enemies.as_list:
            name, named_by = self._monster(str(table.monster))
            for drop in table.drops:
                if str(drop.kind) != str(DropKind.Talent):
                    continue
                self._book(
                    found,
                    _code(drop.quantity),
                    kind=SourceKind.Drop,
                    reference=str(table.monster),
                    name=name,
                    named_by=named_by,
                    chance=drop.chance,
                    origin="MonsterDropRepo",
                )

    def _drop_tables(self, found: dict[int, list[TalentBook]]) -> None:
        """Every book a shared drop table gives, through every monster that rolls onto it.

        The chances multiply through the chain as `ItemSourceRepo` multiplies an
        item's: the number is the odds of that monster dropping that book.
        """
        for name, table in self.tables.items():
            reaching = self.sub_tables.get(name)
            if reaching is None:
                continue
            for drop in table.drops:
                if str(drop.kind) != str(DropKind.Talent):
                    continue
                for source in reaching.sources:
                    shown, named_by = self._monster(str(source.name))
                    chance = float(source.chance) * rolled_chance(
                        float(drop.chance), float(source.rolls)
                    )
                    self._book(
                        found,
                        _code(drop.quantity),
                        kind=SourceKind.Drop,
                        reference=str(source.name),
                        name=shown,
                        named_by=named_by,
                        chance=chance,
                        table=str(source.through) or name,
                        origin="DropTableRepo",
                    )

    def _quests(self, found: dict[int, list[TalentBook]]) -> None:
        """Every book an NPC hands over for finishing a quest."""
        for npc in self.quests.as_list if self.quests else []:
            for quest in npc.quests:
                for reward in quest.rewards:
                    if reward.kind is not ComponentKind.Talent:
                        continue
                    self._book(
                        found,
                        _code(reward.quantity),
                        kind=SourceKind.Quest,
                        reference=str(quest.internal_name or quest.name),
                        name=str(quest.name or quest.internal_name),
                        named_by=SourceNamedBy.Row,
                        giver=str(npc.name),
                        origin="NpcRepo",
                    )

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

    def _grants(self) -> list[dict[str, Any]]:
        if not self.version.has_section(GRANTS):
            return []
        return [row for row in self.version.section(GRANTS) if row.get("item") == BOOK]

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
        climb, top = fact.climb_chance / 100, fact.top_chance / 100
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
        for one in fact.kills:
            codes = [book_slot(str(code)) for code in one["codes"]]  # type: ignore[attr-defined]
            if slot is not None and slot in codes:
                names = [self._monster(str(each))[0] or str(each) for each in one["monsters"]]  # type: ignore[attr-defined]
                return {"monsters": names, "merit_shop": int(str(one["shop"])), "merit_row": int(str(one["row"])),
                        "chance": float(str(one["chance"])) / len(codes),
                        "per_purchase": float(str(one["per_purchase"]))}
        for one in fact.islands:
            if slot is not None and book_slot(str(one["code"])) == slot:
                chance = one.get("chance")
                island = self.islands.get(str(one["island"])) if self.islands is not None else None
                return {"island": str(island.name) if island is not None else ""} | (
                    {"chance": float(str(chance))} if chance else {})
        return {}

    def _raised(self, found: dict[int, list[TalentBook]]) -> None:
        """The routes that set a talent's most levels without a book: a merit, a dream cloud, a vault upgrade."""
        routes = self.fact(TALENT_MAX_ROUTES)
        for route in [] if routes is None else routes.routes:
            talent, kind = int(route["talent"]), str(route["kind"])
            if kind == "merit" and self.merits is not None:
                row = self.merits.get(f"{route['shop']}:{route['row']}")
                if row is None:
                    self.version.problem(f"TalentBookRepo: merit shop {route['shop']} has no row {route['row']}")
                    continue
                per = int(route["per"])
                found[talent].append(TalentBook(
                    kind=SourceKind.Code, reference=f"merit {route['shop']}:{route['row']}",
                    name=f"World {int(route['shop']) + 1} Merit Shop", named_by=SourceNamedBy.World,
                    low=per, high=per * int(float(row.max_level)), origin=TALENT_MAX_ROUTES.name))
            elif kind == "dream":
                level = int(route["level"])
                found[talent].append(TalentBook(
                    kind=SourceKind.Code, reference=f"dream {route['cloud']}", name=f"Dream Cloud #{route['cloud']}",
                    named_by=SourceNamedBy.Row, low=level, high=level, origin=TALENT_MAX_ROUTES.name))
            elif kind == "vault" and self.vault is not None:
                upgrades = self.vault.as_list
                at = int(route["upgrade"])
                if at >= len(upgrades):
                    self.version.problem(f"TalentBookRepo: the Upgrade Vault has no upgrade {at}")
                    continue
                upgrade = upgrades[at]
                most = int(float(upgrade.value) * float(upgrade.max_level))
                found[talent].append(TalentBook(
                    kind=SourceKind.Code, reference=f"vault {at}", name=f"Upgrade Vault: {upgrade.name}",
                    named_by=SourceNamedBy.Row, low=int(float(upgrade.value)), high=most,
                    origin=TALENT_MAX_ROUTES.name))

    def _library(self, found: dict[int, list[TalentBook]]) -> None:
        """The VIP shelf's books, at the Library's highest book level."""
        rule = self.fact(LIBRARY_BOOK_MAX)
        if rule is None:
            return
        # Built only where the rule is read: an older build's lists lack the shelf.
        vip = Loader.for_version(self.version).get(TalentLibraryVipRepo)
        most, more = rule.base, ""
        for term in rule.terms:
            highest = self._highest(term)
            if highest is None:
                more = more or self._grows(term)
            else:
                most += highest
        for shelf in vip.as_list:
            found[int(shelf.talent_id)].append(TalentBook(
                kind=SourceKind.Code, reference=f"vip {shelf.index}",
                name=f"Talent Book Library, VIP shelf at {float(shelf.membership_required):g}% VIP membership",
                named_by=SourceNamedBy.Row, low=None, high=most, more=more, origin=LIBRARY_BOOK_MAX.name))

    def _highest(self, term: dict[str, int | str]) -> int | None:
        """A term of the Library's highest book level at its own highest; None for one with no top."""
        kind, index = term["kind"], int(term.get("index", 0))
        if kind in ("atom", "achievement"):
            return int(term["levels"])
        if kind == "salt_lick" and self.salts is not None and index < len(self.salts.as_list):
            lick = self.salts.as_list[index]
            return int(float(lick.base_bonus) * int(lick.max_level))
        if kind == "merit" and self.merits is not None:
            row = self.merits.get(f"{term['shop']}:{term['row']}")
            return None if row is None else int(float(row.bonus_per_level) * float(row.max_level))
        if kind == "artifact" and self.artifacts is not None and index < len(self.artifacts.as_list):
            artifact = self.artifacts.as_list[index]
            return int(float(artifact.base_bonus) * _best_form(artifact))
        if kind != "win_bonus":
            self.version.problem(f"TalentBookRepo: the Library's {kind} term has no highest read")
        return None

    def _grows(self, term: dict[str, int | str]) -> str:
        """How the game words a term with no top: the summoning win bonus's own text."""
        if term["kind"] == "win_bonus" and self.wins is not None:
            for bonus in self.wins.as_list:
                if int(bonus.index) == int(term["index"]):
                    return str(bonus.description).replace("_", " ")
        return str(term["kind"])

    def _handler_names(self) -> dict[str, tuple[str, SourceNamedBy]]:
        """Every code handler a person or a map names, as `ItemSourceRepo` reads them."""
        actors = self._table(RESOURCES_SECTION)
        scenes = self._table(SCENES_SECTION)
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

    def _table(self, section: str) -> dict[int, str]:
        if not self.version.has_section(section):
            return {}
        return {
            int(row["id"]): str(row.get("name") or "")
            for row in self.version.section(section)
            if row.get("id") is not None
        }


def _code(quantity: object) -> str:
    """A packed code as its digits: the quantity a table carries it in is a number."""
    return str(int(float(str(quantity))))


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


#: What each form's main-bonus line multiplies the artifact's bonus by.
FORM_TIMES = {"doubled": 2, "tripled": 3, "quadrupled": 4, "quintupled": 5, "sixtupled": 6, "seventupled": 7}


def _best_form(artifact: Any) -> int:
    """The most an artifact's forms multiply its main bonus by, as their lines say (1 for none)."""
    best = 1
    for form in ("ancient", "eldritch", "sovereign", "omnipotent", "transcendent", "verisimilitude"):
        line = str(getattr(artifact, f"{form}_bonus", "") or "")
        for word, times in FORM_TIMES.items():
            if f"main bonus is {word}" in line.replace("_", " "):
                best = max(best, times)
    return best


def _unique(books: list[TalentBook]) -> list[TalentBook]:
    """One talent's books with the identical repeats dropped, order kept.

    The game's code grants one book at several points of one handler, and a
    shared table lists one monster twice; an identical book says nothing new.
    """
    seen: set[str] = set()
    kept: list[TalentBook] = []
    for one in books:
        signature = one.model_dump_json()
        if signature not in seen:
            seen.add(signature)
            kept.append(one)
    return kept
