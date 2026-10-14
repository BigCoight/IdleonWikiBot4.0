"""Build the argv a command form describes, and refuse what it may not run.

The app runs the real command in a real subprocess, as a job (:mod:`app.jobs`).
:func:`argv_for` builds one argv, :func:`display` renders that same argv for the
page, and the job runs it, so the app **provably runs what you would have
typed**: there is no second route into the pipeline for the app to drift down.

A command that writes to ``archive/`` -- the one directory with no second copy
-- runs only once its own label is typed back (:func:`check_confirmation`).
"""

from __future__ import annotations

import shlex
import sys
from collections.abc import Mapping, Sequence

from idleonwikibot.core.app.commands import ArgSpec, CommandSpec, Kind, Tier

#: Form fields that are not arguments: which command to run, and the typed
#: confirmation. Anything else the form sends that is not an argument is an
#: error rather than something to drop.
RESERVED = frozenset({"command", "confirm"})

#: Suffix of the companion field that carries a three-state option's mode.
#: ``markdown__mode`` says which of the three ``markdown`` means.
MODE_SUFFIX = "__mode"

MODE_OMIT = "omit"
MODE_BARE = "bare"
MODE_VALUE = "value"


class ArgumentError(Exception):
    """The form sent something the command cannot be given."""


class ConfirmationError(Exception):
    """A command that writes to the archive was not confirmed by typing."""


def display(argv: Sequence[str]) -> str:
    """The argv as you would type it: ``python -m idleonwikibot update --version 1.21``.

    ``argv[0]`` is this interpreter's full path, which is how the subprocess
    finds the same virtualenv the server runs in and is not what anybody types.
    Everything after it is shown exactly as it is passed.
    """
    return shlex.join(["python", *argv[1:]])


def _flag_value(arg: ArgSpec, values: Mapping[str, str]) -> list[str]:
    """A store_true argument: the flag, or nothing."""
    assert arg.flag is not None  # a positional cannot be a bare flag
    return [arg.flag] if values.get(arg.dest, "").strip() else []


def _optional_value(arg: ArgSpec, values: Mapping[str, str]) -> list[str]:
    """A three-state option, whose mode field says which of the three is meant.

    ``logic --markdown`` is the only one: absent means do not write, bare means
    write to the default directory, and a value means write there. All three are
    different, and a text box cannot say which an empty string is.

    Raises:
        ArgumentError: On an unknown mode, or a mode of ``value`` with nothing
            in the box.
    """
    assert arg.flag is not None
    mode = values.get(arg.dest + MODE_SUFFIX, MODE_OMIT).strip() or MODE_OMIT
    raw = values.get(arg.dest, "").strip()
    if mode == MODE_OMIT:
        return []
    if mode == MODE_BARE:
        return [arg.flag]
    if mode == MODE_VALUE:
        if not raw:
            raise ArgumentError(
                f"{arg.flag} was set to take a value but none was given. Choose "
                f"{MODE_BARE!r} for the flag on its own."
            )
        return [arg.flag, raw]
    raise ArgumentError(f"{arg.flag}: unknown mode {mode!r}")


def _positionals(pairs: Sequence[tuple[ArgSpec, str]], name: str) -> list[str]:
    """Positional values in declaration order, refusing a gap.

    argparse fills positionals left to right, so giving ``new`` while leaving
    ``old`` empty does not mean "the second one" -- it puts the value in the
    first. That reads as a typo and runs as a different command, so it is
    refused rather than reordered.

    Raises:
        ArgumentError: On a missing required positional, on a gap, or on a value
            that would be read as an option.
    """
    ordered: list[str] = []
    empty: str | None = None
    for arg, raw in pairs:
        if not raw:
            if arg.required:
                raise ArgumentError(f"{name}: {arg.dest} is required")
            empty = arg.dest
            continue
        if empty is not None:
            raise ArgumentError(
                f"{name}: {arg.dest} was given but {empty} before it was left "
                f"empty. argparse fills positionals left to right, so this "
                f"would put the value in {empty}."
            )
        if raw.startswith("-"):
            raise ArgumentError(
                f"{name}: {arg.dest} is {raw!r}, which would be read as an "
                f"option rather than a value."
            )
        ordered.append(raw)
    return ordered


def argv_for(spec: CommandSpec, values: Mapping[str, str]) -> list[str]:
    """The full argv for one command, or raise saying what the form got wrong.

    Positionals go before options. That is not cosmetic: ``logic``'s
    ``--markdown`` takes an optional value, so a positional after it would be
    swallowed as that value and the command would run against the wrong
    function.

    Raises:
        ArgumentError: On a field the command does not have, a missing required
            argument, or a positional that cannot be placed.
    """
    known = {arg.dest for arg in spec.args}
    modes = {
        arg.dest + MODE_SUFFIX
        for arg in spec.args
        if arg.kind is Kind.OPTIONAL_VALUE
    }
    unknown = sorted(set(values) - known - modes - RESERVED)
    if unknown:
        raise ArgumentError(
            f"{spec.name} has no argument called {', '.join(unknown)}. The form "
            f"is generated from the parser, so this is a bug rather than a typo."
        )

    positional: list[tuple[ArgSpec, str]] = []
    options: list[str] = []
    for arg in spec.args:
        raw = values.get(arg.dest, "").strip()
        if arg.kind is Kind.FLAG:
            options.extend(_flag_value(arg, values))
        elif arg.kind is Kind.OPTIONAL_VALUE:
            options.extend(_optional_value(arg, values))
        elif arg.positional:
            positional.append((arg, raw))
        elif raw:
            assert arg.flag is not None
            options.extend([arg.flag, raw])
        elif arg.required:
            raise ArgumentError(f"{spec.name}: {arg.flag} is required")

    return [
        sys.executable,
        "-m",
        "idleonwikibot",
        *spec.path,
        *_positionals(positional, spec.name),
        *options,
    ]


def _forced(spec: CommandSpec, values: Mapping[str, str]) -> bool:
    """Whether ``--force`` is ticked.

    ``--force`` is never a checkbox that can be ticked in passing: ticking it
    pulls the whole run up to typed confirmation, whatever tier the command sits
    in otherwise.
    """
    return any(
        arg.dest == "force" and values.get(arg.dest, "").strip()
        for arg in spec.args
        if arg.kind is Kind.FLAG
    )


def confirmation_phrase(spec: CommandSpec, values: Mapping[str, str]) -> str | None:
    """What must be typed before this runs, or None if nothing need be.

    The capture's own label, not an OK button -- typing ``1.21`` is an act about
    *this* capture, where clicking OK is an act about nothing. A command with no
    label field falls back to its own name, which is still something the
    operator has to have read.
    """
    if spec.tier is Tier.WRITES_WIKI:
        if not values.get("upload", "").strip():
            return None
    elif spec.tier is not Tier.WRITES_ARCHIVE and not _forced(spec, values):
        return None
    for dest in spec.confirm_by:
        typed = values.get(dest, "").strip()
        if typed:
            return typed
    return spec.name


def check_confirmation(spec: CommandSpec, values: Mapping[str, str]) -> None:
    """Refuse unless the confirmation phrase was typed back exactly.

    Raises:
        ConfirmationError: If it was not.
    """
    wanted = confirmation_phrase(spec, values)
    if wanted is None:
        return
    if values.get("confirm", "").strip() != wanted:
        what = "the live wiki" if spec.tier is Tier.WRITES_WIKI else "the archive, which has no second copy"
        raise ConfirmationError(f"{spec.name} writes to {what}. Type {wanted!r} to confirm.")
