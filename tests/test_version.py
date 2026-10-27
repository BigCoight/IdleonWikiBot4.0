"""Tests for the Version object."""

from __future__ import annotations

import json
from pathlib import Path

import pytest

from idleonwikibot.core.extract.errors import SectionNotFound
from idleonwikibot.repos._core.version import Version


@pytest.fixture
def sections_root(tmp_path: Path) -> Path:
    directory = tmp_path / "2.35"
    directory.mkdir(parents=True)
    (directory / "JadeUpg.json").write_text(
        json.dumps([["Quick_Ref_Access", "500"]]), encoding="utf-8"
    )
    (directory / "_manifest.json").write_text(
        json.dumps({"version": "2.35", "sections": []}), encoding="utf-8"
    )
    return tmp_path


class TestLoading:
    def test_reads_a_section(self, sections_root: Path) -> None:
        version = Version("2.35", sections_root)
        assert version.section("JadeUpg") == [["Quick_Ref_Access", "500"]]

    def test_sections_are_cached(self, sections_root: Path) -> None:
        version = Version("2.35", sections_root)
        assert version.section("JadeUpg") is version.section("JadeUpg")

    def test_missing_section_raises(self, sections_root: Path) -> None:
        # Returning "" here makes a renamed section produce no data, silently.
        version = Version("2.35", sections_root)
        with pytest.raises(SectionNotFound, match="Nope"):
            version.section("Nope")

    def test_has_section(self, sections_root: Path) -> None:
        version = Version("2.35", sections_root)
        assert version.has_section("JadeUpg")
        assert not version.has_section("Nope")

    def test_manifest_is_excluded_from_available_sections(
        self, sections_root: Path
    ) -> None:
        assert Version("2.35", sections_root).available_sections() == ["JadeUpg"]

    def test_unextracted_version_fails_with_instructions(self, tmp_path: Path) -> None:
        with pytest.raises(FileNotFoundError, match="python -m idleonwikibot extract"):
            Version("9.99", tmp_path)


class TestStrictness:
    def test_lenient_records_a_warning(self, sections_root: Path) -> None:
        version = Version("2.35", sections_root, strict=False)
        version.problem("sellPrice was 'abc'")
        assert version.warnings == ["sellPrice was 'abc'"]

    def test_strict_raises(self, sections_root: Path) -> None:
        version = Version("2.35", sections_root, strict=True)
        with pytest.raises(ValueError, match="sellPrice"):
            version.problem("sellPrice was 'abc'")

    def test_lenient_is_the_default(self, sections_root: Path) -> None:
        assert Version("2.35", sections_root).strict is False

    def test_summary_reads_cleanly_when_quiet(self, sections_root: Path) -> None:
        assert Version("2.35", sections_root).warning_summary() == "2.35: no problems"


class TestIndependence:
    def test_two_versions_coexist(self, tmp_path: Path) -> None:
        """The whole point of Version being a value rather than class state.

        Shared class state cannot do this: comparing means parsing one version,
        deep copying the result out, then overwriting the shared state with the
        other.
        """
        for name, payload in (("2.34", [["old"]]), ("2.35", [["new"]])):
            directory = tmp_path / name
            directory.mkdir()
            (directory / "JadeUpg.json").write_text(
                json.dumps(payload), encoding="utf-8"
            )

        old = Version("2.34", tmp_path)
        new = Version("2.35", tmp_path)

        assert old.section("JadeUpg") == [["old"]]
        assert new.section("JadeUpg") == [["new"]]
