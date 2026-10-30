"""Each Arcade Shop bonus's curve is the game's scaling, on every build whose sections hold the shop."""

from __future__ import annotations

import math

import pytest

from idleonwikibot.core.wiki.curves import PerLevel, fitted_curve
from idleonwikibot.core.wiki.source import Source
from idleonwikibot.paths import SECTIONS_ROOT
from idleonwikibot.repos._core.version import Version
from idleonwikibot.repos.world_2.arcade.arcade_bonus_repo import ArcadeBonusRepo
from idleonwikibot.repos.world_2.arcade.arcade_shop_bonus_repo import ArcadeShopBonusRepo


def _value(drawn: PerLevel, level: int) -> float:
    """A curve's value at ``level``, as Module:PerLevel and the gadget compute each kind Arcade publishes."""
    per, x1, x2 = drawn.per or 0, drawn.x1 or 0, drawn.x2 or 0
    if drawn.kind == "add":
        return per * level
    if drawn.kind == "decay":
        return x1 * level / (x2 + level)
    assert drawn.kind == "intervalAdd", drawn.kind
    return x1 + math.floor(level / x2)


def _extracted_builds(section: str) -> list[str]:
    """Every build extracted here that holds ``section``, oldest first: one without it is skipped, not read."""
    if not SECTIONS_ROOT.is_dir():
        return []
    return sorted(one.name for one in SECTIONS_ROOT.iterdir() if Version(one.name).has_section(section))


def test_every_arcade_curve_is_the_games_scaling() -> None:
    # The curve is mapped from the game's func by name; running the game's own
    # scaling beside it catches a kind mapped to the wrong shape.
    for label in _extracted_builds("ArcadeShopInfo"):
        version = Version(label)
        rows = Source.for_version(version).repo(ArcadeShopBonusRepo).as_list
        if not rows and version.warnings:  # the repository recorded why it read nothing: held on that build
            continue
        scalings = [one.scaling for one in ArcadeBonusRepo.load(version).as_list]
        assert sum(1 for row in rows if fitted_curve(row.curve)) == sum(1 for one in scalings if one is not None), label
        for row, scaling in zip(rows, scalings, strict=True):
            if (drawn := fitted_curve(row.curve)) is None:
                continue
            assert scaling is not None
            for level in (0, 50, 99):
                assert _value(drawn, level) == pytest.approx(float(scaling.at(level)), rel=1e-12), (label, row.bonus, level)
