"""Every finding of the text against the code, run in the game itself, then again with the proposed fixes.

``python -m idleonwikibot.core.tools.checks.property_findings --version 1.27a``. The
cases are ``tests/fixtures/text_findings/``. Each is asked on the account that keeps
none of the save's systems and on the one that keeps all. ``--only 003,012-30``
asks only the cases whose finding starts so; ``--out`` writes the numbers as JSON.
"""

from __future__ import annotations

import argparse
import json
from collections.abc import Sequence
from dataclasses import dataclass, field, replace
from pathlib import Path

from idleonwikibot import paths
from idleonwikibot.core.bonuses.finding_cases import (
    CaseFile,
    CaseRow,
    Slots,
    questions,
    read_cases,
)
from idleonwikibot.core.bonuses.property_run import SYSTEMS, Finding, measure
from idleonwikibot.core.extract.written_code import Fix, Written
from idleonwikibot.core.harness.loaded import AT_ONCE, Account, Ask, LoadedGame
from idleonwikibot.core.tools.checks.harness_oracle import game_and_account
from idleonwikibot.models.overrides.names.bonus_slots import BonusSlotsFile
from idleonwikibot.repos._core.overrides.files import override_file

CASES = paths.REPO_ROOT / "tests" / "fixtures" / "text_findings"


@dataclass(slots=True)
class Told:
    """One case's numbers: as the game is, and with the fixes."""

    row: CaseRow
    now: list[Finding] = field(default_factory=list)
    fixed: list[Finding] = field(default_factory=list)
    failed: list[str] = field(default_factory=list)
    #: Why a last number could not be asked. It settles nothing about the piece.
    last_failed: list[str] = field(default_factory=list)

    @property
    def verdict(self) -> str:
        if self.failed or not self.now:
            return "cannot be run"
        now, fixed = _judged(self._piece(self.now)), _judged(self._piece(self.fixed))
        if not any(one.problem for one in now):
            return "holds"
        if self.row.text_fix:
            return "breaks, the text is to change"
        if self.on_other_reading:
            return "breaks on one reading of the text, holds on another"
        if all(one.without == one.having for one in (*self.now, *self.fixed)):
            return "moves nothing, so the case or the bonus is not on"
        return "breaks, holds with the fix" if not any(one.problem for one in fixed) else "breaks, and with the fix"

    def _piece(self, found: Sequence[Finding]) -> list[Finding]:
        return [one for one in found if one.measured in self.row.measured]

    @property
    def on_other_reading(self) -> bool:
        """Whether every number that breaks the text as the case reads it is right on the other reading the case names."""
        reading = self.row.other_reading
        broken = [one for one in _judged(self._piece(self.now)) if one.problem]
        return reading is not None and all(
            one.stated is not None and reading.holds(one.stated, one.without, one.having, self.row.reading_amount)
            for one in broken
        )

    @property
    def reaches(self) -> bool | None:
        """Whether the bonus moves a last number, in the game or with the fix; None where the case names none that has a value.

        A bonus that does nothing as the game is moves it only with the fix.
        """
        asked = [one for one in (*self.now, *self.fixed) if one.measured in self.row.last and (one.without or one.having)]
        return any(one.without != one.having for one in asked) if asked else None


def _judged(found: Sequence[Finding]) -> list[Finding]:
    """The accounts that say something: one whose number is 0 with the bonus and without it does not, beside one that has a number."""
    return [one for one in found if one.without or one.having] or list(found)


def tell(game: LoadedGame, fixed: LoadedGame | None, account: Account, file: CaseFile, rows: Sequence[CaseRow]) -> list[Told]:
    """Each case on the bare and the full account."""
    [answers] = game.ask([account], [Ask("letters", held=("Number2Letter",))])
    letters = answers["letters"].value
    slots = Slots(override_file(BonusSlotsFile).slot, [str(one) for one in letters] if isinstance(letters, list) else [])
    cases = [slots.case(row) for row in rows]
    told = {case.name: Told(row) for case, row in zip(cases, rows, strict=True)}
    names = list({name: None for row in rows for name in (*row.measured, *row.last, row.shown) if name})
    fixes = [Fix(one.old, one.new) for one in file.fix]
    written = Written(game.source.decode("utf-8"))
    for one, made in ((game, []), (fixed, fixes)):
        if one is None:
            continue
        which = "fixed" if made else "now"
        found, failed = measure(one, account, cases, questions(file, names, written, made), [(), tuple(SYSTEMS)])
        for each in found:
            row = told[each.case.name]
            (row.fixed if made else row.now).append(each)
        for line in failed:
            row = told[next(name for name in told if line.startswith(name + ", "))]
            of_last = any(f" systems, {name}: " in line for name in row.row.last)
            (row.last_failed if of_last else row.failed).append(f"{which}: {line}")
    return list(told.values())


REACHES = {True: "the bonus reaches it", False: "the bonus does not reach it", None: "not asked"}


def lines(one: Told) -> list[str]:
    said = [f"{one.verdict}{' AS KNOWN' if one.row.right and one.verdict == 'holds' else ''}: {', '.join(one.row.ids)}: {one.row.text}"]
    for which, found in (("now", one.now), ("fixed", one.fixed)):
        said += [
            f"    {which}, {'full' if each.kept else 'bare'}, {each.measured}: {each.without:.7g} to {each.having:.7g}"
            f"{f' ({each.having / each.without:.5g}x)' if each.without else ''}{'  ' + each.problem if each.problem else ''}"
            for each in found
        ]
    if one.row.last or one.row.last_read:
        said.append(f"    the last number: {REACHES[one.reaches]}{'; ' + one.row.last_read if one.row.last_read else ''}")
    return said + [f"    failed, {line}" for line in (*one.failed, *one.last_failed)]


def as_rows(told: Sequence[Told]) -> list[dict[str, object]]:
    def numbers(found: Sequence[Finding]) -> list[dict[str, object]]:
        return [
            {"account": "full" if one.kept else "bare", "measured": one.measured, "without": one.without,
             "having": one.having, "problem": one.problem}
            for one in found
        ]  # fmt: skip

    return [
        {"ids": list(one.row.ids), "text": one.row.text, "verdict": one.verdict,
         "reading": one.row.other_reading.value if one.on_other_reading and one.row.other_reading else "", "last": list(one.row.last), "last_read": one.row.last_read, "reaches": one.reaches, "now": numbers(one.now),
         "fixed": numbers(one.fixed), "failed": one.failed, "last_failed": one.last_failed, "why": one.row.why}
        for one in told
    ]  # fmt: skip


class _Options(argparse.Namespace):
    version: str = "1.27a"
    only: str = ""
    now_only: bool = False
    at_once: int = AT_ONCE
    out: Path | None = None


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--version")
    parser.add_argument("--only", help="Start of the findings' numbers, by comma.")
    parser.add_argument("--now-only", action="store_true", help="Leave the fixed bundle out.")
    parser.add_argument("--at-once", type=int, help="How many games run at once, about 1 GB each.")
    parser.add_argument("--out", type=Path)
    options = parser.parse_args(namespace=_Options())
    file = read_cases(CASES)
    starts = tuple(options.only.split(","))
    rows = [one for one in file.case if any(ID.startswith(starts) for ID in one.ids)]
    game, account = game_and_account(options.version)
    game.at_once = options.at_once
    # The first character stands in a cave where the game puts a fixed drop rate in place of the account's.
    account = replace(account, who=1)
    fixed = None if options.now_only else game.fixed([Fix(one.old, one.new) for one in file.fix])
    told = tell(game, fixed, account, file, rows)
    for one in told:
        print("\n".join(lines(one)))
    if options.out:
        options.out.write_text(json.dumps(as_rows(told), ensure_ascii=False, indent=1), encoding="utf-8")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
