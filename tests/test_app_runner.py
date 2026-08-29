"""Building an argv from a form, guarding the run, and streaming the output.

Two things here are load-bearing beyond the usual. The command line the page
shows must be the command line that ran, or the app is a second implementation
nobody is testing; and the output must arrive while the command is still going,
or a ten-minute `update` cannot be told from a hang.
"""

from __future__ import annotations

import json
import sys
import time
from pathlib import Path

import pytest

from idleonwikibot.core.app import commands, runner


def _spec(name: str) -> commands.CommandSpec:
    return commands.find(name)


def test_the_command_line_shown_is_the_command_line_that_runs() -> None:
    # Written out rather than derived, because deriving it with `display` would
    # be checking the function against itself.
    argv = runner.argv_for(_spec("changelog"), {"old": "1.19", "new": "1.20"})
    assert argv[1:] == ["-m", "idleonwikibot", "changelog", "1.19", "1.20"]
    assert runner.display(argv) == "python -m idleonwikibot changelog 1.19 1.20"
    assert argv[0] == sys.executable  # the same virtualenv the server runs in


def test_positionals_go_before_options_so_a_bare_flag_cannot_swallow_one() -> None:
    # `logic --markdown` takes an optional value. Emitting the positional last
    # would produce `--markdown ArbitraryCode`, which writes markdown to a
    # directory named after the function and reports success.
    argv = runner.argv_for(
        _spec("logic"),
        {"version": "1.19", "function": "ArbitraryCode", "markdown__mode": "bare"},
    )
    assert runner.display(argv) == (
        "python -m idleonwikibot logic ArbitraryCode --version 1.19 --markdown"
    )


def test_the_three_states_of_an_optional_value_stay_distinct() -> None:
    base = {"version": "1.19"}
    omitted = runner.argv_for(_spec("logic"), {**base, "markdown__mode": "omit"})
    bare = runner.argv_for(_spec("logic"), {**base, "markdown__mode": "bare"})
    valued = runner.argv_for(
        _spec("logic"), {**base, "markdown__mode": "value", "markdown": "out"}
    )
    assert "--markdown" not in omitted
    assert bare[-1] == "--markdown"
    assert valued[-2:] == ["--markdown", "out"]


def test_an_optional_value_set_to_take_a_value_with_none_given_is_refused() -> None:
    with pytest.raises(runner.ArgumentError) as caught:
        runner.argv_for(
            _spec("logic"), {"version": "1.19", "markdown__mode": "value"}
        )
    assert "on its own" in str(caught.value)


def test_a_gap_in_the_positionals_is_refused_rather_than_closed() -> None:
    # argparse fills positionals left to right, so `new` with `old` empty would
    # silently become `changelog 1.20` -- a different comparison that runs and
    # reports success.
    with pytest.raises(runner.ArgumentError) as caught:
        runner.argv_for(_spec("changelog"), {"old": "", "new": "1.20"})
    assert "left to right" in str(caught.value)


def test_a_positional_that_would_read_as_an_option_is_refused() -> None:
    with pytest.raises(runner.ArgumentError):
        runner.argv_for(_spec("changelog"), {"old": "--force", "new": "1.20"})


def test_a_field_the_command_does_not_have_is_refused_rather_than_dropped() -> None:
    with pytest.raises(runner.ArgumentError) as caught:
        runner.argv_for(_spec("archive list"), {"invented": "x"})
    assert "invented" in str(caught.value)


def test_a_missing_required_argument_is_refused() -> None:
    # `update` has no required argument any more -- `--label` is retired and
    # `--version` is an override (decision 174) -- so the command checked here
    # changed. `validate --reference` is now the shortest genuinely required
    # argument in the tree, and the behaviour under test is unchanged: a field
    # the command must have and the form did not send is refused, not dropped.
    with pytest.raises(runner.ArgumentError) as caught:
        runner.argv_for(_spec("validate"), {})
    assert "--reference" in str(caught.value)


def test_update_asks_for_nothing_at_all() -> None:
    # The other half of the same change, pinned so it cannot quietly regress
    # into requiring a name again. Bare `update` is the patch-day command.
    # The interpreter is this one, whatever it is called, so only the tail is
    # asserted -- the claim is about the arguments, not about the executable.
    assert runner.argv_for(_spec("update"), {})[1:] == ["-m", "idleonwikibot", "update"]


def test_a_reads_command_needs_no_confirmation() -> None:
    assert runner.confirmation_phrase(_spec("archive list"), {}) is None
    runner.check_confirmation(_spec("archive list"), {})


def test_an_archive_command_needs_its_own_label_typed_back() -> None:
    # The capture's label, not an OK button: typing `1.21` is an act about this
    # capture, where clicking OK is an act about nothing.
    # `--label` is retired; the field that names the capture is `version`
    # (decision 172). What is being pinned is unchanged: the capture's own name
    # typed back, not an OK button.
    values = {"version": "1.21"}
    assert runner.confirmation_phrase(_spec("update"), values) == "1.21"
    with pytest.raises(runner.ConfirmationError):
        runner.check_confirmation(_spec("update"), values)
    with pytest.raises(runner.ConfirmationError):
        runner.check_confirmation(_spec("update"), {**values, "confirm": "yes"})
    runner.check_confirmation(_spec("update"), {**values, "confirm": "1.21"})


def test_archive_capture_asks_for_the_name_it_will_file_under() -> None:
    # `archive capture` carries two names now -- `--version` is what the capture
    # is called and `--from` is which extracted directory to file -- so the one
    # typed back is the first, which is the one that reaches `archive/`.
    spec = _spec("archive capture")
    assert runner.confirmation_phrase(spec, {"version": "1.20"}) == "1.20"
    assert (
        runner.confirmation_phrase(spec, {"version": "1.20", "source_version": "abc"})
        == "1.20"
    )
    # With no name at all, the label is derived at run time and cannot be shown
    # here, so it falls through to the command's own name rather than to a blank
    # box that would confirm nothing.
    assert runner.confirmation_phrase(spec, {"source_version": "abc"}) == "archive capture"


def test_force_pulls_a_run_up_to_typed_confirmation() -> None:
    # `--force` is never a box ticked in passing. It is the difference between
    # rebuilding a capture and overwriting one.
    spec = _spec("update")
    unforced = {"version": "1.21", "confirm": "1.21"}
    runner.check_confirmation(spec, unforced)
    with pytest.raises(runner.ConfirmationError):
        runner.check_confirmation(_spec("update"), {"version": "1.21", "force": "on"})


def test_a_second_run_is_refused_while_one_is_in_flight() -> None:
    # Two concurrent runs would interleave writes into the archive. The refusal
    # names what is already going, because "busy" is not something an operator
    # can act on.
    with (
        runner.claim("python -m idleonwikibot update --version 1.21"),
        pytest.raises(runner.BusyError) as caught,
        runner.claim("python -m idleonwikibot export --version 1.20"),
    ):
        pass
    assert "update --version 1.21" in str(caught.value)
    assert runner.current() is None  # the slot is free again


def test_the_slot_is_released_even_when_the_run_raises() -> None:
    with pytest.raises(ZeroDivisionError), runner.claim(
        "python -m idleonwikibot game"
    ):
        raise ZeroDivisionError
    assert runner.current() is None


def test_output_arrives_while_the_command_is_still_running(tmp_path: Path) -> None:
    # The reason chunked encoding is here at all. `update` takes minutes, and a
    # page that shows nothing until the process exits cannot be told from one
    # that has hung -- so this asserts on *when* each line arrives, not just that
    # both did.
    script = "import time\nprint('first')\ntime.sleep(1.5)\nprint('second')\n"
    seen: list[tuple[str, float]] = []
    start = time.monotonic()
    for line in runner.execute(
        [sys.executable, "-c", script], log_path=tmp_path / "runs.jsonl"
    ):
        seen.append((line, time.monotonic() - start))

    at = dict(seen)
    assert at["first"] < 1.0, "the first line waited for the process to finish"
    assert at["second"] >= 1.4


def test_the_child_is_unbuffered_without_it_showing_in_the_command_line(
    tmp_path: Path,
) -> None:
    # PYTHONUNBUFFERED goes in the environment rather than `-u` in the argv, so
    # what is shown stays what a person would type. If it were a flag it would
    # appear here.
    lines = list(
        runner.execute(
            [sys.executable, "-c", "print('hi')"], log_path=tmp_path / "runs.jsonl"
        )
    )
    assert lines[0].startswith("$ python -c ")
    assert " -u " not in lines[0]


def test_every_run_is_recorded(tmp_path: Path) -> None:
    log = tmp_path / "runs.jsonl"
    list(runner.execute([sys.executable, "-c", "raise SystemExit(3)"], log_path=log))
    list(runner.execute([sys.executable, "-c", "pass"], log_path=log))

    entries = [json.loads(line) for line in log.read_text(encoding="utf-8").splitlines()]
    assert [entry["exit_code"] for entry in entries] == [3, 0]
    assert all(entry["command"].startswith("python -c") for entry in entries)

    newest_first = runner.recent_runs(log_path=log)
    assert [entry["exit_code"] for entry in newest_first] == [0, 3]


def test_a_failing_command_reports_its_exit_code_rather_than_raising(
    tmp_path: Path,
) -> None:
    lines = list(
        runner.execute(
            [sys.executable, "-c", "raise SystemExit(2)"], log_path=tmp_path / "r.jsonl"
        )
    )
    assert lines[-1].startswith("[exit 2,")


def test_recent_runs_of_an_absent_log_is_no_runs(tmp_path: Path) -> None:
    assert runner.recent_runs(log_path=tmp_path / "never-written.jsonl") == []
