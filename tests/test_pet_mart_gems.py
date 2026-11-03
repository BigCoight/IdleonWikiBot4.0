"""The Pet Mart's daily free gems: the game's rule and generator, run at a shop day."""

from __future__ import annotations

from collections.abc import Callable
from datetime import datetime, timedelta

import pytest

from idleonwikibot.core.wiki.source import Source
from idleonwikibot.facts.account.pet_mart.pet_mart_gem_rule import PET_MART_GEMS
from idleonwikibot.models.overrides.tables.pet_mart_gem_multipliers import (
    PetMartGemMultipliersFile,
    PetMartGemPeriod,
)
from idleonwikibot.models.plumbing.server.pet_mart_gem_day import MultiplierFrom
from idleonwikibot.repos._core.rule_runs import environment
from idleonwikibot.repos._core.version import Version
from idleonwikibot.repos.plumbing.server import pet_mart_gem_history_repo
from idleonwikibot.repos.plumbing.server.pet_mart_gem_history_repo import (
    RULE,
    PetMartGemHistoryRepo,
    gems_on,
)


def _repo(version: Version) -> PetMartGemHistoryRepo:
    return Source.for_version(version).repo(PetMartGemHistoryRepo)


def test_the_rule_gives_what_an_account_was_offered(cut: Callable[[], Version]) -> None:
    repo = _repo(cut())
    rule, built = repo.rule(PET_MART_GEMS, RULE), environment(repo)
    assert rule is not None and built.build.rng is not None
    # An account's offers on two days running, read in the game: 50 gems, then 12.
    assert [gems_on(rule, built, day, 1) for day in (257, 258)] == [50, 12]
    assert gems_on(rule, built, 257, 2) == 99


def test_every_day_from_the_first_is_dated_from_the_rollover(cut: Callable[[], Version]) -> None:
    version = cut()
    repo = _repo(version)
    rows = repo.as_list
    lines = {line.day: line for line in repo.days.values()}
    newest = lines[max(lines)]
    assert [row.shop_day for row in rows] == list(range(1, newest.day + 1))
    assert newest.upd is not None
    middle = datetime.fromisoformat(newest.upd) + timedelta(hours=12)
    assert rows[-1].date == middle.date().isoformat()
    assert rows[-2].date == (middle - timedelta(days=1)).date().isoformat()
    assert {row.multiplier_from for row in rows} <= {MultiplierFrom.RECORDED, MultiplierFrom.CURRENT}


def test_a_hand_kept_period_sets_its_days_and_a_clash_is_refused(
    cut: Callable[[], Version], monkeypatch: pytest.MonkeyPatch
) -> None:
    periods = [PetMartGemPeriod(first=10, last=12, multiplier=3), PetMartGemPeriod(first=12, last=13, multiplier=2)]
    def held(_: object) -> PetMartGemMultipliersFile:
        return PetMartGemMultipliersFile(period=periods)

    monkeypatch.setattr(pet_mart_gem_history_repo, "override_file", held)
    version = cut()
    rows = {row.shop_day: row for row in _repo(version).as_list}
    assert (rows[11].multiplier, rows[11].multiplier_from) == (3, MultiplierFrom.OVERRIDE)
    assert rows[13].multiplier_from == MultiplierFrom.CURRENT
    assert any("days 12 to 13 overlap days 10 to 12" in problem for problem in version.warnings)
