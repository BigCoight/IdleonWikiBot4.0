"""The two command pages, held to the parser they describe.

`docs/commands.md` is generated from the parser and `docs/guide.md` is written by
hand. Both go stale the same way -- a command is added and nobody touches the
page -- so both are checked against the one list that cannot drift: every command
the parser builds.
"""

from __future__ import annotations

import re

from idleonwikibot.core.app.commands import every_command
from idleonwikibot.core.cli.commands import PAGE, render
from idleonwikibot.paths import DOCS_ROOT

GUIDE = DOCS_ROOT / "guide.md"


def test_the_commands_page_is_what_the_parser_renders() -> None:
    # A command added to `cli/` reaches the page only when somebody runs the
    # generator. Without this the page falls one command further behind with
    # every task that adds one, and whichever task finally regenerates it folds
    # all of theirs into its own change.
    written = PAGE.read_text(encoding="utf-8")
    assert written == render(), (
        f"{PAGE.name} is not what the parser renders. Regenerate it:\n"
        "    python -m idleonwikibot commands --write"
    )


def test_every_command_has_an_entry_in_the_commands_page() -> None:
    # The comparison above passes vacuously if the renderer itself drops a
    # command. Every command is named on the page, as a heading or, for the
    # ones the app does not offer, in the list that says why.
    written = PAGE.read_text(encoding="utf-8")
    missing = [spec.name for spec in every_command() if f"`{spec.name}`" not in written]
    assert not missing, f"{PAGE.name} has no entry for {missing}"


def test_every_command_has_an_entry_in_the_guide() -> None:
    # The guide is the page that says when to reach for a command, which the
    # generated page cannot. A command with no heading in it is one a user has
    # to discover by reading `--help`.
    headings = set(re.findall(r"^### `([^`]+)`", GUIDE.read_text(encoding="utf-8"), re.M))
    missing = [spec.name for spec in every_command() if spec.name not in headings]
    assert not missing, f"{GUIDE.name} has no `### `<command>`` heading for {missing}"


def test_the_guide_names_no_command_that_does_not_exist() -> None:
    # A command renamed or removed leaves its entry behind, still telling a user
    # to type it.
    known = {spec.name for spec in every_command()}
    headings = set(re.findall(r"^### `([^`]+)`", GUIDE.read_text(encoding="utf-8"), re.M))
    assert headings <= known, f"{GUIDE.name} describes {sorted(headings - known)}"


def test_every_invocation_the_guide_shows_is_one_the_parser_accepts() -> None:
    # A guide is copied from. An example with a flag that was renamed or a
    # positional that became an option fails the first time somebody pastes it,
    # which is exactly when nobody is reading the source to find out why.
    import contextlib
    import io
    import shlex

    from idleonwikibot.core.cli import build_parser

    parser = build_parser()
    shown = re.findall(
        r"```bash\n(python -m idleonwikibot [^\n]+)\n```", GUIDE.read_text(encoding="utf-8")
    )
    assert shown
    refused = []
    for line in shown:
        try:
            with contextlib.redirect_stderr(io.StringIO()):
                parser.parse_args(shlex.split(line)[3:])
        except SystemExit:
            refused.append(line)
    assert not refused, f"the parser refuses: {refused}"
