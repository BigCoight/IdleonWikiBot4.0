"""A code's availability: the day its first build was published, to the day of the first build without it."""

from __future__ import annotations

import json
from pathlib import Path

import pytest

from idleonwikibot.core.store import history
from idleonwikibot.core.wiki.words import available
from idleonwikibot.repos._core.version import Version
from idleonwikibot.repos.account.daily_gifts.daily_gift_code_history_repo import (
    DailyGiftCodeHistoryRepo,
)

#: label, published, sha256, the codes held: one stays, one arrives, one leaves.
BUILDS = [
    ("1.00", "2026-01-10T12:00:00Z", "a1" * 32, [["STAYS", "1_Gift"], ["LEAVES", "2_Gifts"]]),
    ("1.01", "2026-02-20T12:00:00Z", "a2" * 32, [["STAYS", "1_Gift"], ["LEAVES", "2_Gifts"], ["ARRIVES", "3_Gifts"]]),
    ("1.02", "2026-03-30T12:00:00Z", "a3" * 32, [["STAYS", "1_Gift"], ["ARRIVES", "3_Gifts"]]),
]
OWN = ("1.03", "b4" * 32, [["STAYS", "1_Gift"], ["ARRIVES", "3_Gifts"]])


def _history(root: Path) -> None:
    records: list[dict[str, object]] = [
        {"build": label, "sha256": sha, "manifest": None, "published": when, history.GIFT_CODES[1]: [{"row": row} for row in rows]}
        for label, when, sha, rows in BUILDS
    ]
    history.write(root / history.GIFT_CODES[0], records)


def _version(root: Path) -> Version:
    label, sha256, rows = OWN
    sections = root / "sections" / label
    sections.mkdir(parents=True)
    manifest: dict[str, object] = {"extracted_as": label, "sha256": sha256, "extracted": 0, "sections": []}
    (sections / "_manifest.json").write_text(json.dumps(manifest), encoding="utf-8")
    (sections / "GiftCodes.json").write_text(json.dumps(rows), encoding="utf-8")
    return Version(label, root / "sections")


def _codes(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> DailyGiftCodeHistoryRepo:
    _history(tmp_path / "history")
    monkeypatch.setattr(DailyGiftCodeHistoryRepo, "history_root", tmp_path / "history")
    return DailyGiftCodeHistoryRepo.load(_version(tmp_path))


def test_a_code_that_stays_runs_to_the_current_build(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    codes = _codes(tmp_path, monkeypatch)
    one = codes.require("STAYS 1.00")
    assert (one.first, one.last, one.published, one.ended, one.current) == ("1.00", "1.03", "2026-01-10", None, True)


def test_a_code_that_arrives_starts_on_its_first_builds_day(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    codes = _codes(tmp_path, monkeypatch)
    one = codes.require("ARRIVES 1.01")
    assert (one.published, one.ended, one.current) == ("2026-02-20", None, True)


def test_a_code_that_leaves_ends_on_the_day_of_the_first_build_without_it(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    codes = _codes(tmp_path, monkeypatch)
    one = codes.require("LEAVES 1.00")
    assert (one.last, one.published, one.ended, one.current) == ("1.01", "2026-01-10", "2026-03-30", False)


def test_rows_run_in_the_order_the_codes_arrived(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    codes = _codes(tmp_path, monkeypatch)
    assert [one.code for one in codes.as_list] == ["STAYS", "LEAVES", "ARRIVES"]


def test_availability_is_dates_once_the_builds_are_dated_and_builds_before(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    codes = _codes(tmp_path, monkeypatch)
    left, arrived = codes.require("LEAVES 1.00"), codes.require("ARRIVES 1.01")
    assert available(left.published, left.first, left.ended, left.last, left.current) == "January 10, 2026 &ndash; March 30, 2026"
    assert available(arrived.published, arrived.first, arrived.ended, arrived.last, arrived.current) == "February 20, 2026 &ndash; Current"
    assert available(None, "1.26", None, "1.27a", True) == "Version 1.26 &ndash; Current"
