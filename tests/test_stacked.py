"""A stacked repository's parts share its row, and its rows are every part's, sorted by its order."""

from __future__ import annotations

from collections.abc import Callable

import pytest

from idleonwikibot.models.general.maps.map import Map
from idleonwikibot.repos._core.combined_captures import source_names
from idleonwikibot.repos._core.stacked import Stacked, stacked_repositories
from idleonwikibot.repos._core.version import Version
from idleonwikibot.repos.general.maps.area_features.area_enemy_repo import AreaEnemyRepo
from idleonwikibot.repos.general.maps.area_features.area_feature_repo import (
    AreaFeatureRepo,
)
from idleonwikibot.repos.general.maps.map_repo import MapRepo


def _mixed() -> type[Stacked[Map]]:
    class Mixed(Stacked[Map]):
        parts = (AreaEnemyRepo, MapRepo)

    return Mixed


def test_a_part_whose_rows_are_another_model_is_refused() -> None:
    with pytest.raises(TypeError, match="Mixed: AreaEnemyRepo's rows are AreaFeature, not Map"):
        _mixed()


def test_every_part_is_a_source_the_changelog_files_no_page_for() -> None:
    assert {part.__name__ for repo in stacked_repositories() for part in repo.parts} <= source_names()


def test_area_rows_are_every_part_s_in_map_then_part_order(newest: Callable[[], Version]) -> None:
    built = AreaFeatureRepo.load(newest())
    parts = [part.load(built.version) for part in AreaFeatureRepo.parts]
    assert len(built) == sum(len(part) for part in parts)
    part_of = {id(row): at for at, part in enumerate(parts) for row in part.as_list}
    order = [(row.map, part_of[id(row)]) for row in built.as_list]
    assert order == sorted(order)
    assert all(row.area for row in built.as_list)
    assert not [one for name, found in built.version.problems_by_repository().items() if name.startswith("Area") for one in found]
