"""Tests for recording the Steam manifest a build came from.

The hash says *which* build a capture is; it does not say where to get those
bytes again. On 2026-08-28 the archive was destroyed with six captures in it and
recovering them meant reading dates off a web page and guessing which manifest
matched. The manifest id is the one field that turns that into a command, so it
is written wherever a build is written down: the register line and the version
table both carry it.
"""

from __future__ import annotations

import json
import tomllib
from pathlib import Path

from idleonwikibot.core.store.archive import Archive
from idleonwikibot.core.store.capture import capture
from idleonwikibot.core.store.entry import VersionEntry
from idleonwikibot.core.store.versions import VersionLabel, VersionTable

GID = "1658369253347520411"


def extracted(sections_root: Path, version: str, sha: str = "aa") -> Path:
    """The smallest `_manifest.json` a capture will accept."""
    directory = sections_root / version
    directory.mkdir(parents=True, exist_ok=True)
    (directory / "_manifest.json").write_text(
        json.dumps(
            {"extracted_as": version, "source": f"{version}.js", "sha256": sha * 32}
        ),
        encoding="utf-8",
    )
    return directory


class TestTheManifestIsKeptWithTheCapture:
    def test_a_capture_records_the_manifest_it_came_from(self, tmp_path: Path) -> None:
        extracted(tmp_path / "sections", "1.20")
        result = capture(
            Archive(tmp_path / "archive"),
            label="1.20",
            version="1.20",
            sections_root=tmp_path / "sections",
            exported_root=tmp_path / "exported",
            manifest_id=GID,
        )
        assert result.entry.manifest == GID

    def test_it_survives_being_written_and_read_back(self, tmp_path: Path) -> None:
        # The register is the copy that outlives the process, so a field that
        # only exists in memory is a field the next run does not have.
        extracted(tmp_path / "sections", "1.20")
        archive = Archive(tmp_path / "archive")
        capture(
            archive,
            label="1.20",
            version="1.20",
            sections_root=tmp_path / "sections",
            exported_root=tmp_path / "exported",
            manifest_id=GID,
        )
        assert [one.manifest for one in Archive(tmp_path / "archive").entries()] == [GID]

    def test_a_capture_that_names_no_manifest_says_so_rather_than_inventing_one(
        self, tmp_path: Path
    ) -> None:
        # Most captures predate this field. None is the honest answer and has to
        # round-trip as None, because a wrong manifest id downloads a real build.
        bare = VersionEntry(
            sha256="aa" * 32, captured="2026-08-28", directory="aaaa", label="1.20"
        )
        assert VersionEntry.from_json(bare.to_json()).manifest is None


class TestAnUnnamedCaptureIsStillInTheRegister:
    def test_it_gets_a_line_even_with_no_label(self, tmp_path: Path) -> None:
        # It used to write every artefact, its bundle and its pak, and leave no
        # row saying they were there -- 19 MB on disk and invisible to
        # `archive list`, to the sweep's resume, and to the naming pass. Being
        # in the register is a fact about what the archive holds; having a name
        # is a fact about what somebody has decided to call it.
        extracted(tmp_path / "sections", "1.20")
        archive = Archive(tmp_path / "archive")
        capture(
            archive,
            label=None,
            version="1.20",
            sections_root=tmp_path / "sections",
            exported_root=tmp_path / "exported",
            manifest_id=GID,
        )
        entries = Archive(tmp_path / "archive").entries()
        assert [one.short_hash for one in entries] == ["aaaaaaaaaaaa"]
        assert entries[0].manifest == GID

    def test_it_is_still_not_named(self, tmp_path: Path) -> None:
        # The register gains a line; the version table does not.
        extracted(tmp_path / "sections", "1.20")
        archive = Archive(tmp_path / "archive")
        result = capture(
            archive,
            label=None,
            version="1.20",
            sections_root=tmp_path / "sections",
            exported_root=tmp_path / "exported",
        )
        assert result.labelled is False
        assert Archive(tmp_path / "archive").versions.rows() == []

    def test_a_sweep_can_resume_past_it(self, tmp_path: Path) -> None:
        # The point of the register line: a ten-hour run that stops halfway
        # asks the archive which manifests it already has.
        extracted(tmp_path / "sections", "1.20")
        capture(
            Archive(tmp_path / "archive"),
            label=None,
            version="1.20",
            sections_root=tmp_path / "sections",
            exported_root=tmp_path / "exported",
            manifest_id=GID,
        )
        held = {
            one.manifest
            for one in Archive(tmp_path / "archive").entries()
            if one.manifest is not None
        }
        assert held == {GID}


class TestTheStatedVersionIsKeptToo:
    def test_a_capture_records_what_the_build_states(self, tmp_path: Path) -> None:
        # A capture stores four files and `RANDOlist` is not one of them, so
        # without this the only copy is in `generated/`, which is scratch.
        # Naming a swept run reads it long after the scratch is gone.
        sections = tmp_path / "sections"
        extracted(sections, "1.20")
        (sections / "1.20" / "RANDOlist.json").write_text(
            json.dumps([["Royal_Guardian_v1.20"]]), encoding="utf-8"
        )
        result = capture(
            Archive(tmp_path / "archive"),
            label="1.20",
            version="1.20",
            sections_root=sections,
            exported_root=tmp_path / "exported",
        )
        assert result.entry.stated == "1.20"
        assert Archive(tmp_path / "archive").entries()[0].stated == "1.20"

    def test_a_build_that_states_nothing_records_nothing(self, tmp_path: Path) -> None:
        extracted(tmp_path / "sections", "1.20")
        result = capture(
            Archive(tmp_path / "archive"),
            label="1.20",
            version="1.20",
            sections_root=tmp_path / "sections",
            exported_root=tmp_path / "exported",
        )
        assert result.entry.stated is None


class TestTheVersionTableCarriesItToo:
    def test_the_row_written_holds_the_manifest(self, tmp_path: Path) -> None:
        table = VersionTable(tmp_path / "versions.toml")
        table.record(VersionLabel("aa" * 32, "1.20", "24933264", GID))
        rows = tomllib.loads((tmp_path / "versions.toml").read_text(encoding="utf-8"))
        assert rows["version"][0]["manifest"] == GID

    def test_it_is_read_back_off_the_file(self, tmp_path: Path) -> None:
        table = VersionTable(tmp_path / "versions.toml")
        table.record(VersionLabel("aa" * 32, "1.20", "24933264", GID))
        assert VersionTable(tmp_path / "versions.toml").rows()[0].manifest == GID

    def test_a_row_with_no_manifest_shows_the_field_rather_than_omitting_it(
        self, tmp_path: Path
    ) -> None:
        # Same reason as `steam_build = false`: an absent key and an unknown id
        # read the same to tomllib, and a row that shows the field is one a
        # person can fill in without looking up the format.
        table = VersionTable(tmp_path / "versions.toml")
        table.record(VersionLabel("aa" * 32, "1.20"))
        text = (tmp_path / "versions.toml").read_text(encoding="utf-8")
        assert "manifest = false" in text
        assert VersionTable(tmp_path / "versions.toml").rows()[0].manifest is None

    def test_relabelling_keeps_the_way_back_to_the_build(self, tmp_path: Path) -> None:
        # A recovered build is captured under its hash and named later. If the
        # rename dropped the manifest, naming it would cost the thing that made
        # it recoverable in the first place.
        table = VersionTable(tmp_path / "versions.toml")
        table.record(VersionLabel("aa" * 32, "1.20", "24933264", GID))
        renamed = table.relabel("1.20", "1.20a")
        assert renamed.manifest == GID
        assert VersionTable(tmp_path / "versions.toml").rows()[0].manifest == GID
