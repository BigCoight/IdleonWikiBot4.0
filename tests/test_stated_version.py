"""Tests for the version the game states about itself.

A build has three names: the bundle's hash, the Steam build id, and the one the
game's own data carries. The third is the only one that can contradict a label
somebody typed, which is what it is for -- a build recovered from Steam has a
filename and a store page and nothing else.
"""

from __future__ import annotations

import json
from pathlib import Path

import pytest

from idleonwikibot.core.store.archive import Archive
from idleonwikibot.core.store.capture import CaptureError, capture, check_stated_version
from idleonwikibot.core.store.stated_version import (
    SECTION,
    agrees_with,
    stated_version,
    stated_versions,
)


def extracted(sections_root: Path, version: str) -> Path:
    """The smallest `_manifest.json` a capture will accept.

    Written here rather than imported from `test_archive`: importing one test
    module from another makes mypy see the same file under two module names,
    and a four-line fixture is cheaper than a package layout.
    """
    directory = sections_root / version
    directory.mkdir(parents=True, exist_ok=True)
    (directory / "_manifest.json").write_text(
        json.dumps(
            {"version": version, "source": f"{version}.js", "sha256": "aa" * 32}
        ),
        encoding="utf-8",
    )
    return directory


class TestReadingIt:
    def test_the_release_banner_names_the_version(self) -> None:
        rows = [["Royal_Guardian_v1.20", "*The_newest_masterclass_is_here"]]
        assert stated_version(rows) == "1.20"

    def test_it_is_found_by_shape_not_by_position(self) -> None:
        # It sits at row 61 of 115 on the installed build and moves whenever the
        # developer adds a row, so the row number is never the finding.
        rows = [["nothing"], ["else"], ["here"], ["Summer_Event_v1.19", "*..."]]
        assert stated_version(rows) == "1.19"

    def test_a_build_whose_data_names_no_version_says_so(self) -> None:
        # None is a real answer, not a failure to look: it means this route
        # cannot identify the build, which is worth knowing on its own.
        assert stated_version([["PatchNotesInfo"], ["V1.00"]]) is None

    def test_a_bare_v_inside_a_word_is_not_a_version(self) -> None:
        # Anchored on `_v`, or `Harvest_v` style words and `Lv0` would match.
        assert stated_version([["Halloween_event", "Lv0", "revamp1.20"]]) is None

    def test_a_ragged_row_is_read_whatever_shape_it_is(self) -> None:
        # `RANDOlist` is ragged -- some rows are bare strings.
        assert stated_version(["Summer_Event_v1.19"]) == "1.19"

    def test_every_match_is_available_not_just_the_first(self) -> None:
        # "exactly one row matches" is a property worth checking rather than
        # assuming; two would make the single answer a coin toss.
        rows = [["A_v1.19"], ["B_v1.20"]]
        assert stated_versions(rows) == ["1.19", "1.20"]

    def test_something_that_is_not_a_section_is_not_an_error(self) -> None:
        assert stated_version(None) is None
        assert stated_version({"not": "a list"}) is None


class TestWhatAgreesWithWhat:
    def test_a_hotfix_suffix_still_agrees(self) -> None:
        # 1.20a's bundle states v1.20, and correctly -- it IS 1.20 plus a
        # hotfix. The suffix is a human annotation `archive relabel` applies.
        assert agrees_with("1.20a", "1.20")

    def test_the_same_version_agrees(self) -> None:
        assert agrees_with("1.20", "1.20")

    def test_a_different_version_does_not(self) -> None:
        assert not agrees_with("1.19", "1.20")

    def test_a_longer_number_is_not_a_hotfix_of_a_shorter_one(self) -> None:
        # `1.201` starts with `1.20` and is a different version.
        assert not agrees_with("1.201", "1.20")

    def test_a_version_nobody_can_read_is_not_agreement(self) -> None:
        # Reported by the caller as an absence; never swallowed as a match.
        assert not agrees_with("1.20", None)


class TestAtCaptureTime:
    def randolist(self, sections_root: Path, version: str, rows: object) -> None:
        (sections_root / version / f"{SECTION}.json").write_text(
            json.dumps(rows), encoding="utf-8"
        )

    def test_a_label_the_build_contradicts_stops_the_capture(
        self, tmp_path: Path
    ) -> None:
        # The archive is committed and has no second copy, so a bundle filed
        # under the wrong label outlives every comparison made against it.
        extracted(tmp_path / "sections", "1.19")
        self.randolist(tmp_path / "sections", "1.19", [["Royal_Guardian_v1.20"]])
        with pytest.raises(CaptureError, match="states about itself"):
            capture(
                Archive(tmp_path / "archive"),
                label="1.19",
                version="1.19",
                sections_root=tmp_path / "sections",
                exported_root=tmp_path / "exported",
            )

    def test_nothing_is_written_when_the_label_is_refused(self, tmp_path: Path) -> None:
        extracted(tmp_path / "sections", "1.19")
        self.randolist(tmp_path / "sections", "1.19", [["Royal_Guardian_v1.20"]])
        with pytest.raises(CaptureError):
            check_stated_version("1.19", tmp_path / "sections", "1.19")
        assert not (tmp_path / "archive").exists()

    def test_a_hotfix_label_is_allowed_through(self, tmp_path: Path) -> None:
        extracted(tmp_path / "sections", "1.20a")
        self.randolist(tmp_path / "sections", "1.20a", [["Royal_Guardian_v1.20"]])
        assert check_stated_version("1.20a", tmp_path / "sections", "1.20a") == "1.20"

    def test_a_build_that_states_nothing_is_captured_and_reported(
        self, tmp_path: Path
    ) -> None:
        # An absence is not a disagreement. A version whose data names none is
        # identified one way fewer, and the capture says so rather than refusing.
        extracted(tmp_path / "sections", "1.18")
        self.randolist(tmp_path / "sections", "1.18", [["nothing here"]])
        result = capture(
            Archive(tmp_path / "archive"),
            label="1.18",
            version="1.18",
            sections_root=tmp_path / "sections",
            exported_root=tmp_path / "exported",
        )
        assert result.stated is None
        assert "states         : nothing" in result.render()

    def test_a_version_with_no_randolist_at_all_is_captured(
        self, tmp_path: Path
    ) -> None:
        # The three codefile builds have no such section; refusing them would
        # make this check a gate on data it was never about.
        extracted(tmp_path / "sections", "2.28")
        assert check_stated_version("2.28", tmp_path / "sections", "2.28") is None


class TestACaptureWithNoName:
    def test_a_hash_only_capture_writes_no_row_in_the_version_table(
        self, tmp_path: Path
    ) -> None:
        # The maintainer, 2026-08-28: a build nobody can name with certainty is
        # stored by hash. The table then means one thing -- a person has said
        # what this build is called -- and a hash is not a person saying
        # anything.
        extracted(tmp_path / "sections", "recovered")
        result = capture(
            Archive(tmp_path / "archive"),
            label=None,
            version="recovered",
            sections_root=tmp_path / "sections",
            exported_root=tmp_path / "exported",
        )
        assert result.labelled is False
        assert result.entry.label == result.entry.short_hash

    def test_an_unnamed_capture_still_reports_what_the_build_states(
        self, tmp_path: Path
    ) -> None:
        # The stated version is the evidence that decides what to relabel it to,
        # so it is read and reported even when there is no label to check.
        extracted(tmp_path / "sections", "recovered")
        (tmp_path / "sections" / "recovered" / f"{SECTION}.json").write_text(
            json.dumps([["Royal_Guardian_v1.20"]]), encoding="utf-8"
        )
        result = capture(
            Archive(tmp_path / "archive"),
            label=None,
            version="recovered",
            sections_root=tmp_path / "sections",
            exported_root=tmp_path / "exported",
        )
        assert result.stated == "1.20"
        assert result.labelled is False

    def test_a_build_with_no_label_cannot_contradict_one(self, tmp_path: Path) -> None:
        extracted(tmp_path / "sections", "recovered")
        (tmp_path / "sections" / "recovered" / f"{SECTION}.json").write_text(
            json.dumps([["Summer_Event_v1.19"]]), encoding="utf-8"
        )
        assert check_stated_version("recovered", tmp_path / "sections", None) == "1.19"
