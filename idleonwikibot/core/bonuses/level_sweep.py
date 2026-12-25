"""A bonus run at each of its levels: what its value and the stats that read it give, beside the text's own figure.

The bonus's level is set on a trial account (:mod:`core.logic.run_trial`), its value rule is run, and
each stat that reads the bonus is run with it and without it. The table is flagged where

- **the value differs**: the value rule gives another number than the row's curve, or its tiers' words;
- **the effect stops**: the value still grows and the stat no longer does (a cap);
- **the effect jumps**: the stat moves at some levels only, or not at the first (a chance never rolled);
- **the effect differs**: the stat gains neither the text's percentage, multiplier nor amount.

A flag is a question, never a finding: a stat many bonuses share is run with the others at rest, so a
term of a sum reads there as a multiplier. A stat that never moves is said so, with no flag.
"""

from __future__ import annotations

import math
import re
from collections.abc import Callable, Mapping, Sequence
from dataclasses import dataclass, field

from idleonwikibot.core.bonuses.formulas import Formulas
from idleonwikibot.core.bonuses.terms import Term
from idleonwikibot.core.extract.game_values import Json
from idleonwikibot.core.logic.blocks import group_of
from idleonwikibot.core.logic.environment_values import GameValue, Path
from idleonwikibot.core.logic.rule_environment import Branch, Environment
from idleonwikibot.core.logic.run_rule import RuleRefused
from idleonwikibot.core.logic.run_trial import DRAW, run_trial
from idleonwikibot.core.logic.trial_account import GivenCall, Trial
from idleonwikibot.models._core.common.level_curve import LevelCurve
from idleonwikibot.models.plumbing.bonus_index.bonus_entry import BonusEntry
from idleonwikibot.overrides.constants import bot_parameter

VALUE_DIFFERS = "the value differs from the text"
STOPS = "the effect stops growing"
JUMPS = "the effect moves only at some levels"
EFFECT_DIFFERS = "the effect is not the text's figure"

#: The levels run where the row gives no most, and how many are run of a long range.
OPEN_LEVELS = bot_parameter((1, 2, 3, 4, 5, 6, 7, 10, 20, 50, 100, 200, 500), why="levels that show a cap or a step in most systems")
MOST_LEVELS = bot_parameter(12, why="a range this short is run whole, a longer one at each doubling")
#: How many places in its range a random draw is tried at; the results are averaged.
DRAWS = bot_parameter(20, why="draws enough to see a chance of 5%")
#: How far two figures may be apart and still be the same.
NEAR = bot_parameter(0.01, why="a rounding of the shown value is no difference")
#: Two results this close are one: what adding floats leaves.
TINY = bot_parameter(1e-9, why="the error of a float sum of a few hundred terms")
#: The game writes a percentage as a whole number: 25 for 0.25.
PERCENT = bot_parameter(100, why="how the game's texts write a share")
#: A stat this large without the bonus is no multiplier, and a hundredth of the text's figure is not the text's.
MULTIPLIER = bot_parameter(10, why="the game's multipliers start near 1 and its amounts well past it")
#: What an account that owns nothing, then a little, then much of everything, reads where nothing is set.
RESTS = bot_parameter((0, 1, 100), why="a term multiplied by a count shows from 1, one paid every 100 from 100")
#: A row's most, by the names repositories give it.
MOST = ("maxLevel", "maxPurchases", "max")
#: What a tier's text says its bonus is multiplied by.
TIMES = {word: at for at, word in enumerate(("doubled", "tripled", "quadrupled", "quintupled", "sixtupled", "seventupled"), start=2)}
_TIMES = re.compile(rf"\b({'|'.join(TIMES)})\b", re.IGNORECASE)
_NUMBER = re.compile(r"\d+(?:\.\d+)?")


@dataclass(slots=True)
class StatRun:
    """One stat with the bonus at each level: the stat without it, then with it."""

    stat: str
    without: float
    results: list[float]
    #: What the trial took for granted.
    assumed: list[str]

    @property
    def moves(self) -> bool:
        return any(not _same(one, self.without) for one in self.results)


@dataclass(slots=True)
class LevelSweep:
    """One bonus at each level: the text's figure, its value and its stats, and what is flagged."""

    repository: str
    key: str
    text: str
    levels: list[int]
    #: The text's own figure at each level, None where it gives none.
    stated: list[float | None]
    values: list[float | None]
    runs: list[StatRun] = field(default_factory=list[StatRun])
    flags: list[str] = field(default_factory=list[str])
    #: The stats that could not be run, each with its reason.
    refused: list[str] = field(default_factory=list[str])


def levels_of(row: Mapping[str, Json], tiers: int, fixed: bool = False) -> list[int]:
    """The levels to run: all of a short range, a spread of a long one, a set ladder where no most is known; one of
    a bonus owned or not (``fixed``)."""
    most = tiers or next((int(one) for name in MOST if isinstance(one := row.get(name), int | float) and one > 0), 0)
    if not most and fixed:
        return [1]
    if not most:
        return [*OPEN_LEVELS]
    if most <= MOST_LEVELS:
        return [*range(1, most + 1)]
    levels = [1]
    while levels[-1] * 2 < most:
        levels.append(levels[-1] * 2)
    return [*levels, most]


def tier_figures(entry: BonusEntry, row: Mapping[str, Json]) -> list[float]:
    """The figure each tier's own text gives, where they say how many times the first is paid."""
    first = _NUMBER.search(entry.grant_text)
    times = [TIMES[group_of(found, 1).lower()] for one in row.values() if isinstance(one, str) and (found := _TIMES.search(one))]
    if first is None or not times:
        return []
    return [float(first.group()) * by for by in (1, *times)]


def _figure(entry: BonusEntry, level: int) -> float | None:
    """The figure the row gives at ``level``: its curve's, else its one amount."""
    curve: LevelCurve | None = entry.curve.curve if entry.curve is not None else None
    if curve is not None and not curve.formula:
        return curve.at(level)
    return entry.amount if entry.amount is not None else entry.fixed


@dataclass(slots=True)
class Sweeper:
    """Runs a build's bonuses at each of their levels."""

    formulas: Formulas
    environment: Environment

    def sweep(self, entry: BonusEntry, terms: Sequence[Term], stats: Sequence[str], row: Mapping[str, Json]) -> LevelSweep:
        """``entry`` at each level, in each of ``stats`` it is read in through ``terms``."""
        tiers = tier_figures(entry, row)
        levels = levels_of(row, len(tiers), entry.curve is None and entry.fixed is not None)
        stated: list[float | None] = [*tiers] if tiers else [_figure(entry, one) for one in levels]
        call = next((one for one in terms if one.kind == "call"), None)
        slot = next((self._slot(one) for one in terms if one.kind == "save"), None) or (self._level_slot(call) if call else None)
        values = [self._value(call, slot, one) for one in levels]
        if not any(values):
            # The rule reads a total the game fills beforehand: it says nothing here.
            values.clear()
            values.extend(None for _ in levels)
        out = LevelSweep(entry.repository, entry.key, entry.grant_text, levels, stated, values)
        for stat in stats:
            try:
                out.runs.append(self._run(stat, terms, slot, out))
            except RuleRefused as error:
                # Probe: the sweep lists the refusal beside the stats that ran.
                out.refused.append(f"{stat}: {error}")
        out.flags = flags(out)
        return out

    def _rule(self, term: Term) -> tuple[Branch, str, list[int | float | str]] | None:
        """The rule a call runs, its key, and the arguments it is passed."""
        name = self.formulas.reference(term)
        branch = self.environment.calls.get(name) if name is not None else None
        if name is None or branch is None:
            branch = self.environment.calls.get(term.name)
            return None if branch is None else (branch, term.name, [0 if one is None else one for one in term.args])
        keyed = name.partition(".")[2] == str(term.args[0]) if term.args else False
        return branch, name.partition(".")[2], [0 if one is None else one for one in (term.args[1:] if keyed else term.args)]

    @staticmethod
    def _slot(term: Term) -> tuple[str, Path]:
        return term.name, tuple(one if isinstance(one, str) else int(one) for one in term.args if one is not None)

    def _level_slot(self, call: Term) -> tuple[str, Path] | None:
        """The save slot of the bonus's own level: the one unwritten slot its value rule reads that ends in its number."""
        rule = self._rule(call)
        if rule is None:
            return None
        numbers = [one for one in call.args if isinstance(one, int)]
        trial = Trial(rest=1)
        try:
            run_trial(rule[0], rule[1], _padded(rule[0], rule[2]), self.environment, trial, {})
        except RuleRefused:
            # Probe: a value rule that does not run shows no level slot.
            return None
        ends = {slot for slot in trial.read if slot[1] and slot[1][-1] in numbers[:1]}
        return next(iter(ends)) if len(ends) == 1 else None

    def _value(self, call: Term | None, slot: tuple[str, Path] | None, level: int) -> float | None:
        rule = self._rule(call) if call is not None else None
        if rule is None or slot is None:
            return None
        for rest in RESTS:
            try:
                found = run_trial(rule[0], rule[1], _padded(rule[0], rule[2]), self.environment, Trial(rest), {slot: level})
            except RuleRefused:
                # Probe: a level whose value rule does not run is swept without a value.
                return None
            if found:
                return found
        return 0

    def _run(self, stat: str, terms: Sequence[Term], slot: tuple[str, Path] | None, held: LevelSweep) -> StatRun:
        """``stat`` with the bonus at each level, on the first account of `RESTS` where it moves."""
        rule = self.environment.calls.get(stat) or self.environment.calls.get(stat.partition(".")[0])
        if rule is None:
            raise RuleRefused("the build's formulas hold no such rule")
        key = stat.partition(".")[2]
        found: StatRun | None = None
        for rest in RESTS:
            assumed: dict[str, None] = {}

            def at(level: int, value: float, rest: float = rest, assumed: dict[str, None] = assumed) -> float:
                given = tuple(GivenCall(one.name, one.args, value) for one in terms if one.kind == "call")
                slots: dict[tuple[str, Path], GameValue] = {
                    (held_in, (one.name, *map(str, one.args))): value for one in terms if one.kind == "table"
                    for held_in in self.environment.build.scratch}
                if slot is not None:
                    slots[slot] = level
                return averaged(lambda draw: run_trial(rule, key, [0] * len(rule.inputs), self.environment,
                                                       Trial(rest, draw, given, assumed), slots), assumed)

            shown = [value or one or level for level, value, one in zip(held.levels, held.values, held.stated, strict=True)]
            found = StatRun(stat, at(0, 0), [at(level, value) for level, value in zip(held.levels, shown, strict=True)], [*assumed])
            if found.moves:
                break
        assert found is not None
        return found


def averaged(run: Callable[[float], float], assumed: Mapping[str, None]) -> float:
    """What ``run`` gives, over `DRAWS` places in a draw's range where it draws."""
    first = run(0)
    if DRAW not in assumed:
        return first
    return math.fsum(run((2 * at + 1) / (2 * DRAWS)) for at in range(DRAWS)) / DRAWS


def _padded(rule: Branch, arguments: Sequence[int | float | str]) -> list[int | float | str]:
    """``arguments`` with a 0 for each input the call leaves out."""
    return [*arguments, *[0] * (len(rule.inputs) - len(arguments))]


def _same(one: float, other: float) -> bool:
    return math.isclose(one, other, rel_tol=TINY, abs_tol=TINY)


def _near(one: float, other: float) -> bool:
    return math.isclose(one, other, rel_tol=NEAR, abs_tol=TINY)


def effect_is(text: str, value: float, without: float, result: float) -> bool:
    """Whether the stat's gain is the text's: an amount, a percentage or a multiplier, as its marks allow."""
    gain = result - without
    ratio = result / without if without else math.nan
    if abs(without) <= MULTIPLIER and _near(abs(gain), value / PERCENT):
        return True
    if "}" in text or re.search(r"[{$]\s*x|\dx", text):
        return _near(ratio, 1 + value / PERCENT) or _near(ratio, value) or _near(gain, value)
    return _near(abs(gain), value) or _near(ratio, 1 + value / PERCENT) or _near(ratio, 1 / (1 + value / PERCENT)) \
        or _near(ratio, 1 - value / PERCENT)


def flags(held: LevelSweep) -> list[str]:
    """What the table shows apart from the text, each with the level it shows at."""
    out: list[str] = []
    pairs = [(level, one, value) for level, one, value in zip(held.levels, held.stated, held.values, strict=True)
             if one is not None and value]
    apart = [one for one in pairs if not (_near(one[1], one[2]) or _near(1 + one[1] / PERCENT, one[2]))]
    if apart:
        level, one, value = apart[-1]
        out.append(f"{VALUE_DIFFERS}: at level {level} the text's {one:g}, the rule's {value:g}")
    figures = [one if one is not None else value for one, value in zip(held.stated, held.values, strict=True)]
    for run in held.runs:
        if run.moves:
            out += [f"{run.stat}: {said}" for said in _run_flags(held.text, held.levels, figures, run)]
    return out


def _run_flags(text: str, levels: Sequence[int], figures: Sequence[float | None], run: StatRun) -> list[str]:
    out: list[str] = []
    steps = [run.without, *run.results]
    moved = [not _same(after, before) for before, after in zip(steps, steps[1:], strict=False)]
    last = max(at for at, one in enumerate(moved) if one)
    growing = [one is None or before is None or one > before for before, one in zip([0, *figures], figures, strict=False)]
    if last + 1 < len(levels) and growing[-1]:
        out.append(f"{STOPS} at level {levels[last]}")
    if any(not one and grows for one, grows in zip(moved[:last], growing[:last], strict=False)):
        out.append(f"{JUMPS}: {', '.join(str(level) for level, one in zip(levels, moved, strict=True) if one)}")
    apart = [(level, figure, result) for level, figure, result in zip(levels, figures, run.results, strict=True)
             if figure and not effect_is(text, figure, run.without, result)]
    if apart:
        level, figure, result = apart[-1]
        ratio = f", {result / run.without:.4g} times it" if run.without else ""
        out.append(f"{EFFECT_DIFFERS}: at level {level} the text's {figure:g}; the stat goes from {run.without:.6g} to {result:.6g}{ratio}")
    return out


def table(held: LevelSweep) -> str:
    """One bonus's table as text, a line a level, its flags after it."""
    heads = ["level", "text", "value", *(run.stat for run in held.runs)]
    lines = [["0", "", "", *(f"{run.without:.6g}" for run in held.runs)]]
    for at, level in enumerate(held.levels):
        lines.append([str(level), *("" if one is None else f"{one:.6g}" for one in (held.stated[at], held.values[at])),
                      *(f"{run.results[at]:.6g}" for run in held.runs)])
    wide = [max(len(line[at]) for line in (heads, *lines)) for at in range(len(heads))]
    out = [f"{held.repository} | {held.key}: {held.text}"]
    out += ["  " + "  ".join(one.rjust(width) for one, width in zip(line, wide, strict=True)) for line in (heads, *lines)]
    out += [f"  FLAG {one}" for one in held.flags]
    out += [f"  no effect seen: {run.stat}" for run in held.runs if not run.moves]
    out += [f"  not run: {one}" for one in held.refused]
    out += [f"  taken for granted in {run.stat}: {len(run.assumed)} terms" for run in held.runs if run.assumed]
    return "\n".join(out)
