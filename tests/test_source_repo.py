"""What a source says about where it came from, and how it was named.

Every route is driven with a stub of the repository it reads, so the assertions
are about `SourceRepo` and not about the fifteen tables behind it. The one test
that needs a real build is the task shop's world alignment, which is a claim
about the game's own text and cannot be made against a stub.
"""

from __future__ import annotations

from collections.abc import Callable
from types import SimpleNamespace
from typing import Any

import pytest

from idleonwikibot.models.enums.component_kind import ComponentKind
from idleonwikibot.models.enums.source_kind import SourceKind
from idleonwikibot.models.enums.source_named_by import SourceNamedBy
from idleonwikibot.models.item.source import Source
from idleonwikibot.repos.item.source_repo import SourceRepo, _unique
from idleonwikibot.repos.misc.task_shop_desc_repo import TaskShopDescRepo
from idleonwikibot.repos.overrides import worlds
from idleonwikibot.repos.version import Version


class _Rows:
    """A built repository, as much of one as a route here ever touches."""

    def __init__(self, rows: dict[str, Any]) -> None:
        self._rows = rows

    @property
    def as_list(self) -> list[Any]:
        return list(self._rows.values())

    def items(self) -> list[tuple[str, Any]]:
        return list(self._rows.items())

    def get(self, key: str) -> Any:
        return self._rows.get(key)


def _drop(item: str, kind: str = "Item", chance: float = 0.5, quantity: int = 1) -> Any:
    return SimpleNamespace(item=item, kind=kind, chance=chance, quantity=quantity)


def _repo() -> SourceRepo:
    """A `SourceRepo` with every dependency stubbed and nothing built yet.

    Each stub holds one row, so a route that runs produces exactly one source
    and a route that stops running produces none.
    """
    repo = SourceRepo.__new__(SourceRepo)
    repo.enemies = _Rows(  # type: ignore[assignment]
        {"mushG": SimpleNamespace(monster="mushG", drops=[_drop("Copper")])}
    )
    repo.tables = _Rows(  # type: ignore[assignment]
        {"DropTable1": SimpleNamespace(drops=[_drop("Iron")])}
    )
    repo.sub_tables = _Rows(  # type: ignore[assignment]
        {
            "DropTable1": SimpleNamespace(
                sources=[SimpleNamespace(name="mushG", chance=0.5, quantity=1)]
            )
        }
    )
    repo.recipes = _Rows(  # type: ignore[assignment]
        {"Bow": SimpleNamespace(internal_name="Bow", craft_number=1)}
    )
    repo.anvil = _Rows({"Thread": SimpleNamespace(item="Thread")})  # type: ignore[assignment]
    repo.refinery = _Rows(  # type: ignore[assignment]
        {"Refinery1": SimpleNamespace(name="Refinery1")}
    )
    repo.fishing = _Rows(  # type: ignore[assignment]
        {
            "FishSmall": SimpleNamespace(
                fish="Fish1", pool="FishSmall", card_drop="CardsC8", card_chance=0.002
            )
        }
    )
    repo.vendors = _Rows(  # type: ignore[assignment]
        {
            "0": SimpleNamespace(
                map_index=0, stock=[SimpleNamespace(item="Grasslands1", quantity=3)]
            )
        }
    )
    repo.gems = _Rows(  # type: ignore[assignment]
        {
            "Quest90": SimpleNamespace(
                item="Quest90", shop_name="2 HOUR LANTERN", quantity=1
            )
        }
    )
    repo.flurbo = _Rows({"Key0": SimpleNamespace(int_id="Key0")})  # type: ignore[assignment]
    repo.skulls = _Rows(  # type: ignore[assignment]
        {"Ladle": SimpleNamespace(reward_id="Ladle", qty=1)}
    )
    repo.weekly = _Rows(  # type: ignore[assignment]
        {
            "Gold Food": SimpleNamespace(
                section="Items", internal_name="FoodG1", name="Gold Food"
            )
        }
    )
    repo.task_shop = _Rows(  # type: ignore[assignment]
        {"0:0": SimpleNamespace(reward="TaskSa1", shop=0)}
    )
    repo.quests = _Rows(  # type: ignore[assignment]
        {
            "Scripticus": SimpleNamespace(
                name="Scripticus",
                quests=[
                    SimpleNamespace(
                        name="Cans of Spinach",
                        internal_name="Scripticus1",
                        rewards=[
                            SimpleNamespace(
                                kind=ComponentKind.Item, item="Copper", quantity=5
                            )
                        ],
                    )
                ],
            )
        }
    )
    repo.post = _Rows(  # type: ignore[assignment]
        {
            "Alpine Suppliers": SimpleNamespace(
                name="Alpine Suppliers",
                rewards=[SimpleNamespace(item="CraftMat1", base=10)],
            )
        }
    )
    repo.code = _Rows(  # type: ignore[assignment]
        {
            "Bone0": SimpleNamespace(
                item="Bone0",
                grants=[
                    SimpleNamespace(
                        reference="scripts.ActorEvents_1._event_KILL",
                        bundle="",
                        quantity=None,
                        runtime=True,
                    )
                ],
            )
        }
    )
    repo.monsters = _Rows(  # type: ignore[assignment]
        {"mushG": SimpleNamespace(name="Green Mushroom")}
    )
    repo.maps = _Rows(  # type: ignore[assignment]
        {"GrasslandaTown": SimpleNamespace(id=0, name="Blunder Hills")}
    )
    return repo


class _DefaultDict(dict[str, list[Source]]):
    """`defaultdict(list)` without importing it into every test."""

    def __missing__(self, key: str) -> list[Source]:
        self[key] = []
        return self[key]


def _run(route: str) -> list[Source]:
    """One route, against the stubs, flattened to the sources it wrote."""
    found = _DefaultDict()
    getattr(_repo(), route)(found)
    return [one for sources in found.values() for one in sources]


#: Every route, and the ``origin`` each one must stamp on what it writes. A
#: route added without an entry here is a route whose sources cannot be traced
#: back to it, which is the whole point of the field.
ROUTES = (
    ("_drops", "EnemyTableRepo"),
    ("_drop_tables", "DropTableRepo"),
    ("_recipes", "RecipeRepo"),
    ("_anvil", "AnvilRepo"),
    ("_refinery", "RefineryCostRepo"),
    ("_fishing", "FishPoolRepo"),
    ("_weekly_shop", "WeeklyShopRepo"),
    ("_task_shop", "TaskShopDescRepo"),
    ("_quests", "NpcRepo"),
    ("_post_office", "PostOfficeRepo"),
    ("_code", "CodeGrantRepo"),
    ("_custom", "overrides/tables/custom_sources.toml"),
)


@pytest.mark.parametrize(("route", "origin"), ROUTES)
def test_a_route_stamps_its_own_origin_on_every_source(route: str, origin: str) -> None:
    # A wrong source is argued about unless it can be traced to what wrote it.
    # Dropping `origin` from one route would leave its rows anonymous while
    # every other route still looked correct.
    written = _run(route)
    assert written, f"{route} wrote nothing, so the test asserts nothing"
    assert {one.origin for one in written} == {origin}


def test_the_shops_route_stamps_a_different_origin_per_shop() -> None:
    # Four shops share one method. An origin taken from the method rather than
    # from the row would file a gem shop purchase under `VendorRepo`.
    written = _run("_shops")
    assert {one.origin for one in written} == {
        "VendorRepo",
        "GemShopRepo",
        "FlurboShopRepo",
        "SkullShopRepo",
    }


def test_every_route_build_runs_is_checked_above() -> None:
    # The guard for a route added later. `build` is the only place that knows
    # the whole list, so the list is read off it rather than restated: a
    # fourteenth route would otherwise ship with nothing asserting it stamps an
    # origin at all.
    called = {
        name
        for name in SourceRepo.build.__code__.co_names
        if name.startswith("_") and callable(getattr(SourceRepo, name, None))
    }
    assert called == {name for name, _ in ROUTES} | {"_shops"}


def test_a_monster_the_game_defines_is_named_from_its_own_table() -> None:
    written = _run("_drops")
    assert written[0].name == "Green Mushroom"
    assert written[0].named_by is SourceNamedBy.Monster


def test_a_drop_table_with_no_monster_behind_it_keeps_its_row_and_admits_the_gap() -> None:
    # `GrasslandsBoss` and `Boss6` are drop lists the game defines no monster
    # for, and their items really do drop. Deleting the row loses a source;
    # naming it after the boss whose list it resembles invents one, because the
    # chances differ. It stays, unnamed, and is counted.
    repo = _repo()
    repo.enemies = _Rows(  # type: ignore[assignment]
        {"Boss6": SimpleNamespace(monster="Boss6", drops=[_drop("EmpPart")])}
    )
    found = _DefaultDict()
    repo._drops(found)
    written = found["EmpPart"]
    assert [one.reference for one in written] == ["Boss6"]
    assert written[0].name == ""
    assert written[0].named_by is SourceNamedBy.Unnamed


def test_a_code_source_carries_no_engine_symbol() -> None:
    # `scripts.ActorEvents_1._event_KILL` is where the compiler put the call,
    # not where a player gets a Femur. `CodeGrantRepo` keeps the handler against
    # the same item, so blanking it here loses nothing that can be looked up.
    written = _run("_code")
    assert written[0].reference == ""
    assert written[0].kind is SourceKind.Code
    assert written[0].named_by is SourceNamedBy.Kind
    assert written[0].render() == "Code"


def test_a_bundle_keeps_the_id_the_game_gave_it() -> None:
    # A bundle id is the game's own name for a thing it sells, unlike a handler.
    # Nothing spells `bun_r` out, so it is kept and admitted rather than dropped.
    repo = _repo()
    repo.code = _Rows(  # type: ignore[assignment]
        {
            "InvBag7": SimpleNamespace(
                item="InvBag7",
                grants=[
                    SimpleNamespace(
                        reference="scripts.ActorEvents_12._customBlock_ArbitraryCode",
                        bundle="bun_r",
                        quantity=1,
                        runtime=False,
                    )
                ],
            )
        }
    )
    found = _DefaultDict()
    repo._code(found)
    written = found["InvBag7"][0]
    assert written.kind is SourceKind.Bundle
    assert written.reference == "bun_r"
    assert written.named_by is SourceNamedBy.Unnamed


def test_a_recipe_does_not_reference_the_item_it_makes() -> None:
    # A reader is already on the item's page. "Recipe: Bow" on the Bow page says
    # the name back at them; the kind is the whole answer.
    written = _run("_recipes")
    assert written[0].reference == ""
    assert written[0].named_by is SourceNamedBy.Kind
    assert written[0].render() == "Recipe"


def test_a_vendor_is_named_by_the_map_it_stands_on() -> None:
    written = _run("_shops")
    vendor = next(one for one in written if one.origin == "VendorRepo")
    assert vendor.reference == "0"
    assert vendor.name == "Blunder Hills"
    assert vendor.named_by is SourceNamedBy.Map


def test_a_task_shop_is_referenced_by_position_and_named_by_its_world() -> None:
    # The description line is bonus text with the game's markers in it, and two
    # shops can write the same sentence. It cannot be an identifier.
    written = _run("_task_shop")
    assert written[0].reference == "0"
    assert written[0].name == worlds()[0]
    assert written[0].named_by is SourceNamedBy.World


def test_a_hand_written_source_says_a_person_named_it() -> None:
    written = _run("_custom")
    assert {one.named_by for one in written} == {SourceNamedBy.Written}
    assert all(one.name for one in written)


def test_page_is_filled_only_by_the_hand_written_table() -> None:
    # Deriving a page means asserting a monster's display name is also its wiki
    # title. It is, until the wiki writes a skilling node as a section link or
    # moves a page, and then the export publishes broken links that read as
    # answers. Only a person may say a source is one page.
    derived = [
        one
        for route, _ in ROUTES
        if route != "_custom"
        for one in _run(route)
    ]
    assert derived, "no derived routes ran"
    assert {one.page for one in derived} == {""}


def test_identical_sources_on_one_item_collapse_to_one() -> None:
    # The game's own tables list the same row twice -- a shared table naming a
    # monster twice, a handler granting an item at several points -- and the
    # join reproduces every copy. The second copy says nothing the first did not.
    twice = [
        Source(kind=SourceKind.Drop, reference="mushG", origin="EnemyTableRepo"),
        Source(kind=SourceKind.Drop, reference="mushG", origin="EnemyTableRepo"),
    ]
    assert len(_unique(twice)) == 1


def test_two_rates_for_one_monster_are_two_sources() -> None:
    # One monster reaches one item through two shared tables at two rates. The
    # reference cannot tell them apart, so collapsing on it would lose a roll
    # the game really makes.
    rates = [
        Source(
            kind=SourceKind.Drop,
            reference="Crystal2",
            origin="DropTableRepo",
            chance=0.02,
        ),
        Source(
            kind=SourceKind.Drop,
            reference="Crystal2",
            origin="DropTableRepo",
            chance=0.03,
        ),
    ]
    assert len(_unique(rates)) == 2


def test_unique_keeps_the_order_the_routes_ran_in() -> None:
    ordered = [
        Source(kind=SourceKind.Drop, reference="a", origin="EnemyTableRepo"),
        Source(kind=SourceKind.Recipe, origin="RecipeRepo"),
        Source(kind=SourceKind.Drop, reference="a", origin="EnemyTableRepo"),
    ]
    assert [one.kind for one in _unique(ordered)] == [
        SourceKind.Drop,
        SourceKind.Recipe,
    ]


def test_task_shops_are_laid_out_in_world_order(
    extracted: Callable[[str], Version]
) -> None:
    # The shop index is read as a world index. The game states the alignment in
    # its own text -- one line of every shop reads "All <world> Mobs respawn" --
    # and a shop inserted mid-section would rename every later one silently.
    # Checked against the game rather than assumed, because that is the only
    # evidence there is.
    version = extracted("1.20d")
    shops = TaskShopDescRepo(version)
    shops.build()
    lines: dict[int, str] = {}
    for row in shops.as_list:
        text = f"{row.description_1} {row.description_2}"
        if "respawn" in text:
            lines[int(row.shop)] = text
    assert lines, "no shop states a world"
    for shop, text in lines.items():
        world = worlds()[shop]
        # The game drops the apostrophe from "Smolderin'" in this table and
        # keeps it in the map names, so the comparison is on the letters.
        spelled = world.replace("'", "").replace("-", "")
        assert spelled.lower() in text.replace("'", "").replace("-", "").lower(), (
            f"shop {shop} does not name {world}: {text}"
        )
