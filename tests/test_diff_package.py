"""The Comparison protocol and the combined report gathering the four diffs."""

from __future__ import annotations

from idleonwikibot.core.diff import CombinedReport, Comparison
from idleonwikibot.core.diff.assets import diff_assets
from idleonwikibot.core.diff.data import diff_keyed
from idleonwikibot.core.diff.logic import diff_rules
from idleonwikibot.core.diff.sections import diff_manifests
from idleonwikibot.models._core.manifest import ExtractionManifest, ManifestSection
from idleonwikibot.models.plumbing.assets.asset_records import AssetRecord


def _manifest(extracted_as: str, names: list[str], sha256: str = "") -> ExtractionManifest:
    return ExtractionManifest(
        extracted_as=extracted_as, total_definitions=len(names), candidates=len(names), extracted=len(names),
        empty=0, failed=0, sha256=sha256, build_id=None,
        sections=[_section(name, "extracted", 1) for name in names],
    )


def _section(name: str, status: str, entries: int, error: str | None = None) -> ManifestSection:
    return ManifestSection(name=name, owner="", module=None, offset=0, status=status, entries=entries, error=error)


def test_all_four_diffs_satisfy_the_protocol() -> None:
    # Typed as list[Comparison] so mypy checks structural conformance, not just
    # that the objects happen to have a `render` method at runtime.
    comparisons: list[Comparison] = [
        diff_manifests(_manifest("1", ["A"]), _manifest("2", ["A", "B"])),
        diff_assets([_asset("a.png", 1)], [_asset("a.png", 2)]),
        diff_rules({"Fn.R": "return 1"}, {"Fn.R": "return 2"}),
        diff_keyed({"Misc/R": {"A": {"x": 1}}}, {"Misc/R": {"A": {"x": 2}}}),
    ]
    report = CombinedReport(comparisons)

    assert report.needs_attention
    rendered = report.render()
    # One loop rendered all four, each with its own opening line -- and all four
    # name the pair they were asked about, not the one their inputs remember.
    assert "Sections: old -> new" in rendered
    assert "Assets: old -> new" in rendered
    assert "Logic: old -> new" in rendered
    assert "Data: old -> new" in rendered


def test_combined_report_is_quiet_when_nothing_needs_attention() -> None:
    manifest = _manifest("1", ["A"])
    comparisons: list[Comparison] = [diff_manifests(manifest, manifest)]
    assert not CombinedReport(comparisons).needs_attention


def test_sections_diff_names_the_pair_it_was_asked_about() -> None:
    # `sections-diff 1.20b 1.20c` printed `1.20a -> 1.20c`, because
    # `generated/sections/1.20b/_manifest.json` records itself as `1.20a`. The
    # comparison was right and the name was wrong, which is the worse of the
    # two: a reader has no way to detect it.
    result = diff_manifests(
        _manifest("1.20a", ["A"]),
        _manifest("1.20c", ["A", "B"]),
        old_version="1.20b",
        new_version="1.20c",
    )

    assert result.old_version == "1.20b"
    assert "Sections: 1.20b -> 1.20c" in result.render()


def test_a_manifest_extracted_under_another_name_is_said_out_loud() -> None:
    # Not dropped. `capture`, `sweep` and re-derivation all extract under the
    # build's short hash, so the directory a manifest names is often not the
    # label it lives under, and nothing else in the report would say so.
    text = diff_manifests(
        _manifest("25daf0ee63c5", ["A"]),
        _manifest("1.20a", ["A"]),
        old_version="1.20a",
        new_version="1.20b",
    ).render()

    assert "extracted as 25daf0ee63c5 and 1.20a" in text


def test_a_manifest_agreeing_with_its_label_says_nothing() -> None:
    text = diff_manifests(
        _manifest("1.20b", ["A"]),
        _manifest("1.20c", ["A"]),
        old_version="1.20b",
        new_version="1.20c",
    ).render()

    assert "extracted as" not in text


def test_a_hash_is_never_reported_as_a_version() -> None:
    # The defect this pair of fields was separated to end: 46 of 51 archived
    # manifests held the directory's short hash under a key called `version`,
    # so anything reading a build's version out of a manifest got a hash back
    # and had no way to tell. The label lives in `overrides/archive/versions.toml`
    # keyed by sha256 and nowhere else; the manifest says only which directory
    # the extraction was written into.
    manifest = _manifest("25daf0ee63c5", ["A"])

    assert "version" not in ExtractionManifest.model_fields
    assert manifest.extracted_as == "25daf0ee63c5"


def test_one_build_compared_against_itself_is_reported() -> None:
    # `sections/1.20a` once held the build the sweep renamed to `1.20b`, so a
    # pair spelled by directory name compared a build against itself and
    # reported no changes -- correctly, and uselessly. The sha256 both
    # manifests carry is the only thing that can say so.
    text = diff_manifests(
        _manifest("1.20b", ["A"], sha256="ab" * 32),
        _manifest("1.20c", ["A"], sha256="ab" * 32),
        old_version="1.20b",
        new_version="1.20c",
    ).render()

    assert "compares one build against itself" in text


def test_two_different_builds_are_not_called_the_same_one() -> None:
    text = diff_manifests(
        _manifest("1.20b", ["A"], sha256="ab" * 32),
        _manifest("1.20c", ["A"], sha256="cd" * 32),
        old_version="1.20b",
        new_version="1.20c",
    ).render()

    assert "against itself" not in text


def _asset(identifier: str, size: int) -> AssetRecord:
    return AssetRecord.from_entry({"id": identifier, "kind": "IMAGE", "bytes": size, "preload": False})
