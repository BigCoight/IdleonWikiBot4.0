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
    # One loop rendered all four, each with its own opening line.
    assert "Sections: 1 -> 2" in rendered
    assert "Assets: old -> new" in rendered
    assert "Logic: old -> new" in rendered
    assert "Data: old -> new" in rendered


def test_combined_report_is_quiet_when_nothing_needs_attention() -> None:
    manifest = _manifest("1", ["A"])
    comparisons: list[Comparison] = [diff_manifests(manifest, manifest)]
    assert not CombinedReport(comparisons).needs_attention
