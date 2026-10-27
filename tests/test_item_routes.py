"""A reference to an item is not a source, and the sweep must not read it as one.

Everything here defends one line. `AssetRepo` names 2,415 items because each has
a picture and `SlabItemOrderRepo` names 1,927 because each has a slab position;
a sweep that counted either as a source would produce a table that looks
comprehensive and says a card drops from its own artwork.
"""

from __future__ import annotations

import ast
import pathlib

import pytest

import idleonwikibot
from idleonwikibot.core.tools.reports.item_routes import (
    ITEM_CORE,
    Coverage,
    Reference,
    _walk,
    unclassified,
)
from idleonwikibot.repos._core.overrides import ItemRoute, RouteVerdict, item_routes

ITEMS = frozenset({"Copper", "CardsC8", "EquipmentHats10"})


def test_a_field_holding_an_item_id_is_recorded_under_its_path() -> None:
    found: dict[str, set[str]] = {}
    _walk({"drops": [{"item": "Copper"}]}, "", ITEMS, found)
    assert found == {"drops[].item": {"Copper"}}


def test_two_fields_of_one_row_are_kept_apart() -> None:
    # `RefineryCostRepo` is a source in one field and a use in another. Merging
    # the two paths would make the whole repository one verdict, and the salt it
    # produces indistinguishable from the ore it eats.
    found: dict[str, set[str]] = {}
    _walk({"name": "Copper", "cost": [{"item": "CardsC8"}]}, "", ITEMS, found)
    assert found == {"name": {"Copper"}, "cost[].item": {"CardsC8"}}


def test_a_string_that_is_not_an_item_is_not_recorded() -> None:
    found: dict[str, set[str]] = {}
    _walk({"bonusKey": "Cash", "colour": "Silver"}, "", ITEMS, found)
    assert found == {}


def test_a_repository_with_no_verdict_is_reported_rather_than_assumed_harmless() -> None:
    # The loud failure the arrangement exists for. A repository added tomorrow
    # that names an item must be decided about; treating an absent verdict as
    # "not a source" would let a real route go quiet with nobody noticing.
    found = [
        Reference("NewRepo", frozenset({"Copper"}), {"item": frozenset({"Copper"})}),
        Reference("AssetRepo", frozenset({"Copper"}), {"name": frozenset({"Copper"})}),
    ]
    routes = {
        "AssetRepo": ItemRoute("AssetRepo", RouteVerdict.Mention, "name", 1, "a picture")
    }
    assert unclassified(found, routes) == ["NewRepo"]


def test_every_repository_that_names_an_item_carries_a_reason() -> None:
    for name, route in item_routes().items():
        assert route.reason.strip(), f"{name} states no reason for its verdict"
        assert route.fields.strip(), f"{name} does not say which field holds the id"


def test_the_item_core_is_not_classified() -> None:
    # The three item repositories and the three that answer for them hold an
    # item id in every row by construction. A verdict on any of them would be
    # noise, and `ItemSourceRepo` classified as a source of its own rows is circular.
    assert not ITEM_CORE & set(item_routes())


def test_only_a_source_verdict_may_contribute_a_source() -> None:
    assert RouteVerdict.Source.sources
    assert RouteVerdict.SourceAndUse.sources
    assert not RouteVerdict.Mention.sources
    assert not RouteVerdict.Use.sources


def test_only_a_use_verdict_may_contribute_a_use() -> None:
    assert RouteVerdict.Use.uses
    assert RouteVerdict.SourceAndUse.uses
    assert not RouteVerdict.Mention.uses
    assert not RouteVerdict.Source.uses


def test_the_art_catalogue_and_the_slab_are_mentions() -> None:
    # Named rather than implied. These two are 4,342 of the item references in
    # the export and none of them is a route; a later edit that promoted either
    # to a source would inflate the coverage figure by thousands and mean
    # nothing.
    routes = item_routes()
    assert routes["AssetRepo"].verdict is RouteVerdict.Mention
    assert routes["SlabItemOrderRepo"].verdict is RouteVerdict.Mention


def test_a_placeholder_is_not_counted_as_unaccounted() -> None:
    reach = Coverage(
        items=frozenset({"Copper", "CardsB14", "TestObj2"}),
        sourced=frozenset({"Copper"}),
        used=frozenset(),
        placeholders=frozenset({"CardsB14"}),
    )
    assert reach.unsourced == frozenset({"CardsB14", "TestObj2"})
    assert reach.unaccounted == frozenset({"TestObj2"})
    assert reach.unused == frozenset({"Copper", "CardsB14", "TestObj2"})


@pytest.mark.parametrize("verdict", list(RouteVerdict))
def test_every_verdict_answers_both_questions(verdict: RouteVerdict) -> None:
    assert isinstance(verdict.sources, bool)
    assert isinstance(verdict.uses, bool)


def _origins(module: str, keyword: str) -> set[str]:
    """Every literal passed as ``keyword=`` in one module of the package.

    Two shapes count: the keyword itself, and a string sitting in a tuple, which
    is how the two token shops name theirs while sharing one loop. A docstring is
    a constant too and is deliberately not collected -- these modules name
    `ItemRepo` and `AssetRepo` in prose, and reading prose as a route would fail
    the guard for saying the right thing.

    Read out of the syntax tree rather than by building the repository, so the
    guard below runs against a checkout with no extracted sections in it -- which
    is when a wrong route is cheapest to catch.
    """
    root = pathlib.Path(idleonwikibot.__file__).parent
    tree = ast.parse((root / module).read_text(encoding="utf-8"))
    found: set[str] = set()
    for node in ast.walk(tree):
        if isinstance(node, ast.Call):
            for argument in node.keywords:
                if argument.arg == keyword and isinstance(argument.value, ast.Constant):
                    found.add(str(argument.value.value))
        elif isinstance(node, ast.Tuple):
            found |= {
                str(one.value)
                for one in node.elts
                if isinstance(one, ast.Constant) and str(one.value).endswith("Repo")
            }
    return found


def test_no_source_is_mined_from_a_repository_that_only_mentions_an_item() -> None:
    # The whole task in one assertion. `AssetRepo` names 2,415 items because
    # each has a picture and `SlabItemOrderRepo` 1,927 because each has a slab
    # position; a route added from either would multiply the coverage figure and
    # tell a reader a card drops from its own artwork.
    # The routes live in `repos/items/sources/`; every module there is read, so a
    # route added in a new module is guarded without this test being told.
    routes = item_routes()
    root = pathlib.Path(idleonwikibot.__file__).parent
    modules = ["repos/items/item_source_repo.py"] + [
        str(one.relative_to(root).as_posix())
        for one in sorted((root / "repos/item/sources").glob("*.py"))
    ]
    origins = set().union(*(_origins(module, "origin") for module in modules))
    assert "MonsterDropRepo" in origins, "the route package was not read"
    for origin in origins:
        if origin.startswith("overrides/"):
            continue
        assert origin in routes, f"{origin} is a source route with no verdict"
        assert routes[origin].verdict.sources, (
            f"{origin} is classified {routes[origin].verdict} and may not be a source"
        )


def test_no_use_is_mined_from_a_repository_that_only_mentions_an_item() -> None:
    routes = item_routes()
    for origin in _origins("repos/items/item_usage_repo.py", "repository"):
        assert origin in routes, f"{origin} is a use route with no verdict"
        assert routes[origin].verdict.uses, (
            f"{origin} is classified {routes[origin].verdict} and may not be a use"
        )
