"""Typed rows: a subject's row model, an override file's rows, a page's View."""

from __future__ import annotations

import pytest
from pydantic import BaseModel, ValidationError

from idleonwikibot.core.store.versions import build_position
from idleonwikibot.core.wiki.row import Row
from idleonwikibot.models._core.currency import CountedCurrency, CountedItem, CountedName
from idleonwikibot.repos._core.registry import all_repositories
from idleonwikibot.repos._core.view import View
from idleonwikibot.repos.world_2.arcade.arcade_overrides import arcade_currencies


class _Shown(Row[BaseModel]):
    order: int
    max_bonus: float | None
    history: list[int] = []


def test_a_row_publishes_its_fields_by_their_keys_leaving_defaults_out() -> None:
    assert _Shown(order=1, max_bonus=None).published(str) == {"order": 1, "maxBonus": None}
    assert list(_Shown(order=1, max_bonus=2.5, history=[3]).published(str)) == ["order", "maxBonus", "history"]
    with pytest.raises(ValidationError):
        _Shown(order=1, max_bonus=None, misspelt=2)  # type: ignore[call-arg]


def test_an_override_file_loads_into_its_variants() -> None:
    rows = arcade_currencies()
    assert rows and all(isinstance(one, CountedItem | CountedName) for one in rows)
    assert {type(one) for one in rows} == {CountedItem, CountedName}
    with pytest.raises(ValidationError):
        from pydantic import TypeAdapter

        TypeAdapter(CountedCurrency).validate_python({"counter": 1, "name": "x"})


def test_a_view_is_never_exported() -> None:
    assert not any(issubclass(one, View) for one in all_repositories())


def test_builds_are_ordered_by_the_version_table_both_series_alike() -> None:
    # The renumbering restarted at 1.00: every old-series build is older than every new one.
    assert sorted(["1.20b", "O2.25", "1.20", "1.00", "1.20a"], key=build_position) == ["O2.25", "1.00", "1.20", "1.20a", "1.20b"]
    assert build_position("9.99z") > build_position("1.00")


def test_a_keyed_map_publishes_each_row_by_its_key(monkeypatch: pytest.MonkeyPatch) -> None:
    from idleonwikibot.core.wiki.subject import Subject
    from idleonwikibot.core.wiki.table import Keyed

    class _Entry(BaseModel):
        name: str
        max_bonus: float

    class _EntryRow(Row[_Entry]):
        name: str
        max_bonus: float

    class _Repo:
        @staticmethod
        def items() -> list[tuple[str, _Entry]]:
            return [("a", _Entry(name="+1 Slab", max_bonus=15.0)), ("b", _Entry(name="Iron Ore", max_bonus=2.5))]

    class _Source:
        item_name = staticmethod(str)

        @staticmethod
        def repo(_cls: object) -> _Repo:
            return _Repo()

    class _Page(Subject):
        bonuses = Keyed(_Repo, row=_EntryRow, key="name")

    page = _Page(_Source(), "1.24")  # type: ignore[arg-type]
    assert page.keyed_rows(_Page.bonuses) == {"+1 Slab": {"maxBonus": 15}, "Iron Ore": {"maxBonus": 2.5}}
    assert list(page.payload())[:2] == ["_generated", "bonuses"]
