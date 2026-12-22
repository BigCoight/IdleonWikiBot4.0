"""`update` runs a build's steps in order, resumes after a failure, and keeps `latest/` clean.

Each test holds on every build: the step list's order and reads, what a resumed
run skips, what a failed step leaves on disk, and when `latest/` may be
refreshed. The steps here are small stand-ins written into a temporary folder.
"""

from __future__ import annotations

import json
from pathlib import Path
from types import SimpleNamespace
from unittest import mock

import pytest

from idleonwikibot import paths
from idleonwikibot.core.store import event_shop, steps
from idleonwikibot.core.store.archive import Archive
from idleonwikibot.core.store.fingerprint import code_digest
from idleonwikibot.core.store.latest import LATEST
from idleonwikibot.core.store.step_outputs import restore
from idleonwikibot.core.store.steps import Hold, Outcome, Record, Step, run_steps
from idleonwikibot.core.store.update import (
    CLEAN_FOR_LATEST,
    STAGES,
    STEPS,
    _latest,
    build_steps,
)
from idleonwikibot.core.store.update import (
    LATEST as LATEST_STEP,
)
from idleonwikibot.core.store.update_report import UpdateReport, write_report
from idleonwikibot.core.store.update_state import Build, UpdateResult
from idleonwikibot.core.store.versions import VERSIONS_FILE


def _build(tmp_path: Path, label: str = "9.99", **options: object) -> Build:
    source = SimpleNamespace(sha256="ab" * 32, data=b"", origin="x", short_hash="abababababab", build_id=None)
    archive = mock.Mock(root=tmp_path / "archive")
    archive.in_build_order.return_value = [SimpleNamespace(label=label)]
    archive.find.return_value = SimpleNamespace(label=label)
    return Build(
        label=label, archive=archive, sections_root=tmp_path / "sections",
        exported_root=tmp_path / "exported", source=source,  # type: ignore[arg-type]
        pak=None, result=UpdateResult(source=source),  # type: ignore[arg-type]
        **options,  # type: ignore[arg-type]
    )


class TestTheStepList:
    def test_the_steps_run_in_the_declared_order(self, tmp_path: Path) -> None:
        assert [one.name for one in build_steps(_build(tmp_path))] == list(STEPS)
        assert STAGES[1:] == STEPS

    def test_a_step_reads_only_steps_before_it(self, tmp_path: Path) -> None:
        seen: set[str] = set()
        for step in build_steps(_build(tmp_path)):
            assert set(step.reads) | set(step.wants) <= seen
            seen.add(step.name)

    def test_every_output_is_inside_the_builds_own_trees(self, tmp_path: Path) -> None:
        build = _build(tmp_path)
        for step in build_steps(build):
            for output in step.outputs:
                assert build.folder in output.parents or build.sections in (output, *output.parents)

    def test_nothing_reads_the_wiki_unless_asked(self, tmp_path: Path) -> None:
        offline = {one.name: one for one in build_steps(_build(tmp_path))}
        asked = {one.name: one for one in build_steps(_build(tmp_path, wiki_reads=True))}
        assert offline["pictures"].skip is not None
        assert asked["pictures"].skip is None

    def test_latest_waits_for_every_step_it_must_be_clean_of(self, tmp_path: Path) -> None:
        latest = next(one for one in build_steps(_build(tmp_path)) if one.name == LATEST_STEP)
        assert set(CLEAN_FOR_LATEST) <= {*latest.reads, *latest.wants}


def _writer(path: Path, text: str, calls: list[str], name: str, fail: bool = False) -> Step:
    def run() -> str:
        calls.append(name)
        path.mkdir(parents=True, exist_ok=True)
        (path / "out.txt").write_text(text, encoding="utf-8")
        if fail:
            raise ValueError("broke half way")
        return "wrote"
    return Step(name, run, outputs=(path,))


def _chain(folder: Path, calls: list[str], fail_b: bool = False, text: str = "new") -> list[Step]:
    a = _writer(folder / "a", text, calls, "a")
    b = _writer(folder / "b", text, calls, "b", fail=fail_b)
    c = _writer(folder / "c", text, calls, "c")
    d = _writer(folder / "d", text, calls, "d")
    return [a, Step("b", b.run, reads=("a",), outputs=b.outputs), Step("c", c.run, reads=("b",), outputs=c.outputs),
            Step("d", d.run, reads=("a",), outputs=d.outputs)]


class TestResuming:
    def test_a_failed_step_keeps_its_last_good_output_and_the_run_goes_on(self, tmp_path: Path) -> None:
        calls: list[str] = []
        run_steps(_chain(tmp_path, calls), tmp_path)
        done = run_steps(_chain(tmp_path, calls, fail_b=True, text="half"), tmp_path, redo=("a",))
        outcomes = {one.name: one.outcome for one in done}
        assert outcomes == {"a": Outcome.DONE, "b": Outcome.FAILED, "c": Outcome.SKIPPED, "d": Outcome.DONE}
        assert (tmp_path / "b" / "out.txt").read_text(encoding="utf-8") == "new"
        assert not (tmp_path / "b.previous").exists()

    def test_a_second_run_starts_at_the_first_unfinished_step(self, tmp_path: Path) -> None:
        calls: list[str] = []
        run_steps(_chain(tmp_path, calls, fail_b=True), tmp_path)
        calls.clear()
        done = run_steps(_chain(tmp_path, calls), tmp_path)
        assert calls == ["b", "c"]
        assert [one.outcome for one in done] == [Outcome.KEPT, Outcome.DONE, Outcome.DONE, Outcome.KEPT]

    def test_a_crash_part_way_is_put_back_on_the_next_start(self, tmp_path: Path) -> None:
        calls: list[str] = []
        run_steps(_chain(tmp_path, calls), tmp_path)
        # A run that died inside `b`: its output moved aside, half a new one written.
        (tmp_path / "b").rename(tmp_path / "b.previous")
        (tmp_path / "b").mkdir()
        (tmp_path / "b" / "out.txt").write_text("half", encoding="utf-8")
        assert restore(tmp_path / "b")
        assert (tmp_path / "b" / "out.txt").read_text(encoding="utf-8") == "new"

    def test_redo_runs_the_step_and_every_step_reading_it(self, tmp_path: Path) -> None:
        calls: list[str] = []
        run_steps(_chain(tmp_path, calls), tmp_path)
        calls.clear()
        run_steps(_chain(tmp_path, calls), tmp_path, redo=("b",))
        assert calls == ["b", "c"]

    def test_a_change_to_a_steps_code_runs_it_and_what_reads_it(
        self, tmp_path: Path, monkeypatch: pytest.MonkeyPatch
    ) -> None:
        calls: list[str] = []
        run_steps(_chain(tmp_path, calls), tmp_path)
        calls.clear()
        real = Step.digest
        monkeypatch.setattr(Step, "digest", lambda self: "changed" if self.name == "b" else real(self))
        run_steps(_chain(tmp_path, calls), tmp_path)
        assert calls == ["b", "c"]

    def test_a_step_skipped_by_choice_keeps_its_output_for_the_steps_after(self, tmp_path: Path) -> None:
        calls: list[str] = []
        first = _chain(tmp_path, calls)
        run_steps(first, tmp_path)
        calls.clear()
        chosen = [first[0], Step("b", first[1].run, reads=("a",), outputs=first[1].outputs, skip="not asked"),
                  *first[2:]]
        done = run_steps(chosen, tmp_path, redo=("b",))
        assert {one.name: one.outcome for one in done}["b"] is Outcome.SKIPPED
        assert calls == []

    def test_redo_names_a_step(self, tmp_path: Path) -> None:
        with pytest.raises(KeyError):
            run_steps(_chain(tmp_path, []), tmp_path, redo=("nothing",))


def _clean_record(build: Build) -> None:
    record = Record.load(build.folder)
    for name in CLEAN_FOR_LATEST:
        record.note(Step(name, lambda: None), Outcome.DONE, "", {})


class TestLatest:
    def test_a_refused_fact_leaves_latest_as_it_was(self, tmp_path: Path) -> None:
        build = _build(tmp_path)
        (build.exported_root / LATEST).mkdir(parents=True)
        (build.exported_root / LATEST / "kept.txt").write_text("before", encoding="utf-8")
        _clean_record(build)
        report = UpdateReport(label=build.label, previous=None)
        report.refused_facts = {"some_fact": "matches nothing"}
        write_report(report, build.exported_root)
        with pytest.raises(Hold):
            _latest(build)
        assert (build.exported_root / LATEST / "kept.txt").read_text(encoding="utf-8") == "before"
        assert build.result.held == ["fact refused: some_fact"]

    def test_an_unfinished_step_leaves_latest_as_it_was(self, tmp_path: Path) -> None:
        build = _build(tmp_path)
        write_report(UpdateReport(label=build.label, previous=None), build.exported_root)
        with pytest.raises(Hold):
            _latest(build)
        assert not (build.exported_root / LATEST).exists()

    def test_a_clean_build_is_mirrored(self, tmp_path: Path) -> None:
        build = _build(tmp_path)
        _clean_record(build)
        write_report(UpdateReport(label=build.label, previous=None), build.exported_root)
        assert _latest(build)
        assert (build.exported_root / LATEST / "update_report.json").is_file()
        assert not (build.exported_root / LATEST / steps.RECORD).exists()


class TestArchiveLabels:
    def test_a_checkouts_archive_reads_that_checkouts_table(self, tmp_path: Path) -> None:
        table = tmp_path / VERSIONS_FILE.relative_to(paths.REPO_ROOT)
        table.parent.mkdir(parents=True)
        table.write_text("", encoding="utf-8")
        assert Archive(tmp_path / "archive").versions.path == table

    def test_a_scratch_archive_keeps_a_table_of_its_own(self, tmp_path: Path) -> None:
        assert Archive(tmp_path / "scratch").versions.path == tmp_path / "scratch" / "versions.toml"
        assert Archive(tmp_path / "archive").versions.path == tmp_path / "archive" / "versions.toml"


def test_an_event_key_no_edition_files_is_listed_with_its_patch_notes(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    for name, key in (("old", "Filed"), ("new", "Unheard")):
        (tmp_path / name).mkdir()
        (tmp_path / name / event_shop.FILE).write_text(json.dumps({"event": key, "name": "Wheel"}), encoding="utf-8")
    (tmp_path / "new" / "new-patch-notes.md").write_text("Fixed a bug\nThe Unheard Event is here\n", encoding="utf-8")
    archive = SimpleNamespace(root=tmp_path, in_build_order=lambda: [
        SimpleNamespace(label="old", directory="old"), SimpleNamespace(label="new", directory="new")])
    monkeypatch.setattr("idleonwikibot.repos._core.overrides.load", lambda name: {"edition": [{"key": "Filed"}]})
    found = event_shop.unfiled(archive)  # type: ignore[arg-type]
    assert [(one.key, one.first, one.notes) for one in found] == [("Unheard", "new", ("The Unheard Event is here",))]


def test_a_scoped_code_digest_covers_only_its_scope() -> None:
    assert code_digest(only=("core/store/steps.py",)) != code_digest()
    assert code_digest(only=("core/store/steps.py",)) == code_digest(only=("core/store/steps.py",))
    assert code_digest(only=(".",)) != code_digest()
