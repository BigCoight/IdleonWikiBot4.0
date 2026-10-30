"""``TournamentLevelUpHistoryRepo``: one row per recorded day per Pet Mart+ companion."""

from __future__ import annotations

import json
from pathlib import Path

from idleonwikibot.core.extract.server_pass import HISTORY_SECTION
from idleonwikibot.repos._core.version import Version
from idleonwikibot.repos.plumbing.server.tournament_level_up_history_repo import (
    TournamentLevelUpHistoryRepo,
)


def _version(tmp_path: Path, days: list[dict[str, object]]) -> Version:
    sections = tmp_path / "sections" / "1.00"
    sections.mkdir(parents=True)
    companions = [[f"pet{n}", "", "0", "0", "0", "0", "0", "0"] for n in range(3)]
    (sections / "CompanionDB.json").write_text(json.dumps(companions), encoding="utf-8")
    (sections / f"{HISTORY_SECTION}.json").write_text(json.dumps({"days": days}), encoding="utf-8")
    return Version("1.00", tmp_path / "sections")


def test_each_recorded_level_up_is_a_row(tmp_path: Path) -> None:
    days = [
        {"day": 3, "at": "2026-10-14T06:00:00Z", "upd": None, "shop": [], "lvl": [[1, 2100, 1470], [2, 500, 500]]},
        {"day": 4, "at": "2026-10-15T06:00:00Z", "upd": None, "shop": [], "lvl": []},
    ]
    found = TournamentLevelUpHistoryRepo.load(_version(tmp_path, days))
    assert sorted(found.by_key) == ["3:pet1", "3:pet2"]
    assert found.by_key["3:pet1"].discounted is True
    assert found.by_key["3:pet1"].price == 1470
    assert found.by_key["3:pet2"].discounted is False


def test_an_unknown_companion_keeps_its_index(tmp_path: Path) -> None:
    days = [{"day": 5, "at": "2026-10-16T06:00:00Z", "lvl": [[9, 100, 100]]}]
    found = TournamentLevelUpHistoryRepo.load(_version(tmp_path, days))
    assert found.by_key["5:9"].companion_id is None
