"""Combined repositories: the join holds every source field, on live builds and archived captures."""

from __future__ import annotations

from collections.abc import Callable
from typing import Any

import pytest

from idleonwikibot.core.extract.game_values import Json
from idleonwikibot.repos._core.combined import (
    Combined,
    Join,
    combined_repositories,
    recompose,
    source_names,
)
from idleonwikibot.repos._core.loader import Loader
from idleonwikibot.repos._core.places import key_of
from idleonwikibot.repos._core.registry import all_repositories
from idleonwikibot.repos._core.version import Version
from idleonwikibot.repos.world_2.arcade.arcade_bonus import ArcadeBonus


@pytest.mark.parametrize("combined", combined_repositories(), ids=lambda repo: repo.__name__)
def test_every_source_field_reaches_the_combined_row(newest: Callable[[], Version], combined: type[Combined[Any]]) -> None:
    built = Loader.for_version(newest()).get(combined)
    assert len(built), f"{combined.__name__} built no rows"
    assert built.losses() == []


def test_the_sources_are_registered_and_get_no_changelog_page() -> None:
    from idleonwikibot.core.wiki import changes

    names = {repo.__name__ for repo in all_repositories()}
    assert source_names() <= names
    assert source_names() <= changes.unpublished()
    assert not {repo.__name__ for repo in combined_repositories()} & changes.unpublished()


def test_a_capture_before_the_combined_repository_is_recomposed_from_its_sources() -> None:
    capture: dict[str, Json] = {
        key_of("ArcadeBonusRepo"): {"Bonus 0": {"effect": "+{ Base Damage"}, "Bonus 1": {"effect": "+{% Size"}},
        key_of("ArcadeBonusCostRepo"): {"0": {"index": 0, "costToMax": 10, "costToMaxReduced": 6}},
    }
    rows = recompose(capture, (ArcadeBonus,))[key_of("ArcadeBonus")]
    assert rows == {
        "Bonus 0": {"effect": "+{ Base Damage", "costToMax": 10, "costToMaxReduced": 6},
        "Bonus 1": {"effect": "+{% Size", "costToMax": None, "costToMaxReduced": None},
    }


def test_a_field_two_sources_hold_is_refused() -> None:
    from idleonwikibot.models.world_2.arcade.arcade_bonus_cost import ArcadeBonusCost
    from idleonwikibot.repos.world_2.arcade.arcade_bonus_cost_repo import (
        ArcadeBonusCostRepo,
    )

    with pytest.raises(TypeError, match="which ArcadeBonusCostRepo also holds"):
        class _Clash(Combined[ArcadeBonusCost]):
            row = ArcadeBonusCost
            primary = ArcadeBonusCostRepo
            joins = (Join(ArcadeBonusCostRepo),)


def test_a_source_the_capture_predates_adds_no_fields() -> None:
    capture: dict[str, Json] = {key_of("ArcadeBonusRepo"): {"Bonus 0": {"effect": "+{ Base Damage"}}}
    assert recompose(capture, (ArcadeBonus,))[key_of("ArcadeBonus")] == {"Bonus 0": {"effect": "+{ Base Damage"}}
