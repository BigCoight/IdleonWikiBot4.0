"""Every table the changelog publishes names its rows as a player reads them."""

from __future__ import annotations

from collections.abc import Callable
from pathlib import Path

from idleonwikibot.core.extract.game_values import Json
from idleonwikibot.core.store.generated_files import read_json
from idleonwikibot.core.wiki.changelog_page.rows import real_name, unnamed
from idleonwikibot.repos._core.version import Version
from idleonwikibot.repos.items.item_detail_repo import ItemDetailRepo
from idleonwikibot.repos.world_1.forge.forge_material_repo import ForgeOreRepo


def test_a_row_is_named_by_its_rule_its_own_name_or_a_key_that_is_words() -> None:
    export: dict[str, Json] = {"Items/ItemRepo": {"Ore1Bar": {"displayName": "Sparkie Bar"}}}

    assert real_name("RiftLevelRepo", "66", {"level": 66}, export) == "Level 66"
    assert real_name("SomeRepo", "Ore1", {"displayName": "Sparkie Ore"}, export) == "Sparkie Ore"
    assert real_name("SomeRepo", "Learn 2 Forge", {}, export) == "Learn 2 Forge"
    assert real_name("SomeRepo", "0:1", {"value": 3}, export) == ""
    assert real_name("SomeRepo", "COPPER_SET", {"name": "COPPER_SET"}, export) == "COPPER_SET"
    assert real_name("SomeRepo", "Ore1Bar", {}, export) == ""


def test_every_published_table_names_its_rows(newest_export: Callable[[], Path]) -> None:
    """A table with no row named is marked plumbing, or given a ``name`` rule in
    ``changelog_systems.toml``."""
    root = newest_export() / "repo"
    export: dict[str, Json] = {
        path.relative_to(root).with_suffix("").as_posix(): read_json(path) for path in root.rglob("*.json")
    }

    assert unnamed(export) == []


def test_a_forge_bar_carries_its_items_name(newest: Callable[[], Version]) -> None:
    version = newest()
    details = ItemDetailRepo.load(version)
    ores = ForgeOreRepo.load(version).as_list

    assert ores
    assert all(one.bar_name == details.require(one.bar).display_name for one in ores)
