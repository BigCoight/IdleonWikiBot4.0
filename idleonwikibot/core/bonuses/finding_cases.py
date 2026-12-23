"""The findings of the text against the code, as cases the game itself can be asked about.

A case file (``tests/fixtures/text_findings/``) names, for each finding, the slot that
turns the bonus on, the number the text is about, and what the text says must happen
to it. ``overrides/names/bonus_slots.toml`` says where an account holds each kind of
bonus. The proposed fixes stand beside the cases, as the code to replace and the code
to put there, so that each case is asked again of a bundle with every fix made.
"""

from __future__ import annotations

from collections.abc import Sequence
from pathlib import Path

from pydantic import BaseModel, ConfigDict, Field

from idleonwikibot.core.bonuses.property_run import Case, Given
from idleonwikibot.core.bonuses.text_properties import Kind, Property, Reading
from idleonwikibot.core.extract.game_values import Json
from idleonwikibot.core.extract.written_code import Fix, Written
from idleonwikibot.core.harness.loaded import Ask, Change
from idleonwikibot.models.overrides.names.bonus_slots import BonusSlot


class _Row(BaseModel):
    model_config = ConfigDict(extra="forbid")


class AskRow(_Row):
    function: str = ""
    arguments: tuple[int | str, ...] = ()
    held: tuple[int | str, ...] = ()
    #: A piece of the bundle's code in the short form. It must stand in the bundle.
    code: str = ""
    #: A sum of calls written for the case, in the same form: a figure the game shows. It need not stand there.
    formula: str = ""
    given: dict[str, Json] = Field(default_factory=dict)
    draws: int = 0
    #: Read the finished totals as the case left them, instead of having them worked out again.
    kept: bool = False


class FixRow(_Row):
    old: str
    new: str


class CaseRow(_Row):
    """One bonus. ``slot`` is a slot's name, the row's numbers and the level: ``vault 39 100``."""

    ids: tuple[str, ...]
    text: str
    measured: tuple[str, ...]
    slot: tuple[str, ...] = ()
    #: What both accounts hold beside it, in the same words.
    beside: tuple[str, ...] = ()
    #: The slot on the account without the bonus, where that is not an empty one (the level before).
    before: tuple[str, ...] = ()
    #: Companions, as the save lists them.
    companions: tuple[str, ...] = ()
    companions_before: tuple[str, ...] = ()
    #: The companions both accounts hold.
    companions_beside: tuple[str, ...] = ()
    #: A kind of property by its name, where no wording of the text gives it.
    rule: str = ""
    amount: float = 0
    shown: str = ""
    #: The last numbers the measured piece goes into, by question name.
    last: tuple[str, ...] = ()
    #: How the game goes on from the piece where no question can ask it: an event, a random draw.
    last_read: str = ""
    #: Another plain reading of the text that the game may follow, by its name, and the multiplier it comes to where the figure alone does not say.
    reading: str = ""
    reading_amount: float = 0
    bare_only: bool = False
    #: The proposed fix changes the text, not the code.
    text_fix: bool = False
    #: Whether the text is right as far as this case goes: a check of the check.
    right: bool = False
    why: str = ""

    @property
    def other_reading(self) -> Reading | None:
        return Reading[self.reading] if self.reading else None


class CaseFile(_Row):
    why: str = ""
    ask: dict[str, AskRow] = Field(default_factory=dict)
    fix: list[FixRow] = Field(default_factory=list)
    case: list[CaseRow] = Field(default_factory=list)


def read_cases(folder: Path) -> CaseFile:
    """Every case file of the folder as one.

    Raises:
        ValueError: If two files give one question's name to different questions.
    """
    whole = CaseFile()
    for path in sorted(folder.glob("*.json")):
        one = CaseFile.model_validate_json(path.read_text(encoding="utf-8"))
        for name, row in one.ask.items():
            if whole.ask.setdefault(name, row) != row:
                raise ValueError(f"{path.name}: {name} is another question in an earlier file")
        whole.fix.extend(one.fix)
        whole.case.extend(one.case)
    return whole


def questions(file: CaseFile, names: Sequence[str], written: Written, fixes: Sequence[Fix] = ()) -> list[Ask]:
    """The named questions in this build's letters, their own code fixed too where fixes are given."""
    found: list[Ask] = []
    for name in names:
        row = file.ask[name]
        code = written.place(row.code) if row.code else written.expand(row.formula)
        for one in fixes if row.code else ():
            code = code.replace(written.expand(one.old), written.expand(one.new))
        found.append(
            Ask(name, row.function, row.arguments, held=row.held, code=code, given=row.given, draws=row.draws,
                fresh=not row.kept)
        )
    # The first question that works the totals out again empties what a case left there.
    return [*(one for one in found if not one.fresh), *(one for one in found if one.fresh)]


class Slots:
    """The slot table, with the game's own letters for the rows it writes as letters."""

    def __init__(self, rows: Sequence[BonusSlot], letters: Sequence[str]) -> None:
        self._rows = {one.name: one for one in rows}
        self._letters = letters

    def changes(self, words: str, *, on: bool = True) -> tuple[Change, ...]:
        """What ``vault 39 100`` sets on the account, or, not ``on``, what stands there without it.

        Raises:
            ValueError: If the table has no such slot, or the words do not fill it.
        """
        name, *rest = words.split()
        row = self._rows.get(name)
        if row is None:
            raise ValueError(f"bonus_slots.toml has no slot {name!r}")
        if row.letters:
            held = "".join(self._letters[int(one)] for one in rest) if on else ""
            return (Change(tuple(row.path), held),)
        holes = [mark for mark in ("#", "##") if mark in row.path]
        numbers, level = rest[: len(holes)], rest[len(holes) :]
        if len(numbers) != len(holes) or len(level) != (1 if row.on is None else 0):
            raise ValueError(f"{words!r} does not fill the slot {name}: {row.path}")
        filled = tuple(_step(numbers[holes.index(step)]) if step in holes else step for step in row.path)
        value = row.off if not on else _level(level[0]) if row.on is None else row.on
        return (Change(filled, value),)

    def case(self, row: CaseRow) -> Case:
        shared = tuple(change for words in row.beside for change in self.changes(words))
        having = tuple(change for words in row.slot for change in self.changes(words))
        without = tuple(change for words in row.slot for change in self.changes(words, on=False))
        if row.before:
            without = tuple(change for words in row.before for change in self.changes(words))
        return Case(
            ", ".join(row.ids), row.text,
            Given(shared + without, row.companions_beside + row.companions_before),
            Given(shared + having, row.companions_beside + row.companions),
            row.measured, shown=row.shown, bare_only=row.bare_only, last=row.last,
            states=Property(Kind[row.rule], row.amount) if row.rule else None,
        )  # fmt: skip


def _step(word: str) -> int | str:
    """A step of a place: a number where the word is one, or a name."""
    try:
        return int(word)
    except ValueError:
        return word


def _level(word: str) -> int | float | str:
    """What a place holds: a level, or the name of a thing."""
    whole = _step(word)
    if isinstance(whole, int):
        return whole
    try:
        return float(word)
    except ValueError:
        return word
