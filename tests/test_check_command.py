"""The ``check`` command's command lines stay under the platform's limit."""

from __future__ import annotations

from idleonwikibot.core.cli.check import COMMAND_PATHS, chunks


def test_paths_are_split_into_runs_under_the_limit_in_order() -> None:
    paths = [f"idleonwikibot/area/module_{one}.py" for one in range(2000)]
    runs = chunks(paths)
    assert len(runs) > 1
    assert [one for run in runs for one in run] == paths
    assert all(sum(len(one) + 1 for one in run) <= COMMAND_PATHS for run in runs)


def test_a_few_paths_are_one_run() -> None:
    assert chunks(["a.py", "b.py"]) == [["a.py", "b.py"]]
