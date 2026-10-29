"""Check a rule against the game's own answer to the same question.

Every other check in this tree compares two of *this project's* readings of the
bundle. This one compares a reading against the game's. ``tests/fixtures/outside_data/oracle/`` holds 431 calls
made on a running client and what it returned::

    idleon.callFunction("ArcaneType", "ArcaneUpgBonus", 45, 0)  ->  6

``callFunction`` is a thin wrapper: it finds ``_customBlock_ArcaneType`` on the
game's own script objects and calls it. So a disagreement means the deciphered
rule is wrong, or the extraction is stale. It never means two implementations differ.

**The pairing was the risk and it is settled.** A recorded answer is true of one
account at one moment, so reproducing it needs that save and that build. Both
are established rather than assumed -- see :mod:`save.dating`. The answers were
recorded 2026-08-24 to 08-25; ``latest.json``'s own clock is 2026-08-25 00:32,
inside that window; and the ``GameVERSION`` its server was serving, 136, is
accepted by exactly three archived builds, which differ from each other in 2 of
1,070 rules. Those two are named and excluded rather than quietly compared.

**A rule is only checked when nothing was invented.** Reads are answered from
the real save, from the shipped tables, and -- for a call to another rule -- by
running that rule too. Anything left over is a drawn number, and a comparison
resting on one says nothing at all, so it is counted as unusable instead. That
count is the honest measure of this check and is reported beside the agreements.
"""

from __future__ import annotations

import argparse
import collections
import dataclasses
import json
import math
import random
from pathlib import Path
from typing import Any

from idleonwikibot import paths
from idleonwikibot.core.extract.source import load_bundle
from idleonwikibot.core.logic.dispatch import Branch
from idleonwikibot.core.logic.report import RENAME, Decipherer
from idleonwikibot.core.save.dating import served_version, taken_at
from idleonwikibot.core.save.state import SaveState, load_save
from idleonwikibot.core.tools.checks.statement_bundle import read as bundle_statements
from idleonwikibot.core.tools.checks.statements import Budget, Draws, Store, run
from idleonwikibot.core.tools.checks.value_bundle import Names, engine_classes
from idleonwikibot.core.tools.checks.value_eval import Undecidable
from idleonwikibot.core.tools.checks.value_page import Unsupported
from idleonwikibot.models._core.plain_values import Shipped
from idleonwikibot.repos._core.declared_sections import value_of
from idleonwikibot.repos._core.version import Version

#: The wrapper every recorded call goes through.
CALL = "idleon.callFunction("

#: How deep a rule may call other rules before this gives up. The game's own
#: nesting is three or four; a cycle is a defect in the corpus rather than
#: something to follow round for ever.
DEPTH = 12

#: Rules the three builds that accept `GameVERSION` 136 do not agree about. A
#: recorded answer could have come from any of them, so a comparison on these
#: two proves nothing about this project's reading and is reported apart.
AMBIGUOUS = frozenset({"RoyalG.MarbleDrop", "Thingies.Filterslots"})


@dataclasses.dataclass(frozen=True, slots=True)
class Recorded:
    """One call the running game was asked, and what it answered."""

    #: Unique across the whole corpus, which the key alone is not: three
    #: separate files each record a `global_bonus_1`, for three different
    #: functions. Keyed by the bare name, a comparison matches one file's answer
    #: to another file's call and reports a difference that is nobody's defect.
    name: str
    #: The file it was recorded in.
    source: str
    function: str
    #: The branch key, when the call named one. Empty for a function that takes
    #: its arguments straight.
    branch: str
    arguments: tuple[Any, ...]
    result: Any
    description: str


def read_answers(root: Path) -> list[Recorded]:
    """Every recorded call in a directory, in file then key order."""
    found: list[Recorded] = []
    for path in sorted(root.glob("*.json")):
        payload = json.loads(path.read_text(encoding="utf-8"))
        for key, entry in payload.get("extractions", {}).items():
            name = f"{path.stem}:{key}"
            parsed = _parse(str(entry.get("expression", "")))
            if parsed is None:
                continue
            function, arguments = parsed
            branch = ""
            if arguments and isinstance(arguments[0], str):
                branch, arguments = arguments[0], arguments[1:]
            found.append(
                Recorded(
                    name=name,
                    source=path.stem,
                    function=function,
                    branch=branch,
                    arguments=arguments,
                    result=entry.get("result"),
                    description=str(entry.get("description", "")),
                )
            )
    return found


def _parse(expression: str) -> tuple[str, tuple[Any, ...]] | None:
    """``idleon.callFunction("F", "B", 45, 0)`` -> ``("F", ("B", 45.0, 0.0))``.

    ``None`` for anything else. 78 of the 431 recorded values are raw attribute
    reads or hand-written JavaScript rather than a call to a game function, and
    those are counted rather than half-parsed.
    """
    text = expression.strip()
    if not text.startswith(CALL) or not text.endswith(")"):
        return None
    inside = text[len(CALL) : -1]
    parts = _split(inside)
    if not parts or not parts[0].startswith('"'):
        return None
    return parts[0].strip('"'), tuple(_literal(one) for one in parts[1:])


def _split(text: str) -> list[str]:
    """Top-level comma-separated arguments, honouring brackets and strings."""
    found: list[str] = []
    depth = 0
    quoted = False
    current = ""
    for letter in text:
        if letter == '"':
            quoted = not quoted
        if not quoted and letter in "([":
            depth += 1
        if not quoted and letter in ")]":
            depth -= 1
        if letter == "," and depth == 0 and not quoted:
            found.append(current.strip())
            current = ""
        else:
            current += letter
    if current.strip():
        found.append(current.strip())
    return found


def _literal(text: str) -> Any:
    if text.startswith('"'):
        return text.strip('"')
    try:
        return float(text)
    except ValueError:
        return text


class Game:
    """Runs one rule the way the game would, on one real save.

    The environment is answered rather than drawn wherever it can be: a
    ``save.`` read from the save file, a ``CustomLists`` read from the extracted
    section, and a call to another rule by running that rule. What is left is
    drawn, and :attr:`invented` says how much -- a comparison resting on an
    invented number is thrown away rather than reported.
    """

    def __init__(
        self, decipherer: Decipherer, save: SaveState, version: Version
    ) -> None:
        self.decipherer = decipherer
        self.save = save
        self.version = version
        self.converted: dict[str, Any] = {}
        #: What the bundle's minified letters are, read off the bundle once.
        self.names = Names(RENAME, engine_classes(decipherer.tree.root_node, decipherer.source))
        self.sections = _Sections(version)
        self._branches: dict[str, Branch] = {}
        for function, _count in decipherer.names():
            for branch in decipherer.keys(function):
                self._branches[f"{function}.{branch.key}"] = branch

    def branch(self, function: str, key: str) -> Branch | None:
        return self._branches.get(f"{function}.{key}")

    def branches(self) -> list[tuple[str, Branch]]:
        """Every rule, by its `Function.Branch` name."""
        return list(self._branches.items())

    def statements(self, function: str, key: str) -> Any:
        """One rule's body as statements, converted once and kept."""
        name = f"{function}.{key}"
        if name not in self.converted:
            found = self._branches[name]
            self.converted[name] = bundle_statements(
                found.body, self.decipherer.source, self.names
            )
        return self.converted[name]

    def _known(self, key: str, draws: Draws, depth: int) -> Any:
        """A read the game can answer without a number being made up.

        Two kinds. A shipped table, which is in the extracted sections; and a
        call to another rule, which is answered by running that rule -- the
        game's own answer to `Spelunk("ShopUpgBonus", 61, 0)` is what
        `Spelunk.ShopUpgBonus` computes, so that has to be the answer here too
        or the outer comparison is against a random number.
        """
        found = self.sections.value(key)
        if found is not None:
            return found
        # The developer's cache starts empty on the call this models, and the
        # game reads an absent field of it as 0 -- `asNumber(undefined)`. That
        # is a fact about the engine, not a convenient default: the `is set`
        # idiom the page renders is the game itself testing for this.
        if key.startswith("cache."):
            return 0.0
        return self._called(key, draws, depth)

    def _called(self, key: str, draws: Draws, depth: int) -> Any:
        """``Spelunk("ShopUpgBonus", 61, 0)`` run as the rule it names."""
        if depth >= DEPTH:
            return None
        name, opener, rest = key.partition("(")
        if not opener or not rest.endswith(")") or not name.isidentifier():
            return None
        arguments = tuple(_literal(one) for one in _split(rest[:-1]))
        if not arguments or not isinstance(arguments[0], str):
            return None
        if self.branch(name, arguments[0]) is None:
            return None
        try:
            answer, _invented, _read = self.answer(
                name, arguments[0], arguments[1:], draws.rng, depth + 1, draws
            )
        except (Undecidable, Unsupported, RecursionError, TypeError, OverflowError):
            return None
        return answer

    def answer(
        self,
        function: str,
        key: str,
        arguments: tuple[Any, ...],
        rng: random.Random,
        depth: int = 0,
        draws: Draws | None = None,
    ) -> tuple[Any, int, int]:
        """What the deciphered rule computes, and how many reads were invented.

        The second half is what makes this honest. A read nothing could answer
        gets a random number, and an answer resting on one is not a check --
        `check` throws those away rather than counting them as agreeing.

        Raises:
            Undecidable: If the rule cannot be run at all.
            Unsupported: If its body holds something the converter was not
                taught.
        """
        # One table of answers for the whole evaluation, nested calls
        # included. A rule that delegates to three others reads the save
        # through them, and a fresh table per call would report the outer rule
        # as reading nothing -- which is the difference between "the rule is
        # wrong" and "this account moved between the two moments".
        if draws is None:
            draws = Draws(rng, self.save)
            draws.answer = lambda key: self._known(key, draws, depth)
        store = Store(draws)
        found = self._branches[f"{function}.{key}"]
        for name, value in zip(found.params, arguments, strict=False):
            store.assign(name, value)
        answer = run(self.statements(function, key), store, Budget())
        return answer, len(draws.invented), len(draws.from_save)


class _Sections:
    """The shipped tables, read by the key a resolved signature spells them with.

    ``CustomLists.SpelunkUpg[3][4]`` is a real value in the extracted JSON, and
    answering it from there rather than drawing a number is most of what makes a
    recorded answer reproducible at all.
    """

    def __init__(self, version: Version) -> None:
        self.version = version

    def value(self, key: str) -> Any:
        for root in ("CustomLists.", "CustomMaps."):
            if key.startswith(root):
                return self._read(key[len(root) :])
        return None

    def _read(self, path: str) -> Any:
        name, _, rest = path.partition("[")
        try:
            current: Any = value_of(self.version, Shipped, name).values
        except Exception:  # noqa: BLE001 -- any unreadable section is simply not an answer
            return None
        while rest:
            head, closer, rest = rest.partition("]")
            if not closer:
                return None
            current = _step(current, head)
            if current is None:
                return None
            rest = rest[1:] if rest.startswith("[") else rest
        return current


def _step(current: Any, head: str) -> Any:
    if isinstance(current, list):
        try:
            index = int(float(head))
        except ValueError:
            return None
        return current[index] if 0 <= index < len(current) else None
    if isinstance(current, dict):
        return current.get(head.strip('"'))
    return None


def unwrap(value: Any) -> Any:
    """A recorded answer as a number, undoing the extractor's own packaging.

    A value past what JSON handles comfortably was recorded as
    ``{"type": "large_number", "value": "2.76e+30", "original": 2.76e+30}``.
    That is the recording tool's wrapper and not the game's answer, and left
    wrapped it makes every large number look like a disagreement -- 34 of them,
    on the first run that got far enough to notice.
    """
    if isinstance(value, dict):
        for key in ("original", "value"):
            if key in value:
                inside = value[key]
                try:
                    return float(inside)
                except (TypeError, ValueError):
                    return inside
    return value


def compare(expected: Any, got: Any) -> bool:
    """Whether this project's answer is the game's, allowing for float drift.

    Numeric strings count as numbers, because the game's own tables spell them
    that way and its own `==` compares them as numbers. Insisting on the type
    reported 67 differences that were `10` against `"10"`.
    """
    expected, got = unwrap(expected), unwrap(got)
    if isinstance(expected, bool) or isinstance(got, bool):
        return bool(expected) == bool(got)
    left, right = _numeric(expected), _numeric(got)
    if left is not None and right is not None:
        if math.isnan(left) and math.isnan(right):
            return True
        return abs(left - right) <= 1e-6 * max(1.0, abs(left), abs(right))
    return bool(expected == got)


def _numeric(value: Any) -> float | None:
    """A value as a number, or ``None`` when it is not one at all."""
    if isinstance(value, (int, float)) and not isinstance(value, bool):
        return float(value)
    if isinstance(value, str):
        try:
            return float(value)
        except ValueError:
            return None
    return None


@dataclasses.dataclass
class Verdicts:
    """How the recorded answers came out, split by what each outcome means."""

    agreed: list[str] = dataclasses.field(default_factory=list)
    #: name, the game's answer, this project's, and how many save reads it
    #: rests on.
    differed: list[tuple[str, Any, Any, int]] = dataclasses.field(default_factory=list)
    #: Ran, but only by making a number up somewhere. Not a check.
    invented: list[str] = dataclasses.field(default_factory=list)
    #: Could not be run, by reason.
    unrunnable: collections.Counter[str] = dataclasses.field(
        default_factory=collections.Counter
    )
    #: No rule of this project's has that name. The recording's own finding --
    #: see the report.
    no_rule: collections.Counter[str] = dataclasses.field(
        default_factory=collections.Counter
    )
    #: Recorded against a rule the three candidate builds disagree about.
    ambiguous: list[str] = dataclasses.field(default_factory=list)


def check(
    answers: list[Recorded], game: Game, rng: random.Random
) -> Verdicts:
    """Every recorded answer, against what the rule computes for the same call."""
    verdicts = Verdicts()
    for one in answers:
        name = f"{one.function}.{one.branch}"
        if game.branch(one.function, one.branch) is None:
            verdicts.no_rule[one.function] += 1
            continue
        if name in AMBIGUOUS:
            verdicts.ambiguous.append(one.name)
            continue
        try:
            got, invented, from_save = game.answer(
                one.function, one.branch, one.arguments, rng
            )
        except (Undecidable, Unsupported, RecursionError, TypeError, OverflowError) as problem:
            verdicts.unrunnable[str(problem)[:60]] += 1
            continue
        if invented:
            verdicts.invented.append(one.name)
        elif compare(one.result, got):
            verdicts.agreed.append(one.name)
        else:
            verdicts.differed.append((one.name, one.result, got, from_save))
    return verdicts


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--version", default="1.20b", help="Which build's tables.")
    parser.add_argument("--oracle", type=Path, default=paths.ORACLE_ROOT)
    parser.add_argument(
        "--save",
        type=Path,
        default=paths.SAVES_ROOT / "latest.json",
        help="The save the answers were recorded against.",
    )
    arguments = parser.parse_args()

    version = Version(arguments.version)
    save = load_save(arguments.save, version)
    print(f"save taken {taken_at(save.raw)}, server serving "
          f"GameVERSION {served_version(save.raw)}")
    answers = read_answers(arguments.oracle)
    print(f"{len(answers)} recorded calls parsed from {arguments.oracle}")

    game = Game(Decipherer(arguments.version, load_bundle().data), save, version)
    verdicts = check(answers, game, random.Random(20260829))

    print()
    print(f"  agreed with the game            : {len(verdicts.agreed)}")
    print(f"  disagreed                       : {len(verdicts.differed)}")
    for name, expected, got, from_save in verdicts.differed[:30]:
        rests = (
            f"rests on {from_save} save reads, so it is about this account at a "
            "moment"
            if from_save
            else "reads nothing from the save, so it should not move"
        )
        print(f"        {name}: the game says {expected!r}, we compute {got!r}"
              f"  ({rests})")
    print(f"  ran only by inventing a read    : {len(verdicts.invented)}")
    print(f"  could not be run                : {sum(verdicts.unrunnable.values())}")
    for reason, count in verdicts.unrunnable.most_common(10):
        print(f"        {count:4}  {reason}")
    print(f"  recorded against an ambiguous rule: {len(verdicts.ambiguous)}")
    print(f"  no rule of ours has that name   : {sum(verdicts.no_rule.values())}"
          f" across {len(verdicts.no_rule)} functions")
    for function, count in verdicts.no_rule.most_common(20):
        print(f"        {count:4}  {function}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
