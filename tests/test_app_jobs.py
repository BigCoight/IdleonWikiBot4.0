"""The job runner: one at a time, live output and progress, cancel, and a log.

The child processes here are tiny Python scripts run with this interpreter, so
the runner is exercised on real subprocesses without the pipeline's cost.
"""

from __future__ import annotations

import json
import sys
import time
from pathlib import Path

import pytest

from idleonwikibot.core.app import child, jobs
from idleonwikibot.core.app.jobs import Jobs, Status
from idleonwikibot.core.cli.progress import JOB_ENV, MARKER

#: How long a test waits for a job to reach a state before failing.
PATIENCE = 30.0


def _jobs(tmp_path: Path) -> Jobs:
    return Jobs(tmp_path / "jobs", tmp_path / "runs.jsonl", cwd=tmp_path)


def _python(code: str) -> list[str]:
    return [sys.executable, "-c", code]


def _wait(job: jobs.Job, *states: Status) -> None:
    deadline = time.monotonic() + PATIENCE
    while job.status not in states:
        assert time.monotonic() < deadline, f"{job.title} stayed {job.status}"
        time.sleep(0.02)


def test_output_arrives_while_the_command_is_still_running(tmp_path: Path) -> None:
    # Without this a ten-minute `update` cannot be told from a hang: the page
    # would show nothing until the end.
    held = _jobs(tmp_path)
    gate = tmp_path / "go"
    job = held.submit(
        "slow",
        _python(
            "import pathlib, time\n"
            "print('first', flush=True)\n"
            f"while not pathlib.Path({str(gate)!r}).exists(): time.sleep(0.02)\n"
            "print('second')"
        ),
        "python slow",
    )
    update = held.follow(job.id, 0, -1, PATIENCE)
    deadline = time.monotonic() + PATIENCE
    while "first" not in update.lines:
        assert time.monotonic() < deadline
        update = held.follow(job.id, 0, update.version, 1.0)
    assert job.status is Status.RUNNING
    gate.write_text("", encoding="utf-8")
    _wait(job, Status.DONE)
    assert held.follow(job.id, 0, -1, 0).lines[-2] == "second"


def test_the_first_line_is_the_command_line_and_the_last_its_ending(tmp_path: Path) -> None:
    held = _jobs(tmp_path)
    job = held.submit("game", _python("print('hello')"), "python -m idleonwikibot game")
    _wait(job, Status.DONE)
    lines = held.follow(job.id, 0, -1, 0).lines
    assert lines[0] == "$ python -m idleonwikibot game"
    assert lines[-1].startswith("[exit 0, ") and lines[-1].endswith("done]")


def test_the_child_is_told_it_is_a_job_and_runs_unbuffered(tmp_path: Path) -> None:
    held = _jobs(tmp_path)
    job = held.submit(
        "env",
        _python(f"import os; print(os.environ.get({JOB_ENV!r}), os.environ.get('PYTHONUNBUFFERED'))"),
        "python env",
    )
    _wait(job, Status.DONE)
    assert "1 1" in held.follow(job.id, 0, -1, 0).lines
    # The environment, not the argv: the command line stays what a person types.
    assert "-u" not in job.argv


def test_progress_lines_drive_the_bar_and_stay_out_of_the_log(tmp_path: Path) -> None:
    held = _jobs(tmp_path)
    reported = {"stage": "exporting", "n": 3, "of": 10, "done": 61, "total": 150,
                "unit": "repositories", "now": "ItemDetailRepo"}
    job = held.submit(
        "export",
        _python(f"print('before'); print({MARKER + json.dumps(reported)!r}); print('after')"),
        "python export",
    )
    _wait(job, Status.DONE)
    assert job.progress == reported
    log = job.log_path.read_text(encoding="utf-8")
    assert MARKER not in log
    assert "before" in log and "after" in log


def test_every_job_is_recorded_with_its_log_and_how_it_ended(tmp_path: Path) -> None:
    held = _jobs(tmp_path)
    failed = held.submit("fails", _python("raise SystemExit(3)"), "python fails")
    passed = held.submit("passes", _python("pass"), "python passes")
    _wait(passed, Status.DONE)
    assert failed.status is Status.FAILED and failed.exit_code == 3
    newest_first = held.recent_runs()
    assert [run["status"] for run in newest_first] == ["done", "failed"]
    assert newest_first[1]["exit_code"] == 3
    assert (tmp_path / "jobs" / newest_first[1]["log"]).is_file()


def test_jobs_run_one_at_a_time_in_the_order_asked(tmp_path: Path) -> None:
    # Two runs writing the same files conflict; a second waits its turn.
    held = _jobs(tmp_path)
    gate = tmp_path / "go"
    first = held.submit(
        "first",
        _python(f"import pathlib, time\nwhile not pathlib.Path({str(gate)!r}).exists(): time.sleep(0.02)"),
        "python first",
    )
    second = held.submit("second", _python("pass"), "python second")
    _wait(first, Status.RUNNING)
    assert second.status is Status.QUEUED
    assert held.waiting() == [second]
    gate.write_text("", encoding="utf-8")
    _wait(second, Status.DONE)
    assert first.ended is not None and second.started is not None
    assert first.ended <= second.started


def test_update_is_refused_rather_than_queued(tmp_path: Path) -> None:
    # A queued `update` starting later could read a Steam install that changed
    # under it; one that starts when asked reads what the person was looking at.
    held = _jobs(tmp_path)
    gate = tmp_path / "go"
    blocker = held.submit(
        "export",
        _python(f"import pathlib, time\nwhile not pathlib.Path({str(gate)!r}).exists(): time.sleep(0.02)"),
        "python -m idleonwikibot export",
    )
    with pytest.raises(jobs.Refused) as refused:
        held.submit("update", _python("pass"), "python -m idleonwikibot update")
    assert "python -m idleonwikibot export" in str(refused.value)
    gate.write_text("", encoding="utf-8")
    _wait(blocker, Status.DONE)
    _wait(held.submit("update", _python("pass"), "python -m idleonwikibot update"), Status.DONE)


def test_other_jobs_queue_behind_an_update(tmp_path: Path) -> None:
    held = _jobs(tmp_path)
    gate = tmp_path / "go"
    update = held.submit(
        "update",
        _python(f"import pathlib, time\nwhile not pathlib.Path({str(gate)!r}).exists(): time.sleep(0.02)"),
        "python -m idleonwikibot update",
    )
    behind = held.submit("export", _python("pass"), "python -m idleonwikibot export")
    assert behind.status is Status.QUEUED
    gate.write_text("", encoding="utf-8")
    _wait(behind, Status.DONE)
    assert update.status is Status.DONE


def test_cancel_stops_the_whole_process_tree(tmp_path: Path) -> None:
    # `facts-history` reads in a pool of worker processes: killing only the
    # parent would leave them reading. The grandchild here writes a file a
    # second after it starts; cancelled, it never does.
    held = _jobs(tmp_path)
    late = tmp_path / "late"
    grandchild = f"import time, pathlib; time.sleep(3); pathlib.Path({str(late)!r}).write_text('x')"
    job = held.submit(
        "tree",
        _python(
            "import subprocess, sys, time\n"
            f"subprocess.Popen([sys.executable, '-c', {grandchild!r}])\n"
            "print('started', flush=True)\n"
            "time.sleep(60)"
        ),
        "python tree",
    )
    deadline = time.monotonic() + PATIENCE
    while "started" not in held.follow(job.id, 0, -1, 0).lines:
        assert time.monotonic() < deadline
        time.sleep(0.02)
    held.cancel(job.id)
    _wait(job, Status.CANCELLED)
    time.sleep(4)
    assert not late.exists(), "the grandchild outlived the cancel"
    assert held.recent_runs()[0]["status"] == "cancelled"


def test_a_waiting_job_is_cancelled_without_running(tmp_path: Path) -> None:
    held = _jobs(tmp_path)
    gate = tmp_path / "go"
    first = held.submit(
        "first",
        _python(f"import pathlib, time\nwhile not pathlib.Path({str(gate)!r}).exists(): time.sleep(0.02)"),
        "python first",
    )
    second = held.submit("second", _python("print('ran')"), "python second")
    held.cancel(second.id)
    assert second.status is Status.CANCELLED
    gate.write_text("", encoding="utf-8")
    _wait(first, Status.DONE)
    assert second.started is None


def test_only_the_newest_logs_are_kept(tmp_path: Path) -> None:
    root = tmp_path / "jobs"
    root.mkdir()
    for n in range(5):
        (root / f"2026101{n}-120000-update.log").write_text("", encoding="utf-8")
    child.prune(root, 2)
    assert sorted(one.name for one in root.iterdir()) == [
        "20261013-120000-update.log", "20261014-120000-update.log",
    ]


def test_a_log_is_read_by_name_and_never_by_path(tmp_path: Path) -> None:
    (tmp_path / "20261014-120000-update.log").write_text("hello", encoding="utf-8")
    assert child.read_log(tmp_path, "20261014-120000-update.log") == "hello"
    with pytest.raises(KeyError):
        child.read_log(tmp_path, "../secrets.log")
    with pytest.raises(KeyError):
        child.read_log(tmp_path, "20261014-120001-update.log")


def test_recent_runs_of_an_absent_log_is_no_runs(tmp_path: Path) -> None:
    assert _jobs(tmp_path).recent_runs() == []
