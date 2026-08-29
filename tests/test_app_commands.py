"""The generated command surface: what the app offers and how it reads the parser.

The whole point of generating these forms is that nothing has to be remembered
when a command is added. That claim is only worth anything if it is tested, so
the central test here invents a command, registers it the way `cli/` does, and
asserts a form appears -- rather than asserting against a list of names, which is
the hand-maintained thing this module exists to replace.

`tests/test_cli.py` shows why that matters: its `COMMANDS` tuple was typed out by
hand and has been missing `sprites` since it landed.
"""

from __future__ import annotations

import argparse
from typing import Any

import pytest

from idleonwikibot.core import cli
from idleonwikibot.core.app import commands


class _InventedCommand:
    """A command module, exactly as `cli/` writes one (decision 104)."""

    @staticmethod
    def add_parser(subcommands: argparse._SubParsersAction[Any]) -> None:
        invented = subcommands.add_parser("invented", help="Something new.")
        invented.add_argument("subject", help="What to invent.")
        invented.add_argument("--twice", action="store_true", help="Do it twice.")
        invented.set_defaults(handler=lambda args: 0)


@pytest.fixture
def with_invented_command(monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.setattr(
        cli, "COMMAND_MODULES", (*cli.COMMAND_MODULES, _InventedCommand)
    )


def test_every_parser_leaf_becomes_a_command() -> None:
    # Counted off the parser rather than written out. A literal here would be the
    # same hand-maintained list the forms exist to avoid, and would go stale the
    # same way.
    from idleonwikibot.core.cli import build_parser

    leaves = list(commands._walk(build_parser(), ()))
    assert len(commands.every_command()) == len(leaves)
    assert {spec.name for spec in commands.every_command()} == {
        " ".join(path) for path, _ in leaves
    }


def test_a_command_added_to_the_cli_appears_with_no_other_change(
    with_invented_command: None,
) -> None:
    # This is the property the whole module is for: registering a command in
    # `cli/` is the only step. If this ever needs a second edit to pass, the
    # forms have started being a second declaration.
    offered = {spec.name: spec for spec in commands.offered_commands()}
    assert "invented" in offered

    spec = offered["invented"]
    assert [arg.dest for arg in spec.args] == ["subject", "twice"]
    assert spec.args[0].kind is commands.Kind.VALUE
    assert spec.args[1].kind is commands.Kind.FLAG


def test_a_new_command_carries_the_help_the_terminal_prints(
    with_invented_command: None,
) -> None:
    spec = commands.find("invented")
    assert [arg.help for arg in spec.args] == ["What to invent.", "Do it twice."]


def test_an_unclassified_command_is_treated_as_destructive(
    with_invented_command: None,
) -> None:
    # A command nobody has classified appears -- that is the point -- but it must
    # not appear as harmless. A new `forget` arriving as a one-click button is
    # the failure this guards, and it costs one round of typed confirmation.
    spec = commands.find("invented")
    assert spec.unclassified
    assert spec.tier is commands.Tier.WRITES_ARCHIVE


def test_the_withheld_commands_are_not_offered() -> None:
    offered = {spec.name for spec in commands.offered_commands()}
    assert "archive forget" not in offered  # archive/ has no second copy
    assert "release" not in offered  # commits to git on main
    assert "app" not in offered  # it is this server
    assert offered < {spec.name for spec in commands.every_command()}


def test_a_withheld_command_reports_why_rather_than_reading_as_a_typo() -> None:
    with pytest.raises(KeyError) as caught:
        commands.find("archive forget")
    assert "no second copy" in str(caught.value)

    with pytest.raises(KeyError) as unknown:
        commands.find("nonsense")
    assert "no such command" in str(unknown.value)


def test_every_offered_command_is_listed_under_exactly_one_group() -> None:
    grouped = [spec.name for _, specs in commands.by_group() for spec in specs]
    assert sorted(grouped) == sorted(spec.name for spec in commands.offered_commands())
    assert len(grouped) == len(set(grouped))


def test_an_optional_valued_flag_is_a_three_state_field() -> None:
    # `logic --markdown` means three different things: absent, bare, and with a
    # path. A text box has two states and cannot say which an empty string is,
    # so this must not collapse to VALUE.
    markdown = next(
        arg for arg in commands.find("logic").args if arg.dest == "markdown"
    )
    assert markdown.kind is commands.Kind.OPTIONAL_VALUE
    assert markdown.default is None  # SUPPRESS is not a default worth showing


def test_a_positional_that_may_be_omitted_is_not_three_state() -> None:
    # `changelog [old] [new]` are nargs="?" too, but a positional cannot be
    # passed bare -- leaving it out is the only other state, which is an empty box.
    old = next(arg for arg in commands.find("changelog").args if arg.dest == "old")
    assert old.kind is commands.Kind.VALUE
    assert old.positional


def test_a_path_default_is_shown_rather_than_hidden() -> None:
    root = next(
        arg for arg in commands.find("sections").args if arg.dest == "sections_root"
    )
    assert root.value_type == "path"
    assert root.default is not None and "sections" in root.default


def test_an_action_with_no_form_field_raises_rather_than_being_dropped() -> None:
    # A dropped argument is one the operator cannot pass and cannot see is
    # missing. The tree holds exactly two action classes today; a third is
    # something nobody has looked at, not something to guess about.
    parser = argparse.ArgumentParser()
    parser.add_argument("--verbose", action="count")
    counting = parser._actions[-1]
    with pytest.raises(commands.UnsupportedAction):
        commands._kind(counting)
