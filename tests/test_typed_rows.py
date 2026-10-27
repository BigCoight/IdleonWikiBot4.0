"""Typed rows: a subject's row model, an override file's rows, a page's View."""

from __future__ import annotations

import pytest
from pydantic import BaseModel, ValidationError

from idleonwikibot.core.store.labels import InvalidLabel, release_order
from idleonwikibot.core.wiki.row import Row
from idleonwikibot.models.world_2.arcade.arcade_currency import (
    ArcadeCurrency,
    ArcadeCurrencyItem,
    ArcadeCurrencyNamed,
)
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
    assert rows and all(isinstance(one, ArcadeCurrencyItem | ArcadeCurrencyNamed) for one in rows)
    assert {type(one) for one in rows} == {ArcadeCurrencyItem, ArcadeCurrencyNamed}
    with pytest.raises(ValidationError):
        from pydantic import TypeAdapter

        TypeAdapter(ArcadeCurrency).validate_python({"counter": 1, "name": "x"})


def test_a_view_is_never_exported() -> None:
    assert not any(issubclass(one, View) for one in all_repositories())


def test_release_order_places_hotfixes_after_their_release() -> None:
    assert sorted(["1.20b", "1.3", "1.20", "1.20a"], key=release_order) == ["1.3", "1.20", "1.20a", "1.20b"]
    with pytest.raises(InvalidLabel):
        release_order("O1.91")
