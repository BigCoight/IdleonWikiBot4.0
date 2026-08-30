"""The Comparison protocol and the combined report gathering the four diffs."""

from __future__ import annotations

from idleonwikibot.core.diff import CombinedReport, Comparison
from idleonwikibot.core.diff.assets import diff_assets
from idleonwikibot.core.diff.data import diff_keyed
from idleonwikibot.core.diff.logic import diff_rules
from idleonwikibot.core.diff.sections import diff_manifests


def _manifest(version: str, names: list[str]) -> dict[str, object]:
    return {
        "version": version,
        "sections": [
            {"name": name, "status": "extracted", "entries": 1} for name in names
        ],
    }


def test_all_four_diffs_satisfy_the_protocol() -> None:
    # Typed as list[Comparison] so mypy checks structural conformance, not just
    # that the objects happen to have a `render` method at runtime.
    comparisons: list[Comparison] = [
        diff_manifests(_manifest("1", ["A"]), _manifest("2", ["A", "B"])),
        diff_assets([{"id": "a.png", "bytes": 1}], [{"id": "a.png", "bytes": 2}]),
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


def test_a_manifest_recording_another_version_is_said_out_loud() -> None:
    # Not dropped. A manifest whose recorded version is not the label it lives
    # under means that directory was extracted under another name, and nothing
    # else in the report would say so.
    text = diff_manifests(
        _manifest("25daf0ee63c5", ["A"]),
        _manifest("1.20a", ["A"]),
        old_version="1.20a",
        new_version="1.20b",
    ).render()

    assert "record themselves as 25daf0ee63c5 and 1.20a" in text


def test_a_manifest_agreeing_with_its_label_says_nothing() -> None:
    text = diff_manifests(
        _manifest("1.20b", ["A"]),
        _manifest("1.20c", ["A"]),
        old_version="1.20b",
        new_version="1.20c",
    ).render()

    assert "record themselves" not in text
