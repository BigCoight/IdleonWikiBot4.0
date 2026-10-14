"""Building an argv from a form, and refusing what may not run.

The command line the page shows must be the command line that runs, or the app
is a second implementation nobody is testing. Running it is the job runner's,
and is tested in `test_app_jobs.py`.
"""

from __future__ import annotations

import sys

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
    # `--version` is an override -- so the command checked here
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
    #. What is being pinned is unchanged: the capture's own name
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
