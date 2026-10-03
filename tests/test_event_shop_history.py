"""The event shop's editions: one record per capture, and the history they make."""

from __future__ import annotations

import json
from collections.abc import Callable
from pathlib import Path

import pytest

from idleonwikibot.core.store.archive import Archive
from idleonwikibot.core.store.capture import capture
from idleonwikibot.core.store.event_shop import edition, read_edition
from idleonwikibot.repos.misc.event_shop_history_repo import EventShopHistoryRepo
from idleonwikibot.repos.version import Version

FACTS = {
    "event_screen": {"lineup": [2, 0]},
    "event_status": {"server_keys": ["CropFun"], "epochs": [{"epoch": 1789974000000, "test": "t"}]},
    "event_names": {"names": {"Event_Game_Name": "Singed_Cards"}},
}
SHA256 = "ab" * 32
NINJA_INFO: list[object] = [[]] * 39 + [
    ["Golden_Tome_@_a", "35", "Stamp_Stack_@_b", "30", "Bubble_Broth_@_c", "20"]
]


def test_an_edition_keeps_each_upgrades_name_and_price_in_its_own_build() -> None:
    # A later build renames and reprices; the record is this build's, so the
    # history can show what each event sold at the time.
    record = edition(FACTS, NINJA_INFO)
    assert record is not None
    assert record["event"] == "CropFun"
    assert record["name"] == "Singed_Cards"
    assert record["lineup"] == [
        {"index": 2, "name": "Bubble_Broth", "price": 20},
        {"index": 0, "name": "Golden_Tome", "price": 35},
    ]


def test_a_build_with_no_lineup_has_no_edition() -> None:
    assert edition({**FACTS, "event_screen": {"lineup": []}}, NINJA_INFO) is None


@pytest.fixture(scope="module")
def v122(extracted: Callable[..., Version]) -> Version:
    return extracted("1.22")


def test_the_history_to_1_22_holds_both_series_twelve_editions(v122: Version) -> None:
    # The old series' last edition, Summer Break 2025, runs on into 1.00 with
    # the same key and lineup: one edition, dated by its first build.
    history = EventShopHistoryRepo.load(v122)
    builds = {one.build for row in history.as_list for one in row.editions}
    assert builds == {
        "O2.12b", "O2.24", "O2.28", "O2.34b", "O2.38",
        "1.00e", "1.04", "1.06", "1.09", "1.13", "1.19", "1.20c",
    }


def test_a_returning_upgrade_is_one_row_with_every_event(v122: Version) -> None:
    history = EventShopHistoryRepo.load(v122)
    storage = history.require("10")
    assert [(one.build, one.event, one.price) for one in storage.editions] == [
        ("O2.28", "ValOn", 10),
        ("O2.38", "SummerFRlessgo", 15),
        ("1.06", "LovelyDovey", 15),
        ("1.20c", "CropFun", 20),
    ]


def test_a_renamed_upgrade_keeps_its_old_name_in_its_old_edition(v122: Version) -> None:
    # Index 17 is Extra_Page to 1.07 and Another_Page from 1.09a, the same
    # upgrade: keyed by name, it would be two rows.
    page = EventShopHistoryRepo.load(v122).require("17")
    assert [(one.build, str(one.name), one.price) for one in page.editions] == [
        ("O2.38", "Extra Page", 22),
        ("1.13", "Another Page", 50),
    ]


def test_an_editions_name_is_the_first_its_run_states(v122: Version) -> None:
    # 1.09 states no event name; 1.09a, selling the same lineup, names it.
    tome = EventShopHistoryRepo.load(v122).require("2")
    names = {one.build: one.event_name for one in tome.editions}
    assert str(names["1.09"]) == "Pots o Gold"


def test_a_capture_is_filed_with_its_edition(tmp_path: Path) -> None:
    # Written once, when the build is filed: nothing later re-derives it.
    directory = tmp_path / "sections" / "1.22"
    directory.mkdir(parents=True)
    manifest = {"extracted_as": "1.22", "sha256": SHA256, "extracted": 0, "sections": []}
    (directory / "_manifest.json").write_text(json.dumps(manifest), encoding="utf-8")
    (directory / "_customblocks.json").write_text(json.dumps(FACTS), encoding="utf-8")
    (directory / "NinjaInfo.json").write_text(json.dumps(NINJA_INFO), encoding="utf-8")
    archive = Archive(tmp_path / "archive")
    capture(
        archive,
        label="1.22",
        version="1.22",
        sections_root=tmp_path / "sections",
        exported_root=tmp_path / "exported",
    )
    entry = archive.find(SHA256)
    assert entry is not None
    record = read_edition(archive.root / entry.directory)
    assert record is not None and record["event"] == "CropFun"


def test_every_edition_is_named_as_the_wiki_names_it(v122: Version) -> None:
    # The server key and the build label are internal names; the wiki shows
    # the edition (`Summer Break 2025`), from event_editions.toml.
    history = EventShopHistoryRepo.load(v122)
    named = {one.event: one.edition for row in history.as_list for one in row.editions}
    assert named["SummerFRlessgo"] == "Summer Break 2025"
    assert named["WintoOn"] == "Giftmas 2024"
    assert all(named.values())
