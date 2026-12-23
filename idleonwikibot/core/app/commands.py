"""The command surface, read off the parser rather than declared a second time.

Twenty-four leaves and 137 arguments, and both numbers grow. A hand-written form
for each is 137 chances to drift from the CLI, and every command added later
needs remembering -- which has already happened once in this tree: the list of
commands in ``tests/test_cli.py`` was typed out by hand and has been missing
``sprites`` since it landed, because the test only checks that the names it does
know appear in order.

So the forms are generated from :func:`cli.build_parser`. A command added to
``cli/`` gets a form the day it is added, carrying the same help text the
terminal prints, and there is nothing to remember.

**argparse offers no public route to this.** ``parser._actions`` and
``_SubParsersAction.choices`` are private, and there is no supported alternative:
``format_help()`` is prose written for a person to read, and re-declaring 102
arguments beside the parser is exactly the second declaration this module exists
to avoid. So the private attributes are read deliberately, in this one module,
with tests that fail the day their shape changes -- rather than pretending the
access is something it is not.

What *cannot* be read off the parser is what a command destroys. argparse knows
``--force`` is a boolean; it does not know that ``update --force`` rewrites a
capture in the one directory with no second copy. That is declared in
:data:`CLASSIFIED`, and a command nobody has classified is treated as the most
dangerous kind rather than the safest.
"""

from __future__ import annotations

import argparse
from collections.abc import Iterator
from dataclasses import dataclass
from enum import StrEnum
from pathlib import Path


class UnsupportedAction(Exception):
    """An argparse action this walker cannot render as a form field.

    Raised rather than skipped. A dropped argument is one the operator cannot
    pass and does not know is missing, which is the quiet failure this project
    refuses everywhere else.
    """


class Kind(StrEnum):
    """How one argument is asked for."""

    #: ``store_true``. Present or absent, no value.
    FLAG = "flag"
    #: Takes exactly one value.
    VALUE = "value"
    #: ``nargs="?"`` on an option: absent, present bare, and present with a value
    #: are three different things. ``logic --markdown`` is the only one.
    OPTIONAL_VALUE = "optional-value"


class Tier(StrEnum):
    """What running a command costs at worst, which argparse cannot state."""

    #: Reads and prints. Runs on a click.
    READS = "reads"
    #: Writes under ``generated/``, which two commands rebuild.
    WRITES_GENERATED = "writes-generated"
    #: Reaches ``archive/`` -- no second copy, ever. Takes typed confirmation.
    WRITES_ARCHIVE = "writes-archive"
    #: Writes the live wiki with ``--upload``, and only then takes typed
    #: confirmation: without it the command plans or writes its own sandbox.
    WRITES_WIKI = "writes-wiki"


class Group(StrEnum):
    """The headings the board thinks in. The value is the heading."""

    CAPTURE = "Capture and compare"
    EXPORT = "Extract and export"
    INSPECT = "Inspect"
    WIKI = "Wiki"
    MAINTAIN = "Maintain"


#: The order the groups are listed in, which is patch day first.
GROUP_ORDER = (Group.CAPTURE, Group.EXPORT, Group.INSPECT, Group.WIKI, Group.MAINTAIN)

#: Commands named with this prefix are listed under :attr:`Group.WIKI` when
#: nothing classifies them. Listing is all the prefix decides: an unclassified
#: wiki command still asks for typed confirmation, because most of them write
#: to the live wiki.
WIKI_PREFIX = "wiki"


@dataclass(frozen=True, slots=True)
class ArgSpec:
    """One argument, as the parser declares it."""

    #: The parser's own ``dest``. The form field carries this name, so a value
    #: cannot be attached to an argument that does not exist.
    dest: str
    #: ``--label``, or None for a positional.
    flag: str | None
    #: The parser's own help text -- the same words ``--help`` prints.
    help: str
    kind: Kind
    #: ``path``, ``int`` or ``text``. Shapes the input only. The value is handed
    #: to the real parser as a string and coerced there, so the app cannot
    #: disagree with the CLI about what an ``int`` is.
    value_type: str
    required: bool
    #: What the CLI uses when the argument is absent, for display. None when
    #: there is no meaningful one.
    default: str | None

    @property
    def positional(self) -> bool:
        return self.flag is None


@dataclass(frozen=True, slots=True)
class Classification:
    """What a command costs and where it is listed. Not derivable from argparse."""

    tier: Tier
    group: Group
    #: Which fields name the thing being written, for the typed confirmation.
    #: The first that carries a value is what must be typed back.
    confirm_by: tuple[str, ...] = ()


@dataclass(frozen=True, slots=True)
class CommandSpec:
    """One runnable command: its argv prefix, its arguments, and its cost."""

    path: tuple[str, ...]
    help: str
    args: tuple[ArgSpec, ...]
    tier: Tier
    group: Group
    confirm_by: tuple[str, ...]
    #: True when nothing has classified this command and it is being treated as
    #: destructive on that basis. The form says so.
    unclassified: bool

    @property
    def name(self) -> str:
        """``archive capture`` -- what you would type after the module."""
        return " ".join(self.path)

    @property
    def slug(self) -> str:
        """``archive/capture`` -- what the URL carries."""
        return "/".join(self.path)


#: Not offered in the app at all, each for its own reason. Hiding a command here
#: is a real answer and not a gap: the terminal still runs all three.
WITHHELD: dict[str, str] = {
    "archive forget": (
        "archive/ is the only directory with no second copy, and --inputs "
        "deletes an N.js that Steam overwrites in place and cannot serve again. "
        "A button is far easier to press by accident than this is to type."
    ),
    "release": (
        "It commits to git on main, and merging into main has to stay a queue "
        "of one. A button collides with a worker mid-merge in a way a typed "
        "command does not."
    ),
    "promote-overlay": (
        "It follows a merge on main, which is one person's queue: a button "
        "would move a branch's builds under a run still reading them."
    ),
    "app": (
        "It is this server. A form for it is a second process on a bound port "
        "and a page nobody wants."
    ),
}


#: What each command costs and where it is listed. Keyed by the full command
#: name, so ``archive capture`` and ``archive list`` are classified apart --
#: they share a parser group and nothing else.
CLASSIFIED: dict[str, Classification] = {
    "update": Classification(Tier.WRITES_ARCHIVE, Group.CAPTURE, ("version",)),
    "changelog": Classification(Tier.WRITES_GENERATED, Group.CAPTURE),
    "not-yet-read": Classification(Tier.WRITES_GENERATED, Group.CAPTURE),
    "sections-diff": Classification(Tier.READS, Group.CAPTURE),
    "assets-diff": Classification(Tier.READS, Group.CAPTURE),
    "logic-diff": Classification(Tier.READS, Group.CAPTURE),
    "data-diff": Classification(Tier.READS, Group.CAPTURE),
    "extract": Classification(Tier.WRITES_GENERATED, Group.EXPORT),
    "export": Classification(Tier.WRITES_GENERATED, Group.EXPORT),
    "logic": Classification(Tier.WRITES_GENERATED, Group.EXPORT),
    "images": Classification(Tier.WRITES_GENERATED, Group.EXPORT),
    "sprites": Classification(Tier.WRITES_GENERATED, Group.EXPORT),
    "game": Classification(Tier.READS, Group.INSPECT),
    "sections": Classification(Tier.READS, Group.INSPECT),
    "validate": Classification(Tier.READS, Group.INSPECT),
    "archive list": Classification(Tier.READS, Group.INSPECT),
    # `version` alone, never `source_version`. The confirmation phrase names
    # the thing being *written*, and `--from` names an input directory under
    # `generated/`, which is regenerable. Typing `1a45d0b87905` back would
    # confirm the wrong noun. With no `--version` the label is derived at run
    # time and cannot be shown on the form, so it falls through to the command
    # name rather than to an empty box that would confirm nothing.
    "archive capture": Classification(
        Tier.WRITES_ARCHIVE, Group.MAINTAIN, ("version",)
    ),
    "archive relabel": Classification(Tier.WRITES_ARCHIVE, Group.MAINTAIN, ("old",)),
    # Over `generated/cache/`, not over the archive: it removes re-derivations
    # the next run would rebuild, and reads no archived byte.
    "archive rederived": Classification(Tier.WRITES_GENERATED, Group.MAINTAIN),
    # Both write the archive. An unclassified command is served as the most
    # dangerous tier, which is the fail-safe working; classifying them says
    # somebody has read them, and the tier does not loosen.
    "recover": Classification(Tier.WRITES_ARCHIVE, Group.MAINTAIN),
    "sweep": Classification(Tier.WRITES_ARCHIVE, Group.MAINTAIN),
    # `commands --write` writes one markdown page under `docs/`; `new-repo`
    # writes Python into the package. Neither reaches `archive/`.
    "commands": Classification(Tier.WRITES_GENERATED, Group.INSPECT),
    # `naming` reads the bundle and the corpus and prints. `--report` writes one
    # markdown page under `reports/`, which is regenerable from the archive, and
    # nothing it does reaches `overrides/` or `archive/`: confirming a proposal
    # is the review view's job and it writes one entry at a time.
    "naming": Classification(Tier.WRITES_GENERATED, Group.INSPECT),
    "new-repo": Classification(Tier.WRITES_GENERATED, Group.EXPORT),
    "new-fact": Classification(Tier.WRITES_GENERATED, Group.EXPORT),
    # The typed phrase is the batch: the go is one batch's.
    "wiki-publish": Classification(Tier.WRITES_WIKI, Group.WIKI, ("batch",)),
    # Writes one history per fact under `generated/facts/history/`, and reads
    # the archived bundles without writing to them.
    "facts-history": Classification(Tier.WRITES_GENERATED, Group.EXPORT),
}

#: A command added to `cli/` since this table was last read appears anyway -- the
#: whole point of generating the surface -- but appears as the most dangerous
#: kind there is, and its form says it has not been classified.
#:
#: Fail-safe rather than fail-loud, and deliberately so. Refusing to serve an
#: unclassified command would make adding one to `cli/` a change that breaks the
#: app, which is the coupling this module exists to remove; treating it as
#: harmless would let a new `forget` arrive as a one-click button. Demanding
#: typed confirmation for something that turns out only to read is a small cost,
#: paid once, by whoever classifies it.
UNCLASSIFIED = Classification(Tier.WRITES_ARCHIVE, Group.MAINTAIN)


def _walk(
    parser: argparse.ArgumentParser, prefix: tuple[str, ...]
) -> Iterator[tuple[tuple[str, ...], argparse.ArgumentParser]]:
    """Every leaf parser under this one, with the command path that reaches it.

    A parser is a leaf when it registers no subcommands of its own. ``archive``
    is not a leaf; ``archive capture`` is.
    """
    groups = [a for a in parser._actions if isinstance(a, argparse._SubParsersAction)]
    if not groups:
        yield prefix, parser
        return
    for group in groups:
        for name, sub in group.choices.items():
            yield from _walk(sub, (*prefix, name))


def _kind(action: argparse.Action) -> Kind:
    """Which of the three shapes of field this action wants.

    Raises:
        UnsupportedAction: For anything else. The tree currently holds exactly
            two action classes across all 102 arguments, so a third is a new
            kind of argument nobody has looked at, not something to guess about.
    """
    if isinstance(action, argparse._StoreTrueAction):
        return Kind.FLAG
    if isinstance(action, argparse._StoreAction):
        # Only an *option* can be bare. A positional with nargs="?" is just one
        # that may be left out, which is an empty text box.
        if action.option_strings and action.nargs == "?":
            return Kind.OPTIONAL_VALUE
        return Kind.VALUE
    raise UnsupportedAction(
        f"{action.dest}: {type(action).__name__} has no form field. Add one "
        f"rather than letting the argument be silently undeliverable."
    )


def _value_type(action: argparse.Action) -> str:
    if action.type is Path:
        return "path"
    if action.type is int:
        return "int"
    return "text"


def _default(action: argparse.Action) -> str | None:
    """The default, rendered for display, or None when there is nothing to say.

    ``SUPPRESS`` means the attribute is left off entirely when the flag is
    absent, which is how a bare ``--markdown`` is told from no ``--markdown`` at
    all; ``False`` is a store_true that was not passed. Neither is worth showing.
    """
    default = action.default
    if default is None or default is False or default == argparse.SUPPRESS:
        return None
    return str(default)


def _arg_spec(action: argparse.Action) -> ArgSpec:
    return ArgSpec(
        dest=action.dest,
        flag=action.option_strings[0] if action.option_strings else None,
        help=action.help or "",
        kind=_kind(action),
        value_type=_value_type(action),
        required=bool(action.required),
        default=_default(action),
    )


def _spec(path: tuple[str, ...], parser: argparse.ArgumentParser) -> CommandSpec:
    name = " ".join(path)
    known = CLASSIFIED.get(name)
    classification = known or UNCLASSIFIED
    if known is None and name.startswith(WIKI_PREFIX):
        classification = Classification(UNCLASSIFIED.tier, Group.WIKI)
    return CommandSpec(
        path=path,
        help=(parser.description or "").strip(),
        args=tuple(
            _arg_spec(action)
            for action in parser._actions
            if not isinstance(action, argparse._HelpAction)
        ),
        tier=classification.tier,
        group=classification.group,
        confirm_by=classification.confirm_by,
        unclassified=known is None,
    )


def every_command() -> tuple[CommandSpec, ...]:
    """Every leaf the parser carries, withheld ones included, in --help order.

    ``build_parser`` is imported here rather than at the top of the module, and
    that is not a style choice. ``cli/app.py`` imports ``app.server`` so the
    ``app`` command can start it, and ``app.server`` imports this module -- so a
    module-level ``from idleonwikibot.core.cli import build_parser`` closes the loop
    and every one of the 298 import tests fails at once. The dependency really
    does run both ways: the CLI launches the app, and the app reads the CLI.
    Deferring the one that is only needed at call time is what breaks the cycle.
    """
    from idleonwikibot.core.cli import build_parser

    return tuple(_spec(path, sub) for path, sub in _walk(build_parser(), ()))


def offered_commands() -> tuple[CommandSpec, ...]:
    """The commands the app offers, in --help order."""
    return tuple(spec for spec in every_command() if spec.name not in WITHHELD)


def by_group() -> list[tuple[Group, list[CommandSpec]]]:
    """The offered commands under their headings, in :data:`GROUP_ORDER`."""
    offered = offered_commands()
    return [
        (group, [spec for spec in offered if spec.group is group])
        for group in GROUP_ORDER
    ]


def find(name: str) -> CommandSpec:
    """One command by name, e.g. ``archive capture``.

    Raises:
        KeyError: If no such command is offered. A withheld command is reported
            with the reason it is withheld rather than as a typo.
    """
    for spec in offered_commands():
        if spec.name == name:
            return spec
    if name in WITHHELD:
        raise KeyError(f"{name} is not offered in the app: {WITHHELD[name]}")
    raise KeyError(f"no such command: {name}")
