"""The update report: what broke, what is new, what changed."""

from __future__ import annotations

import json
from pathlib import Path
from types import SimpleNamespace
from typing import cast

from idleonwikibot.core.coverage import not_yet_read as nyr
from idleonwikibot.core.diff.data import ExportDiff, RepoDiff
from idleonwikibot.core.export.run import PROBLEMS
from idleonwikibot.core.store.report import Changelog, Comparison
from idleonwikibot.core.store.update_report import build_report, load_report, write_report

#: Each entry as the extractor writes it, only the name, status and error set to the case.
_ENTRY = {"owner": "N", "module": None, "offset": 0, "entries": 0, "error": None}

MANIFEST = {
    "sections": [
        {**_ENTRY, "name": "_customblocks", "status": "extracted"},
        {**_ENTRY, "name": "_customblocks.anvil_point_costs", "status": "failed",
         "error": "_customBlock_RunCodeOfType is not in this build"},
        {**_ENTRY, "name": "JellyUPG", "status": "extracted"},
    ]
}


def _roots(tmp_path: Path, previous_problems: dict[str, list[str]] | None) -> tuple[Path, Path]:
    sections = tmp_path / "sections"
    (sections / "1.22").mkdir(parents=True)
    (sections / "1.22" / "_manifest.json").write_text(json.dumps(MANIFEST), encoding="utf-8")
    exported = tmp_path / "exported"
    (exported / "1.22").mkdir(parents=True)
    (exported / "1.22" / PROBLEMS).write_text(
        json.dumps({"CardRepo": ["row 3 has no name", "row 9 has no name"]}), encoding="utf-8"
    )
    if previous_problems is not None:
        (exported / "1.21").mkdir(parents=True)
        (exported / "1.21" / PROBLEMS).write_text(json.dumps(previous_problems), encoding="utf-8")
    return sections, exported


def _lists() -> nyr.NotYetRead:
    return nyr.NotYetRead(
        label="1.22",
        previous="1.21",
        compared=["sections", "columns", "rules", "handlers"],
        sections=[
            nyr.UnreadSection("JellyUPG", 12, 4, [], [], True),
            nyr.UnreadSection("AFKcode", 3, None, [], [], False),
        ],
        code=[nyr.CodeEntry("chain", 50, "", ["RunCodeOfType.Costs2TypeAnvilPA"], [], True)],
    )


def test_every_refusing_fact_is_listed(tmp_path: Path) -> None:
    sections, exported = _roots(tmp_path, {})
    report = build_report("1.22", sections, exported, _lists(), {}, None)
    assert report.refused_facts == {
        "anvil_point_costs": "_customBlock_RunCodeOfType is not in this build"
    }


def test_only_problems_the_previous_build_did_not_have_are_new(tmp_path: Path) -> None:
    sections, exported = _roots(tmp_path, {"CardRepo": ["row 3 has no name"]})
    report = build_report("1.22", sections, exported, _lists(), {}, None)
    assert report.problems_compared
    assert report.new_problems == {"CardRepo": ["row 9 has no name"]}


def test_with_nothing_to_compare_every_problem_is_listed_and_says_so(tmp_path: Path) -> None:
    sections, exported = _roots(tmp_path, None)
    report = build_report("1.22", sections, exported, _lists(), {}, None)
    assert not report.problems_compared
    assert report.new_problems == {"CardRepo": ["row 3 has no name", "row 9 has no name"]}


def test_what_is_new_is_the_lists_entries_marked_new(tmp_path: Path) -> None:
    sections, exported = _roots(tmp_path, {})
    report = build_report("1.22", sections, exported, _lists(), {"BadRepo": "KeyError: 3"}, None)
    assert report.new_sections == ["JellyUPG"]
    assert report.new_code == ["chain of 50 in RunCodeOfType.Costs2TypeAnvilPA"]
    assert report.totals["sections"] == 2
    assert report.broke == 3  # one fact, one failed repository, one with new problems


def test_the_report_survives_its_file(tmp_path: Path) -> None:
    sections, exported = _roots(tmp_path, {})
    report = build_report("1.22", sections, exported, _lists(), {}, None, no_changelog="first")
    write_report(report, exported)
    assert load_report("1.22", exported) == report


def test_a_fact_whose_value_moved_is_listed_for_review(tmp_path: Path) -> None:
    # Both builds read `tiny_cog_roll`, with a different chance: a patch moved
    # it, or the shape now matches other code. Either wants a look.
    sections, exported = _roots(tmp_path, {})
    (sections / "1.21").mkdir()
    (sections / "1.21" / "_customblocks.json").write_text(
        json.dumps({"tiny_cog_roll": {"climbChance": 0.5}, "same": {"a": 1}, "gone": {}}), encoding="utf-8"
    )
    (sections / "1.22" / "_customblocks.json").write_text(
        json.dumps({"tiny_cog_roll": {"climbChance": 0.4}, "same": {"a": 1}, "new": {}}), encoding="utf-8"
    )
    report = build_report("1.22", sections, exported, _lists(), {}, None)
    assert report.changed_facts == ["tiny_cog_roll"]


def test_a_report_written_after_the_capture_says_failures_were_not_kept(tmp_path: Path) -> None:
    from idleonwikibot.core.store.update_report import UpdateReport

    report = UpdateReport(label="1.22", previous="1.21", failed_unknown=True)
    assert UpdateReport.from_json(report.to_json()).failed_unknown is True
    older = report.to_json()
    del older["failed_unknown"]
    assert UpdateReport.from_json(older).failed_unknown is False


def test_update_report_is_a_command() -> None:
    import argparse

    from idleonwikibot.core.cli import update_report

    parser = argparse.ArgumentParser()
    update_report.add_parser(parser.add_subparsers())
    assert parser.parse_args(["update-report", "--version", "1.22"]).version == "1.22"


def test_the_repositories_the_data_comparison_touched_are_listed_by_name(tmp_path: Path) -> None:
    sections, exported = _roots(tmp_path, {})
    moved = ExportDiff("1.21", "1.22", [RepoDiff("TomeRepo", added=["a"]), RepoDiff("ItemRepo"), RepoDiff("ArcadeRepo", removed=["b"])])
    data = Comparison(None, "2. DATA", "", result=moved)
    changelog = cast(Changelog, SimpleNamespace(comparisons=[data]))
    report = build_report("1.22", sections, exported, _lists(), {}, changelog)
    assert report.changed_repositories == ["ArcadeRepo", "TomeRepo"]
