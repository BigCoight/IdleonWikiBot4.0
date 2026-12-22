"""Steps of an update run side by side end as they do one after another, each with a log of its own."""

from __future__ import annotations

import time
from functools import partial
from pathlib import Path

import pytest

from idleonwikibot.core.extract import workers
from idleonwikibot.core.store.steps import LOGS, Done, Outcome, Step, run_steps

#: Long enough that a step which did not wait would start before the one it reads ends.
_WORK = 0.3
#: Seconds a step waits for the one that must be running beside it.
_MEET = 60


def _write(path: Path, needs: list[Path], fail: bool = False, beside: tuple[Path, ...] = ()) -> str:
    """A step's work: says who it is, checks what it reads is whole, and writes when it ran."""
    print(f"said by {path.name}")
    assert [one for one in needs if not (one / "ended").is_file()] == [], f"{path.name} started early"
    path.mkdir(parents=True)
    (path / "began").write_text(str(time.time()), encoding="utf-8")
    until = time.monotonic() + _MEET
    while waiting := [one.name for one in beside if not (one / "began").is_file()]:
        assert time.monotonic() < until, f"{waiting} did not run beside {path.name}"
        time.sleep(0.01)
    time.sleep(_WORK)
    if fail:
        raise ValueError("no")
    (path / "ended").write_text(str(time.time()), encoding="utf-8")
    return path.name


def _step(folder: Path, name: str, reads: tuple[str, ...] = (), apart: bool = True, fail: bool = False,
          after: tuple[str, ...] = (), beside: tuple[str, ...] = ()) -> Step:
    needs: list[Path] = [folder / one for one in (*reads, *after)]
    others: tuple[Path, ...] = tuple([folder / one for one in beside])
    work = partial(_write, folder / name, needs, fail, others)
    return Step(name, work, reads=reads, after=after, outputs=(folder / name,), apart=work if apart else None)


def _outcomes(done: list[Done]) -> dict[str, Outcome]:
    return {one.name: one.outcome for one in done}


def _moment(folder: Path, name: str, which: str) -> float:
    return float((folder / name / which).read_text(encoding="utf-8"))


def test_steps_that_read_nothing_of_each_other_run_at_once_and_the_rest_wait(tmp_path: Path) -> None:
    steps = [_step(tmp_path, "a", apart=False), _step(tmp_path, "b", ("a",), beside=("c",)),
             _step(tmp_path, "c", ("a",), beside=("b",)), _step(tmp_path, "d", ("b", "c"), apart=False)]
    done = run_steps(steps, tmp_path, side_by_side=True)
    assert [one.name for one in done] == ["a", "b", "c", "d"]
    assert set(_outcomes(done).values()) == {Outcome.DONE}, done


def test_a_step_let_go_first_is_waited_for_and_not_read(tmp_path: Path) -> None:
    steps = [_step(tmp_path, "a"), _step(tmp_path, "b", after=("a",))]
    assert set(_outcomes(run_steps(steps, tmp_path, side_by_side=True)).values()) == {Outcome.DONE}
    again = run_steps(steps, tmp_path, redo=("a",), side_by_side=True)
    assert _outcomes(again) == {"a": Outcome.DONE, "b": Outcome.KEPT}


def test_each_step_has_its_own_log(tmp_path: Path, capsys: pytest.CaptureFixture[str]) -> None:
    run_steps([_step(tmp_path, "a", apart=False), _step(tmp_path, "b")], tmp_path, side_by_side=True)
    for name in ("a", "b"):
        assert (tmp_path / LOGS / f"{name}.log").read_text(encoding="utf-8").strip() == f"said by {name}"
    assert "said by" not in capsys.readouterr().out


@pytest.mark.parametrize("apart", [True, False])
def test_a_failed_step_keeps_its_last_output_and_stops_only_what_reads_it(tmp_path: Path, apart: bool) -> None:
    def steps(fail: bool) -> list[Step]:
        return [_step(tmp_path, "a", apart=apart, fail=fail), _step(tmp_path, "b", ("a",)), _step(tmp_path, "c")]

    run_steps(steps(False), tmp_path, side_by_side=True)
    before = _moment(tmp_path, "a", "ended")
    done = run_steps(steps(True), tmp_path, redo=("a", "c"), side_by_side=True)
    assert _outcomes(done) == {"a": Outcome.FAILED, "b": Outcome.SKIPPED, "c": Outcome.DONE}
    assert _moment(tmp_path, "a", "ended") == before
    assert not (tmp_path / "a.previous").exists()


def test_each_way_of_running_keeps_what_the_other_finished(tmp_path: Path) -> None:
    for folder, beside in ((tmp_path / "turn", False), (tmp_path / "beside", True)):
        folder.mkdir()
        steps = [_step(folder, "a"), _step(folder, "b", ("a",)), _step(folder, "c", ("a",))]
        run_steps(steps, folder, side_by_side=beside)
        assert {one.outcome for one in run_steps(steps, folder, side_by_side=not beside)} == {Outcome.KEPT}


def test_workers_of_a_step_beside_others_take_their_part_of_the_machine(monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.setattr("os.cpu_count", lambda: 13)
    monkeypatch.setattr(workers, "free_memory", lambda: 2**60)
    assert workers.worker_count(1, 100) == 12
    monkeypatch.setenv(workers.SHARE, "3")
    assert workers.worker_count(1, 100) == 4
