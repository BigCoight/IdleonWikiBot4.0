"""The gem shop's Limited Specials: each build's lineup, and the periods they make."""

from __future__ import annotations

import json
from collections.abc import Callable, Iterator
from datetime import UTC, datetime
from pathlib import Path
from typing import Any

import pytest

from idleonwikibot.core.store import history
from idleonwikibot.core.store import published as published_module
from idleonwikibot.core.store.archive import Archive
from idleonwikibot.core.store.capture import capture
from idleonwikibot.core.store.entry import VersionEntry
from idleonwikibot.core.store.limited_specials import lineup
from idleonwikibot.repos.misc.limited_specials_history_repo import (
    LimitedSpecialsHistoryRepo,
)
from idleonwikibot.repos.version import Version


def row(item: str, name: str, cost: int = 100, most: int = 1, step: int = 0) -> list[str]:
    """A gem shop row: item, name, description, cost, index, max, quantity, increment."""
    return [item, name, f"{name}_does_things", str(cost), "40", str(most), "1", str(step)]


EMPTY = row("Blank", "NAME_OF_ITEM", 0)


def grid(*slots: list[str]) -> list[Any]:
    """`MTXinfo` with the Limited Specials panel (group 1, list 5) holding ``slots``."""
    panel = [*slots] + [EMPTY] * (8 - len(slots))
    return [
        [[] for _ in range(6)],
        [[] for _ in range(5)] + [panel],
        [[] for _ in range(6)],
    ]


def test_a_lineup_keeps_only_the_slots_the_shop_sells() -> None:
    # A Blank item is a slot being held, NAME_OF_ITEM is padding: neither is an offer.
    found = lineup(
        grid(
            row("GemQ20", "INSTA_OPERATION"),
            row("Blank", "DEATHBLOSSOM_PENDANT"),
            row("GemP44", "EQUINOX_PENGUINS"),
        )
    )
    assert found is not None
    assert [(one["slot"], one["row"][1]) for one in found] == [
        (1, "INSTA_OPERATION"),
        (3, "EQUINOX_PENGUINS"),
    ]


def test_a_build_before_the_panel_sells_nothing() -> None:
    assert lineup(grid()) is None
    assert lineup([[[]], [[]]]) is None


TICKETS = row("GemP45", "LIFETIME_TICKETS")
BATTERY = row("Quest108", "STAMINA_BATTERY", 1, 3)
WATCH = row("Quest77", "HELPFUL_POCKETWATCH")

# The history: builds from both series, oldest first, then the build being
# exported, which the history does not hold yet.
BUILDS: list[tuple[str, str | None, list[Any]]] = [
    ("2022-07-04", "2022-07-04T10:00:00Z", grid()),
    (
        "O2.37",
        "2025-04-29T10:00:00Z",
        grid(TICKETS, row("EquipmentRings37", "EMPEROR_REENTRY")),
    ),
    (
        "O2.37a",
        "2025-05-29T10:00:00Z",
        grid(TICKETS, row("EquipmentRings37", "WORLD_6_KILLS_RING")),
    ),
    (
        "O2.38",
        "2025-06-07T10:00:00Z",
        grid(row("ClassSwapC", "COMPLETE_CLASS_REDO", 999)),
    ),
    ("1.00", "2025-11-06T18:01:00Z", grid(BATTERY)),
    ("1.00a", "2025-11-06T18:50:00Z", grid(BATTERY, WATCH)),
    ("1.01", None, grid(BATTERY, WATCH)),
]
OWN = grid(row("EquipmentHats35", "DEMON_HORNS", 3000))


def _history(root: Path) -> None:
    records = [
        {
            "build": label,
            "sha256": f"{index:02d}" * 32,
            "manifest": None,
            "published": when,
            "lineup": lineup(mtx) or [],
        }
        for index, (label, when, mtx) in enumerate(BUILDS)
    ]
    history.write(root / history.LIMITED_SPECIALS[0], records)


def _version(root: Path, label: str, sha256: str, mtx: list[Any]) -> Version:
    sections = root / "sections" / label
    sections.mkdir(parents=True)
    manifest = {"extracted_as": label, "sha256": sha256, "extracted": 0, "sections": []}
    (sections / "_manifest.json").write_text(json.dumps(manifest), encoding="utf-8")
    (sections / "MTXinfo.json").write_text(json.dumps(mtx), encoding="utf-8")
    return Version(label, root / "sections")


@pytest.fixture
def periods(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> Iterator[LimitedSpecialsHistoryRepo]:
    _history(tmp_path / "history")
    monkeypatch.setattr(LimitedSpecialsHistoryRepo, "history_root", tmp_path / "history")
    yield LimitedSpecialsHistoryRepo.load(_version(tmp_path, "1.02", "ff" * 32, OWN))


def test_periods_run_across_both_series_and_end_with_the_build_itself(
    periods: LimitedSpecialsHistoryRepo,
) -> None:
    assert [(one.first, one.last) for one in periods.as_list] == [
        ("O2.37", "O2.37a"),
        ("O2.38", "O2.38"),
        ("1.00", "1.01"),
        ("1.02", "1.02"),
    ]


def test_a_rename_stays_in_its_period_and_shows_the_newer_name(
    periods: LimitedSpecialsHistoryRepo,
) -> None:
    period = periods.require("O2.37")
    assert period.builds == ["O2.37", "O2.37a"]
    assert [str(one.name) for one in period.offers] == [
        "LIFETIME TICKETS",
        "WORLD 6 KILLS RING",
    ]


def test_an_added_offer_stays_in_its_period(periods: LimitedSpecialsHistoryRepo) -> None:
    # 1.00a fills a slot 1.00 left empty: the same period, with every offer.
    period = periods.require("1.00")
    assert [str(one.name) for one in period.offers] == [
        "STAMINA BATTERY",
        "HELPFUL POCKETWATCH",
    ]
    assert period.offers[0].max_purchases == 3


def test_a_period_is_dated_by_its_first_build_and_ends_where_the_next_starts(
    periods: LimitedSpecialsHistoryRepo,
) -> None:
    assert [(one.started, one.ended) for one in periods.as_list] == [
        ("2025-04-29", "2025-06-07"),
        ("2025-06-07", "2025-11-06"),
        ("2025-11-06", None),
        (None, None),
    ]


def test_the_builds_own_lineup_is_read_from_its_sections(
    periods: LimitedSpecialsHistoryRepo,
) -> None:
    own = periods.require("1.02")
    assert [(str(one.name), one.cost) for one in own.offers] == [("DEMON HORNS", 3000)]


def test_an_old_builds_history_stops_at_it(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    _history(tmp_path / "history")
    monkeypatch.setattr(LimitedSpecialsHistoryRepo, "history_root", tmp_path / "history")
    sha = f"{3:02d}" * 32  # O2.38's
    old = LimitedSpecialsHistoryRepo.load(_version(tmp_path, "O2.38", sha, BUILDS[3][2]))
    assert [one.first for one in old.as_list] == ["O2.37", "O2.38"]
    assert old.require("O2.38").started == "2025-06-07"


def test_a_capture_is_added_to_every_history_once(tmp_path: Path) -> None:
    # Added when the build is filed; filing it again keeps the record it has.
    directory = tmp_path / "sections" / "1.22"
    directory.mkdir(parents=True)
    sha = "ab" * 32
    manifest = {"extracted_as": "1.22", "sha256": sha, "extracted": 0, "sections": []}
    (directory / "_manifest.json").write_text(json.dumps(manifest), encoding="utf-8")
    (directory / "MTXinfo.json").write_text(json.dumps(OWN), encoding="utf-8")
    archive = Archive(tmp_path / "archive")
    for _ in range(2):
        capture(
            archive,
            label="1.22",
            version="1.22",
            sections_root=tmp_path / "sections",
            exported_root=tmp_path / "exported",
        )
    root = history.folder(tmp_path / "exported")
    specials = history.read(root / history.LIMITED_SPECIALS[0])
    assert [(one["build"], one["sha256"]) for one in specials] == [("1.22", sha)]
    assert specials[0]["lineup"][0]["row"][1] == "DEMON_HORNS"
    shop = history.read(root / history.EVENT_SHOP[0])
    assert [(one["build"], one["edition"]) for one in shop] == [("1.22", None)]


def test_a_manifest_the_list_holds_dates_its_build(tmp_path: Path) -> None:
    listing = tmp_path / "steam-manifests.md"
    listing.write_text(
        "```\n18 September 2026 – 16:56:46 UTC\t7258034139183582154\n```\n",
        encoding="utf-8",
    )
    entry = VersionEntry(
        sha256="d" * 64,
        label="1.22",
        captured="x",
        directory="d",
        manifest="7258034139183582154",
    )
    assert published_module.published(entry, listing) == datetime(
        2026, 9, 18, 16, 56, 46, tzinfo=UTC
    )
    unlisted = VersionEntry(sha256="e" * 64, label="1.21", captured="x", directory="e")
    assert published_module.published(unlisted, listing) is None


@pytest.fixture(scope="module")
def v122(cut: Callable[..., Version]) -> Version:
    return cut()


def test_the_history_holds_every_period_of_both_series(v122: Version) -> None:
    specials = LimitedSpecialsHistoryRepo.load(v122)
    firsts = [one.first for one in specials.as_list]
    assert len(firsts) == 44
    assert firsts[:2] == ["2022-07-12", "2022-09-15"]
    assert firsts[-12:] == [
        "1.00",
        "1.02",
        "1.03",
        "1.05",
        "1.06",
        "1.09",
        "1.10",
        "1.14",
        "1.18",
        "1.19",
        "1.20",
        "1.22",
    ]
    started = [one.started for one in specials.as_list]
    assert started[-12:-9] == ["2025-11-06", "2025-11-23", "2025-11-29"]
    assert len(specials.require("1.00").offers) == 5
    assert len(specials.require("1.22").offers) == 8


def test_a_period_is_dated_on_us_pacific_time() -> None:
    from datetime import UTC, datetime

    from idleonwikibot.core.store.published import pacific_day as _day

    assert (
        _day(datetime(2026, 10, 22, 3, 19, tzinfo=UTC)) == "2026-10-21"
    )  # daylight time, UTC-7
    assert _day(datetime(2026, 10, 16, 17, 6, tzinfo=UTC)) == "2026-10-16"
    assert (
        _day(datetime(2026, 12, 1, 7, 59, tzinfo=UTC)) == "2026-11-30"
    )  # standard time, UTC-8
    assert _day(datetime(2026, 12, 1, 8, 0, tzinfo=UTC)) == "2026-12-01"


def test_a_capture_named_only_by_its_hash_files_no_history() -> None:
    import pytest

    from idleonwikibot.core.store import history
    from idleonwikibot.core.store.entry import VersionEntry

    named = VersionEntry(
        sha256="6a2fb3bbae93" + "0" * 52,
        captured="2026-10-22 00:00:00",
        directory="6a2fb3bbae93",
        label="1.24",
    )
    assert history.record(named, "value", 1)["build"] == "1.24"
    unnamed = VersionEntry(
        sha256=named.sha256,
        captured=named.captured,
        directory="6a2fb3bbae93",
        label="6a2fb3bbae93",
    )
    with pytest.raises(ValueError):
        history.record(unnamed, "value", 1)
