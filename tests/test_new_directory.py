"""``exported/<version>/new/`` -- what a patch brought, gathered in one place."""

from __future__ import annotations

import json
from pathlib import Path

from test_archive import export, extract, image, take

from idleonwikibot.core.extract.game_values import Json
from idleonwikibot.core.store.new import gather, markdown, write_new
from idleonwikibot.core.store.report import Changelog, build_changelog


def _pair(
    tmp_path: Path,
    old_assets: list[dict[str, Json]],
    new_assets: list[dict[str, Json]],
    old_rules: dict[str, str],
    new_rules: dict[str, str],
) -> Changelog:
    for version, assets, rules in (
        ("1.19", old_assets, old_rules),
        ("1.20", new_assets, new_rules),
    ):
        extract(tmp_path / "sections", version, sha256=version * 21 + "a", assets=assets)
        export(tmp_path / "exported", version, repos={"Misc/R": {"A": {"x": 1}}}, rules=rules)
        archive = take(tmp_path, version)
    old, new = archive.last(2)
    return build_changelog(old, new)


def test_what_arrived_is_read_off_the_comparisons_that_already_ran(
    tmp_path: Path,
) -> None:
    # A view, never a second implementation. Every count here comes off one of
    # the four comparisons the report ran; if the two ever disagree, the
    # changelog is right and this is the defect.
    report = _pair(
        tmp_path,
        [image("assets/data/Old.png", "aaaa")],
        [image("assets/data/Old.png", "aaaa"), image("assets/data/Fresh.png", "bbbb")],
        {"Fn.Kept": "return 1"},
        {"Fn.Kept": "return 1", "Fn.Arrived": "return 2"},
    )
    found = gather(report, tmp_path / "exported")

    assert [one.key for one in found.art] == ["Fresh.png"]
    assert found.rules == ["Fn.Arrived"]
    assert found.total == 2


def test_a_picture_with_no_name_is_shown_by_its_internal_one(tmp_path: Path) -> None:
    # 73 of 1.20c's 79 new assets have no repository behind them -- 92% of that
    # patch's art. A page listing only named things would hide almost all of it,
    # and the internal name is unique and is what the game's own code calls the
    # file.
    report = _pair(
        tmp_path,
        [],
        [image("assets/data/CardPlaying0.png", "bbbb")],
        {"Fn.Kept": "return 1"},
        {"Fn.Kept": "return 1"},
    )
    page = markdown(gather(report, tmp_path / "exported"))

    assert "`CardPlaying0.png`" in page
    # And it says how many it could name, rather than quietly listing one row.
    assert "**0 of 1** have a name a repository knows" in page


def test_two_files_sharing_a_stem_are_two_rows(tmp_path: Path) -> None:
    # 1.20c's new scene ships as both `scene-161.mbs` and `scene-161.scn`. A key
    # that dropped the suffix listed them twice under one name, which reads as
    # the page saying the same thing twice.
    report = _pair(
        tmp_path,
        [],
        [image("assets/data/scene-9.mbs", "bbbb"), image("assets/data/scene-9.scn", "cccc")],
        {"Fn.Kept": "return 1"},
        {"Fn.Kept": "return 1"},
    )
    found = gather(report, tmp_path / "exported")

    assert [one.key for one in found.art] == ["scene-9.mbs", "scene-9.scn"]


def test_the_page_says_which_pair_it_is_a_diff_of(tmp_path: Path) -> None:
    # "New" is against the previous capture, not against everything. A page that
    # did not say so is one whose 79 could mean either.
    report = _pair(
        tmp_path,
        [],
        [image("assets/data/Fresh.png", "bbbb")],
        {"Fn.Kept": "return 1"},
        {"Fn.Kept": "return 1"},
    )
    page = markdown(gather(report, tmp_path / "exported"))

    assert "Against **1.19**" in page
    assert "What 1.20 brought" in page


def test_sprite_sheets_are_answered_even_when_there_are_none(tmp_path: Path) -> None:
    # A section that appears only when something cut cleanly hides exactly the
    # case worth seeing: a new monster whose grid cannot be derived, one
    # override line away.
    report = _pair(
        tmp_path,
        [],
        [image("assets/graphics/1x/sprite-673-59.png", "bbbb")],
        {"Fn.Kept": "return 1"},
        {"Fn.Kept": "return 1"},
    )
    page = markdown(gather(report, tmp_path / "exported"))

    assert "## Sprite sheets" in page
    assert "None." in page


def test_a_row_the_art_section_lists_is_not_listed_twice(tmp_path: Path) -> None:
    # `AssetRepo` gains one row per new picture -- all 79 of 1.20c's -- and they
    # are the same 79 the assets comparison found, keyed the same way.
    report = _pair(
        tmp_path,
        [],
        [image("assets/data/Fresh.png", "bbbb")],
        {"Fn.Kept": "return 1"},
        {"Fn.Kept": "return 1"},
    )
    found = gather(report, tmp_path / "exported")

    listed = [one.key for _, rows in found.rows for one in rows]
    assert "assets/data/Fresh.png" not in listed


def test_the_index_and_the_json_say_the_same_thing(tmp_path: Path) -> None:
    report = _pair(
        tmp_path,
        [],
        [image("assets/data/Fresh.png", "bbbb")],
        {"Fn.Kept": "return 1"},
        {"Fn.Kept": "return 1", "Fn.Arrived": "return 2"},
    )
    index = write_new(report, tmp_path / "exported")
    payload = json.loads((index.parent / "new.json").read_text(encoding="utf-8"))

    assert payload["version"] == "1.20"
    assert payload["against"] == "1.19"
    assert [one["key"] for one in payload["art"]] == ["Fresh.png"]
    assert payload["rules"] == ["Fn.Arrived"]


def test_last_runs_copies_are_cleared(tmp_path: Path) -> None:
    # The same rule the changelog's pages follow. A picture that arrived in the
    # previous patch must not sit in this one's folder saying it is new.
    report = _pair(
        tmp_path,
        [],
        [image("assets/data/Fresh.png", "bbbb")],
        {"Fn.Kept": "return 1"},
        {"Fn.Kept": "return 1"},
    )
    index = write_new(report, tmp_path / "exported")
    stale = index.parent / "images" / "GoneNextTime.png"
    stale.parent.mkdir(parents=True, exist_ok=True)
    stale.write_bytes(b"x")

    write_new(report, tmp_path / "exported")
    assert not stale.exists()


def test_sections_are_answered_even_when_there_are_none(tmp_path: Path) -> None:
    # A new section is the largest thing a patch can bring. Left out when
    # empty, a reader cannot tell a patch that added none from a page that does
    # not track them -- and this page tracks them.
    report = _pair(
        tmp_path,
        [image("assets/data/Old.png", "aaaa")],
        [image("assets/data/Old.png", "aaaa"), image("assets/data/Fresh.png", "bbbb")],
        {"Fn.Kept": "return 1"},
        {"Fn.Kept": "return 1"},
    )
    page = markdown(gather(report, tmp_path / "exported"))

    assert "## Sections the bundle gained" in page
    assert "this patch added none" in page


def test_a_function_that_arrived_whole_is_one_arrival(tmp_path: Path) -> None:
    # `RoyalG` arrived with 63 rules on 1.19 -> 1.20. A flat list renders that
    # as 63 bullets with nothing saying they are one event, which buries the
    # few rules that arrived in code that already existed.
    report = _pair(
        tmp_path,
        [],
        [],
        {"Fn.Kept": "return 1"},
        {
            "Fn.Kept": "return 1",
            "Fn.Added": "return 2",
            "Fresh.One": "return 3",
            "Fresh.Two": "return 4",
        },
    )
    found = gather(report, tmp_path / "exported")

    assert found.functions == [("Fresh", 2)]
    assert found.rules == ["Fn.Added"]
    page = markdown(found)
    assert "| `Fresh` | 2 |" in page
    assert "- `Fn.Added`" in page
    assert "Fresh.One" not in page
