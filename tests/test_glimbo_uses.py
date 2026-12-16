"""Glimbo's trades are uses of the items they take, and the uses page lists every use."""

from __future__ import annotations

from collections.abc import Callable

from idleonwikibot.core.wiki.source import Source
from idleonwikibot.models._core.types import QuestKey
from idleonwikibot.models.items.use_kind import UseKind
from idleonwikibot.repos._core.loader import Loader
from idleonwikibot.repos._core.version import Version
from idleonwikibot.repos.items.item_usage_repo import ItemUsageRepo
from idleonwikibot.repos.items.item_use_entry_repo import ItemUseEntryRepo
from idleonwikibot.repos.world_7.minehead.minehead_glimbo_trade_repo import (
    MineheadGlimboTradeRepo,
)
from idleonwikibot.subjects.items.item_uses import ItemUses


def test_every_glimbo_trade_is_a_use_of_its_item(cut: Callable[..., Version]) -> None:
    loader = Loader(cut())
    trades = loader.get(MineheadGlimboTradeRepo).as_list
    uses = loader.get(ItemUsageRepo).by_key
    taken = {(item, one.key) for item, row in uses.items() for one in row.uses if one.kind == UseKind.Glimbo}
    assert taken == {(str(one.item), str(one.index)) for one in trades}
    assert len(taken) == 22


def test_the_uses_page_lists_every_use_with_its_counts(cut_build: Version) -> None:
    generated = ItemUses(Source.for_version(cut_build), cut_build.version).payload()["_generated"]
    held = Loader(cut_build).get(ItemUsageRepo).as_list
    assert isinstance(generated, dict)
    assert (generated["items"], generated["uses"]) == (len(held), sum(len(one.uses) for one in held))
    quest = next(one for one in Loader(cut_build).get(ItemUseEntryRepo).as_list if one.use.kind == UseKind.Quest)
    # A quest's key names its NPC by the title of the NPC's page, as the item pages link it.
    key = quest.derived()["key"]
    assert isinstance(key, QuestKey)
    assert Source.for_version(cut_build).quest_key(key).endswith(key.partition(": ")[2])
