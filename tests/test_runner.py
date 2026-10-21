"""End-to-end tests: a miniature bundle in, JSON files out."""

from __future__ import annotations

import json
from pathlib import Path

import pytest

from idleonwikibot.core.diff.sections import diff_versions
from idleonwikibot.core.extract.errors import SectionNotFound
from idleonwikibot.core.extract.runner import (
    ExtractionReport,
    extract_bundle,
    load_section,
)

BUNDLE = b"""
z["scripts.MonsterDefinitions"] = G;
G.__name__ = "scripts.MonsterDefinitions";
G.MONSTER_TYPE = "Monster";
G.make = function () {
    G.monsterDefs = new l();
    G.addNewMonster("ForgeA", { Name: "Fire_Forge", HP: 420, Type: G.MONSTER_TYPE });
};
la.JadeUpg = function () {
    return ["Quick_Ref_Access 500 1 0".split(" "), "Level_Exemption 500 1 5".split(" ")];
};
Qa.IDforCardBonus = function () {
    var a = new l();
    a.h["1"] = "+{_Base_HP";
    return a;
};
ea.Nothing = function () {
    return [];
};
ea.EngineThing = function () {
    return window.document;
};
"""

# Same bundle, one section gained an entry and one new section appeared.
BUNDLE_NEXT = BUNDLE.replace(
    b'return ["Quick_Ref_Access 500 1 0".split(" "), "Level_Exemption 500 1 5".split(" ")];',
    b'return ["Quick_Ref_Access 500 1 0".split(" "), "Level_Exemption 500 1 5".split(" "),'
    b' "Brand_New_Upgrade 500 1 6".split(" ")];',
) + b"""
la.BrandNewSection = function () {
    return ["hello".split(" ")];
};
"""


Extracted = tuple[ExtractionReport, Path]


@pytest.fixture
def extracted(tmp_path: Path) -> tuple[ExtractionReport, Path]:
    bundle = tmp_path / "N.js"
    bundle.write_bytes(BUNDLE)
    root = tmp_path / "sections"
    report = extract_bundle(bundle, "1.00", root)
    return report, root


class TestExtraction:
    def test_writes_one_file_per_section(self, extracted: Extracted) -> None:
        _, root = extracted
        assert (root / "1.00" / "JadeUpg.json").is_file()
        assert (root / "1.00" / "IDforCardBonus.json").is_file()

    def test_make_functions_are_named_after_their_script(self, extracted: Extracted) -> None:
        _, root = extracted
        assert (root / "1.00" / "scripts.MonsterDefinitions.json").is_file()

    def test_collected_definitions_resolve_module_constants(self, extracted: Extracted) -> None:
        _, root = extracted
        monsters = load_section("scripts.MonsterDefinitions", "1.00", root)
        assert monsters["ForgeA"] == {
            "Name": "Fire_Forge",
            "HP": 420,
            "Type": "Monster",
            "registeredBy": "Monster",
        }

    def test_haxe_maps_serialise_as_objects(self, extracted: Extracted) -> None:
        _, root = extracted
        assert load_section("IDforCardBonus", "1.00", root) == {"1": "+{_Base_HP"}

    def test_empty_sections_are_skipped_not_written(self, extracted: Extracted) -> None:
        report, root = extracted
        assert not (root / "1.00" / "Nothing.json").exists()
        assert any(
            section.name == "Nothing" and section.status == "empty"
            for section in report.sections
        )

    def test_engine_functions_are_recorded_as_failures(self, extracted: Extracted) -> None:
        report, _ = extracted
        failure = next(s for s in report.sections if s.name == "EngineThing")
        assert failure.status == "failed"
        assert failure.error is not None and "window" in failure.error

    def test_manifest_is_written(self, extracted: Extracted) -> None:
        _, root = extracted
        manifest = json.loads(
            (root / "1.00" / "_manifest.json").read_text(encoding="utf-8")
        )
        # The directory the extraction was written into, not the build's
        # version. Asserting a label here would pass for `update` and fail for
        # every capture, sweep and re-derivation, which all extract under the
        # short hash -- and it is why 46 archived manifests held a hash in a
        # field named `version`.
        assert manifest["extracted_as"] == "1.00"
        assert manifest["extracted"] >= 3

    def test_missing_section_raises_rather_than_returning_empty(
        self, extracted: Extracted
    ) -> None:
        # Returning "" for a section that cannot be found makes a renamed
        # section produce no data, silently. This must fail instead.
        _, root = extracted
        with pytest.raises(SectionNotFound, match="NopeNotHere"):
            load_section("NopeNotHere", "1.00", root)


class TestSectionDiff:
    def test_reports_new_and_resized_sections(self, tmp_path: Path) -> None:
        root = tmp_path / "sections"
        for version, payload in (("1.00", BUNDLE), ("1.01", BUNDLE_NEXT)):
            bundle = tmp_path / f"N{version}.js"
            bundle.write_bytes(payload)
            extract_bundle(bundle, version, root)

        result = diff_versions("1.00", "1.01", root)

        assert "BrandNewSection" in result.added
        assert ("JadeUpg", 2, 3) in result.resized
        assert result.removed == []
        assert result.needs_attention

    def test_render_is_readable(self, tmp_path: Path) -> None:
        root = tmp_path / "sections"
        for version, payload in (("1.00", BUNDLE), ("1.01", BUNDLE_NEXT)):
            bundle = tmp_path / f"N{version}.js"
            bundle.write_bytes(payload)
            extract_bundle(bundle, version, root)
        text = diff_versions("1.00", "1.01", root).render()
        assert "NEW sections" in text
        assert "BrandNewSection" in text


class TestWorkers:
    def test_the_resource_pass_in_a_second_process_writes_the_same_sections(
        self, tmp_path: Path
    ) -> None:
        bundle = tmp_path / "game.js"
        bundle.write_bytes(BUNDLE)
        one, beside = tmp_path / "one", tmp_path / "beside"
        extract_bundle(bundle, "1.00", one, workers=1)
        extract_bundle(bundle, "1.00", beside, workers=0)

        def read(root: Path) -> dict[str, object]:
            found: dict[str, object] = {}
            for path in sorted((root / "1.00").iterdir()):
                text = json.loads(path.read_text(encoding="utf-8"))
                if path.name == "_manifest.json":
                    for section in text["sections"]:
                        section.pop("fact_seconds", None)
                found[path.name] = text
            return found

        assert read(one) == read(beside)
