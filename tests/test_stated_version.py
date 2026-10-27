"""Tests for the version the game states about itself.

A build has three names: the bundle's hash, the Steam build id, and the one the
game's own data carries. The third is the only one that can contradict a label
somebody typed, which is what it is for -- a build recovered from Steam has a
filename and a store page and nothing else.
"""

from __future__ import annotations

import ast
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
            {"extracted_as": version, "source": f"{version}.js", "sha256": "aa" * 32}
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
        # A build nobody can name with certainty is stored by hash. The table
        # then means one thing -- a person has said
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


class TestNothingReadsTheSectionByRowNumber:
    """The invariant behind "found by shape, never by position".

    The banner sits at row 61 of 115 today and moves whenever the developer adds
    a row above it. A name for a row is not a licence to index by position: the
    two modules that hold the whole section and pick something out of it must
    reach it by pattern or by key, never by a row number written into the code.
    """

    #: The modules that hold the whole of `RANDOlist` and choose from it. A
    #: repository reading fixed *columns* of one row is a different thing and is
    #: not listed -- `EquipmentSetRepo`'s `meta[0]` is a column of a row it was
    #: handed, not a row of the section.
    HOLDERS = (
        "idleonwikibot/core/store/stated_version.py",
        "idleonwikibot/repos/plumbing/game_lists/rando_list_repo.py",
    )

    @pytest.mark.parametrize("module", HOLDERS)
    def test_it_subscripts_no_row_by_a_literal_number(self, module: str) -> None:
        # A row number written into either of these is the failure the whole
        # module docstring exists to prevent: it keeps working until the day the
        # developer inserts a row, and then reports the wrong build's version
        # under the right label. Checked on the syntax tree rather than by
        # reading the text, so a number split across lines cannot hide.
        source = Path(module).read_text(encoding="utf-8")
        literal_indexes = [
            node.slice.value
            for node in ast.walk(ast.parse(source))
            if isinstance(node, ast.Subscript)
            and isinstance(node.slice, ast.Constant)
            and isinstance(node.slice.value, int)
            and not isinstance(node.slice.value, bool)
            and not _is_own_sections(node.value)
        ]
        assert not literal_indexes, (
            f"{module} indexes something by the literal row number(s) "
            f"{literal_indexes}. This section is read by pattern or by key."
        )


@pytest.mark.archive
class TestAcrossEveryArchivedCapture:
    def test_the_banner_is_found_in_every_capture_that_carries_one(self) -> None:
        # The route's whole worth is on builds recovered from Steam, where the
        # only other evidence is a filename. A regression here would show up as
        # a `None` that reads as "this build states nothing", which is a real
        # answer and so would not look like a fault.
        captures = _archived_rando_lists()
        if not captures:
            pytest.skip("no capture on this machine holds the list this reads")
        silent = [label for label, rows in captures if not stated_versions(rows)]
        assert not silent, f"{len(silent)} captures state no version: {silent}"

    def test_every_capture_states_exactly_one_version(self) -> None:
        # Two matches would mean the pattern has caught something that is not a
        # release banner, and `stated_version` returns the first -- a coin toss
        # that would look like a confident answer.
        captures = _archived_rando_lists()
        if not captures:
            pytest.skip("no capture on this machine holds the list this reads")
        many = {
            label: found
            for label, rows in captures
            if len(found := stated_versions(rows)) != 1
        }
        assert not many, f"captures stating other than one version: {many}"

    def test_the_captures_are_actually_being_read(self) -> None:
        # Both checks above pass on an empty list, which is what a changed
        # export key would produce: the archive would look clean because nothing
        # in it was opened.
        assert len(_archived_rando_lists()) > 40


def _is_own_sections(value: ast.expr) -> bool:
    """Whether a subscript is on the repository's own `sections` tuple.

    `self.sections[0]` picks a section name out of a class attribute and is not
    a row index. Excluded by name rather than by loosening the check, so the one
    thing this test exists to catch -- a row reached by its position -- is still
    caught everywhere else in the module.
    """
    return isinstance(value, ast.Attribute) and value.attr == "sections"


def _archived_rando_lists() -> list[tuple[str, list[list[str]]]]:
    """Every archived capture's copy of the list the banner lives in.

    Read out of each capture's exported repositories rather than a section file:
    the archive keeps what was published for a build, and that is what is still
    there years after the bundle it came from stopped being downloadable.
    """
    found: list[tuple[str, list[list[str]]]] = []
    for data_file in sorted(Path("archive").glob("*/data.json")):
        data = json.loads(data_file.read_text(encoding="utf-8"))
        key = next((k for k in data if k.endswith("RandoListRepo")), None)
        if key is None:
            continue
        entries = data[key]
        rows = entries.values() if isinstance(entries, dict) else entries
        manifest = json.loads(
            (data_file.parent / "manifest.json").read_text(encoding="utf-8")
        )
        found.append(
            (
                str(manifest.get("extracted_as", data_file.parent.name)),
                [list(entry.get("elements", [])) for entry in rows],
            )
        )
    return found
