"""``try-rule`` -- run one of the game's rules on a trial account, one input changed at a time.

``try-rule Sailing.ArtifactBonus 36 0 --vary "Sailing[3][36]=0..7"`` prints the rule at each value. The
account owns nothing: every save slot, worked-out total and call nothing answers reads ``--rest`` (0),
and those taken so are listed. ``--set`` holds a slot (``Lv0[13]=50``, ``DNSM.AlchBubbles.Y12=5``) or a
call (``Companions(28)=1``) at a value; ``--draw`` places a random draw in its range (0 to 1).
Needs the build's facts.
"""

from __future__ import annotations

import argparse
import re
from pathlib import Path

from idleonwikibot.core.cli.bonus_evidence import Commands
from idleonwikibot.core.cli.common import add_archive_root, fail
from idleonwikibot.core.cli.resolve import add_version, bundle_for
from idleonwikibot.core.logic.blocks import group_of
from idleonwikibot.core.store.archive import Archive
from idleonwikibot.models._core.types import whole_or_float
from idleonwikibot.overrides.constants import bot_parameter

_RANGE = re.compile(r"(-?\d+)\.\.(-?\d+)$")
_STEP = re.compile(r"\[(?P<index>-?\d+)\]|\.(?P<key>\w+)")
_CALL = re.compile(r"(\w+)\((.*)\)$")
#: How many of the terms taken for granted are listed.
LISTED = bot_parameter(20, why="enough to see what a result rests on")


def add_parser(subcommands: Commands) -> None:
    command = subcommands.add_parser("try-rule", help="Run one of the game's rules on a trial account, one input changed at a time.")
    command.add_argument("rule", help="The rule, <Block>.<key> as the logic pages name it, or a block that is one rule.")
    command.add_argument("arguments", nargs="*", help="Its arguments after the key; 0 for those left out.")
    command.add_argument("--vary", metavar="TERM=VALUES", help="The term to change: values between commas, or a range (0..7).")
    command.add_argument("--set", nargs="+", metavar="TERM=VALUE", help="The slots and calls held at a value.")
    command.add_argument("--rest", type=float, default=0, help="What every other term reads (0).")
    command.add_argument("--draw", type=float, default=0, help="Where in its range a random draw falls, 0 to 1 (0).")
    add_version(command)
    add_archive_root(command)
    command.set_defaults(handler=run)


def number_of(text: str) -> int | float:
    return whole_or_float(float(text))


def values_of(text: str) -> list[int | float]:
    """``0..7`` or ``1,2,5`` as numbers."""
    found = _RANGE.match(text)
    if found is not None:
        return [*range(int(group_of(found, 1)), int(group_of(found, 2)) + 1)]
    return [number_of(one) for one in text.split(",")]


def argument_of(text: str) -> int | float | str:
    """An argument as a call writes it: a number, or a text with or without its quotes."""
    try:
        return number_of(text)
    except ValueError:
        return text.strip().strip("\"'")


def slot_of(term: str) -> tuple[str, tuple[int | str, ...]]:
    """``Sailing[3][36]`` as its attribute and path."""
    name = re.match(r"\w+", term)
    if name is None:
        raise ValueError(f"not a save slot or a call: {term!r}")
    steps: list[int | str] = []
    for one in _STEP.finditer(term, name.end()):
        index: str | None = one["index"]
        steps.append(int(index) if index is not None else group_of(one, "key"))
    return group_of(name, 0), tuple(steps)


def run(args: argparse.Namespace) -> int:
    from idleonwikibot.core.bonuses.formulas import Formulas
    from idleonwikibot.core.logic.environment_values import GameValue
    from idleonwikibot.core.logic.environment_values import Path as SlotPath
    from idleonwikibot.core.logic.run_rule import RuleRefused
    from idleonwikibot.core.logic.run_trial import run_trial
    from idleonwikibot.core.logic.trial_account import GivenCall, Trial
    from idleonwikibot.facts.plumbing.bonus_index.screen_formulas import SCREEN_FORMULAS
    from idleonwikibot.facts.plumbing.bonus_index.stat_formulas import STAT_FORMULAS
    from idleonwikibot.repos._core.declared import RuleReader
    from idleonwikibot.repos._core.loader import Loader
    from idleonwikibot.repos._core.rule_runs import environment
    from idleonwikibot.repos._core.version import Version

    archive_root: Path = args.archive_root
    wanted: str | None = args.version
    rest: float = args.rest
    draw: float = args.draw
    resolved = bundle_for(Archive(archive_root), wanted)
    resolved.report()
    reader = Loader.for_version(Version(resolved.label)).get(RuleReader)
    formulas = Formulas.read(reader.fact(STAT_FORMULAS), reader.fact(SCREEN_FORMULAS))
    built = environment(reader).with_calls(formulas.calls())
    name: str = args.rule
    rule = built.calls.get(name)
    if rule is None:
        near = sorted([one for one in built.calls if one.partition(".")[0] == name.partition(".")[0]])
        return fail(f"no rule {name} that gives a value; its block has {', '.join(near) or 'none'}")
    vary: str | None = args.vary
    varied, _, values = vary.rpartition("=") if vary else ("", "", "0")
    given: list[str] | None = args.set
    held = [(term, number_of(value)) for term, _, value in (one.rpartition("=") for one in given or ())]
    said: list[str] = args.arguments
    arguments = [argument_of(one) for one in said]
    arguments += [0] * (len(rule.inputs) - len(arguments))
    assumed: dict[str, None] = {}
    print(f"{varied or 'value'}\t{name}")
    for value in values_of(values):
        terms = [*held, (varied, value)] if varied else held
        calls = tuple(GivenCall(group_of(found, 1), tuple(argument_of(one) for one in group_of(found, 2).split(",") if one), float(answer))
                      for term, answer in terms if (found := _CALL.match(term)) is not None)
        slots: dict[tuple[str, SlotPath], GameValue] = {slot_of(term): answer for term, answer in terms if _CALL.match(term) is None}
        try:
            result = f"{run_trial(rule, name.partition('.')[2], arguments, built, Trial(rest, draw, calls, assumed), slots):g}"
        except RuleRefused as error:
            # Probe: the refusal is printed as this value's result.
            result = f"not run: {error}"
        print(f"{value if varied else ''}\t{result}")
    if assumed:
        more = f" and {len(assumed) - LISTED} more" if len(assumed) > LISTED else ""
        print(f"taken for granted: {', '.join([*assumed][:LISTED])}{more}")
    return 0
