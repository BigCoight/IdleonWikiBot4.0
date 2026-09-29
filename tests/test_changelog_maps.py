"""The fifth comparison: which places changed, and what they look like now.

The other four each read a file of the capture's own. This one reads the merged
export, because a capture keeps that and not the sections -- so a comparison
keyed to an artefact of its own would answer for no capture ever taken.
"""

from __future__ import annotations

from pathlib import Path
from typing import Any

from test_archive import export, extract, take

from idleonwikibot.core.store.archive import Archive
from idleonwikibot.core.store.report import build_changelog
from idleonwikibot.core.tools.scenes.map_diff import as_row, from_export, maps_repo

TOWN = "GrasslandaTown"


def one_map(**fields: Any) -> dict[str, Any]:
    """One map as the export writes it, with only what a test cares about set."""
    return {
        "id": 3,
        "name": TOWN,
        "width": 960,
        "height": 544,
        "groundFromCode": "Plat10.png",
        "backdropFromCode": 0,
        "actors": {},
        "createdFromCode": {},
        "regions": {},
        "layers": {},
        **fields,
    }


def pair(tmp_path: Path, was: dict[str, Any], now: dict[str, Any]) -> Archive:
    """Two captures whose only difference is one map's row."""
    for version, rows in (("1.18", was), ("1.19", now)):
        extract(tmp_path / "sections", version, sha256=f"{version}-hash")
        export(
            tmp_path / "exported",
            version,
            repos={"Misc/MapLayoutRepo": {TOWN: rows}},
            rules={"Fn.Rule": "1 + 1"},
        )
        take(tmp_path, version)
    return Archive(tmp_path / "archive")


def maps(archive: Archive) -> Any:
    """The maps comparison of a changelog over the archive's last two."""
    was, now = archive.last(2)
    return next(
        one
        for one in build_changelog(was, now).comparisons
        if one.title.startswith("5.")
    )


class TestWhatItSays:
    def test_a_patch_that_changed_no_map_says_so_rather_than_nothing(
        self, tmp_path: Path
    ) -> None:
        # A comparison that found nothing and one that could not be made are
        # different answers, and only one of them is good news.
        archive = pair(tmp_path, one_map(), one_map())
        one = maps(archive)
        assert one.made
        assert one.body == "No map changed between these two builds."

    def test_a_map_whose_actor_moved_is_named_with_what_moved(
        self, tmp_path: Path
    ) -> None:
        archive = pair(
            tmp_path,
            one_map(actors={"NPCs 18": {"name": "NPCs 18", "x": 273}}),
            one_map(actors={"NPCs 18": {"name": "NPCs 18", "x": 254}}),
        )
        one = maps(archive)
        assert "1 of 1 maps changed." in one.body
        assert f"### {TOWN}" in one.body
        assert "NPCs 18: x 273 -> 254" in one.body

    def test_it_is_markdown_and_not_a_fenced_block(self, tmp_path: Path) -> None:
        # The other four bodies are laid out in columns and belong in a fence.
        # Fencing this one would print the link to every picture rather than
        # showing it, which is the whole reason the comparison exists.
        archive = pair(tmp_path, one_map(), one_map())
        assert not maps(archive).fenced

    def test_no_picture_is_drawn_unless_one_is_asked_for(self, tmp_path: Path) -> None:
        # A comparison that writes files nobody asked for cannot be run to
        # answer a question. `build_changelog` draws nothing by default; the
        # command passes the directory when it is writing a report.
        archive = pair(
            tmp_path,
            one_map(actors={"NPCs 18": {"name": "NPCs 18", "x": 1}}),
            one_map(actors={"NPCs 18": {"name": "NPCs 18", "x": 2}}),
        )
        body = maps(archive).body
        assert "![" not in body

    def test_a_capture_with_no_map_repository_says_which_command_writes_it(
        self, tmp_path: Path
    ) -> None:
        for version in ("1.18", "1.19"):
            extract(tmp_path / "sections", version, sha256=f"{version}-hash")
            export(
                tmp_path / "exported",
                version,
                repos={"Worlds/6/JadeEmporiumUpgradeRepo": {"row": {"cost": 1}}},
            )
            take(tmp_path, version)
        archive = Archive(tmp_path / "archive")
        one = maps(archive)
        assert not one.made
        assert "idleonwikibot export --version 1.19" in one.body
        assert "no change" not in one.body.lower()


class TestReadingTheExport:
    def test_the_repository_is_found_wherever_this_project_files_it(self) -> None:
        # The leading folders are where the model lives, not anything the game
        # says, so a repository that moves folder has not changed a map.
        rows = {TOWN: one_map()}
        assert maps_repo({"Somewhere/Else/MapLayoutRepo": rows}) == rows
        assert maps_repo({"Misc/MapNameRepo": rows}) is None

    def test_a_repository_keyed_by_name_and_one_listed_read_the_same(self) -> None:
        listed = from_export([one_map()])
        keyed = from_export({TOWN: one_map()})
        assert listed == keyed == {TOWN: as_row(one_map())}

    def test_an_exported_actor_is_read_under_the_section_s_names(self) -> None:
        # The two hold the same facts under the model's aliases. Comparing them
        # under different names would report every actor of every map as
        # changed the first time a capture was compared against a build.
        row = as_row(
            one_map(
                actors={
                    "NPCs 18": {"name": "NPCs 18", "animations": ["Bort"], "layer": 4}
                }
            )
        )
        assert row["actors"] == [
            {"name": "NPCs 18", "animationFromCode": ["Bort"], "layerId": 4}
        ]
        assert row["platformFromCode"] == "Plat10.png"
