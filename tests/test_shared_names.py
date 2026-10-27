"""Two items with a page never share a name: on the newest build, and on a small fixture."""

from __future__ import annotations

from collections.abc import Callable

from idleonwikibot.core.wiki import shared_names
from idleonwikibot.core.wiki.source import Source
from idleonwikibot.repos._core.version import Version


def test_no_two_slab_items_share_a_wiki_name(newest: Callable[[], Version]) -> None:
    source = Source.for_version(newest())
    assert shared_names.problems(source) == []


def test_a_shared_name_is_reported_with_the_later_item_to_rename() -> None:
    class One:
        def __init__(self, order: int | None) -> None:
            self.slab_order = order

    class Items:
        def items(self) -> list[tuple[str, One]]:
            return [("A", One(5)), ("B", One(9)), ("C", One(None)), ("D", One(1))]

    class Fake:
        def repo(self, _cls: object) -> Items:
            return Items()

        def item_name(self, key: str) -> str:
            return "Same" if key in "ABC" else "Other"

    found = shared_names.problems(Fake())  # type: ignore[arg-type]
    assert found == ["items A, B share the name 'Same': give B a [wiki_names] line"]


def test_an_item_named_by_the_game_beside_its_id_is_reported() -> None:
    items = {"EquipmentHats145": "Witch Hat"}
    wrong = ('{"bonuses": {"Witch Hat (Stats, EquipmentHats145)": {"item": "Witch Hat"},'
             ' "Witch Hat (Stats)": {"item": "Witch Hat"}},'
             ' "rows": [{"id": "EquipmentHats145", "name": "Witch Hat"}, {"id": "EquipmentHats26", "name": "Witch Hat"}]}')
    assert shared_names.misnamed(wrong, items) == [
        "Witch Hat (Stats, EquipmentHats145) names EquipmentHats145 'Witch Hat'",
        "rows names EquipmentHats145 'Witch Hat'",
    ]
    right = '{"rows": [{"id": "EquipmentHats145", "name": "Witch Hat (Halloween 2026)"}]}'
    assert shared_names.misnamed(right, items) == []
    assert shared_names.misnamed("{{not json}}", items) == []


def test_every_renamed_item_has_a_game_name_of_its_own(newest: Callable[[], Version]) -> None:
    renamed = shared_names.renamed(Source.for_version(newest()))
    assert renamed
    assert all(key and game for key, game in renamed.items())
