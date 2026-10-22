"""The progress hook: what a terminal reads, and what the app reads.

A person at a terminal reads the text a command prints; the app reads one
machine line per report, printed only when the command runs as a job. The two
are tested apart, because the app never parses the human text: rewording a
stage must not be able to stop the page's bar.
"""

from __future__ import annotations

import ast
import io
import json
from collections.abc import Iterator
from contextlib import redirect_stdout
from pathlib import Path

import pytest

from idleonwikibot.core.cli import progress
from idleonwikibot.core.store import update


@pytest.fixture(autouse=True)
def fresh() -> Iterator[None]:
    progress.reset()
    yield
    progress.reset()


@pytest.fixture
def in_a_job(monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.setenv(progress.JOB_ENV, "1")


def _printed(action: object) -> list[str]:
    captured = io.StringIO()
    with redirect_stdout(captured):
        assert callable(action)
        action()
    return captured.getvalue().splitlines()


def _machine(lines: list[str]) -> list[dict[str, object]]:
    return [json.loads(line[len(progress.MARKER):]) for line in lines if line.startswith(progress.MARKER)]


def _count_to(count: progress.Counter, total: int, name: str) -> None:
    for n in range(1, total + 1):
        count(n, total, f"{name}{n}" if name else "")


def test_a_terminal_reads_what_it_always_read(monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.delenv(progress.JOB_ENV, raising=False)
    progress.stages("extracting", "exporting")
    lines = _printed(lambda: progress.stage("exporting"))
    assert lines == ["  exporting ..."]


def test_a_job_also_gets_the_stage_as_a_number_of_the_declared_ones(in_a_job: None) -> None:
    progress.stages("naming the build", "extracting", "exporting")
    lines = _printed(lambda: progress.stage("exporting"))
    assert lines[0] == "  exporting ..."
    assert _machine(lines) == [{
        "stage": "exporting", "n": 3, "of": 3,
        "done": None, "total": None, "unit": None, "now": "",
    }]


def test_a_message_never_shows_as_the_stage(in_a_job: None) -> None:
    # `update` hands one callback both its stage names and its messages. A
    # message read as a stage would tell the page the run is on a step it is
    # not on.
    progress.stages("extracting", "exporting")
    progress.stage("extracting")
    lines = _printed(lambda: progress.stage(
        "no packed asset blob (missing); assets will not be hashed"))
    assert lines == ["  no packed asset blob (missing); assets will not be hashed"]
    assert _machine(lines) == []


def test_a_count_carries_its_total_from_the_first_call(in_a_job: None) -> None:
    progress.stages("exporting")
    progress.stage("exporting")
    count = progress.counter("repositories")
    lines = _printed(lambda: _count_to(count, 150, "Repo"))
    reported = _machine(lines)
    assert reported[-1] == {
        "stage": "exporting", "n": 1, "of": 1,
        "done": 150, "total": 150, "unit": "repositories", "now": "Repo150",
    }
    # Throttled, but never so far that the last one is lost: a bar stopping one
    # short of its total reads like a hang.
    assert len(reported) < 150


def test_the_terminal_bar_prints_about_a_twentieth_at_a_time_when_piped(
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    monkeypatch.delenv(progress.JOB_ENV, raising=False)
    count = progress.counter("repositories")
    count.bar.live = False
    lines = _printed(lambda: _count_to(count, 150, ""))
    # Every 150 // 20 = 7th of them, and the first: 23 lines, not 150.
    assert len(lines) == 150 // (150 // progress.STEPS) + 2
    assert lines[-1].strip().startswith("[" + "#" * progress.WIDTH + "]")
    assert lines[-1].strip().endswith("150/150 repositories")


def _reported_literals(path: Path) -> set[str]:
    """Every string literal a module passes to a callable named ``progress``."""
    tree = ast.parse(path.read_text(encoding="utf-8"))
    return {
        node.args[0].value
        for node in ast.walk(tree)
        if isinstance(node, ast.Call)
        and isinstance(node.func, ast.Name) and node.func.id == "progress"
        and node.args and isinstance(node.args[0], ast.Constant)
        and isinstance(node.args[0].value, str)
    }


def test_every_declared_update_stage_is_one_the_pipeline_reports() -> None:
    # A stage renamed in the pipeline and not in `STAGES` would print as a
    # message and the bar would skip it without a word. The steps report
    # their own names as they start.
    reported = _reported_literals(Path(update.__file__)) | set(update.STEPS)
    assert set(update.STAGES) <= reported, set(update.STAGES) - reported
