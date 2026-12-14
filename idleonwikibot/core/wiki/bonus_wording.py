"""A bonus row's words as a list draws them: the screen's save-filled phrases cut, and the
wiki's own words where the screen draws none (``bonus_systems.toml``'s ``[[wording]]``)."""

from __future__ import annotations

from collections import Counter
from collections.abc import Mapping, Sequence
from dataclasses import dataclass

from idleonwikibot.core.extract.game_values import Json, JsonLike, is_entry
from idleonwikibot.core.wiki.cost_formula import folded
from idleonwikibot.core.wiki.curves import PerLevel, curve
from idleonwikibot.models._core.common.level_curve import LevelCurve
from idleonwikibot.models.overrides.wiki.bonus_systems import BonusSystemsFile
from idleonwikibot.repos._core.overrides.files import override_file


def cut(text: str, phrases: str) -> str:
    """``text`` up to the first of ``phrases`` (split by ``|``, in any case), its trailing
    ``@`` and spaces dropped; whole where none is in it."""
    lowered = text.lower()
    found = [lowered.find(one.strip().lower()) for one in phrases.split("|") if one.strip()]
    found = [at for at in found if at >= 0]
    return text[:min(found)].rstrip(" @") if found else text


@dataclass(frozen=True, slots=True)
class Wording:
    """The wiki's words for the rows of one repository whose screen draws none: the rows
    ``where`` names (a top-level ``field=value``, several split by commas), their text, what their curve
    grows with, and the count they are fixed at where they are a switch."""

    repository: str
    where: str
    text: str
    counter: str = ""
    at: float | None = None

    def matches(self, row: Mapping[str, JsonLike]) -> bool:
        """Whether the row holds every ``field=value`` of ``where``."""
        tests = [one.strip().partition("=") for one in self.where.split(",")]
        return all(str(row.get(field)) == value for field, _, value in tests)


def wordings() -> tuple[Wording, ...]:
    """Every ``[[wording]]`` entry."""
    return tuple(Wording(one.repository, one.where, one.text, one.counter, one.at)
                 for one in override_file(BonusSystemsFile).wording)


def wording_for(repository: str, row: Mapping[str, JsonLike]) -> Wording | None:
    """The wiki's words for one row, where an entry names it."""
    return next((one for one in wordings() if one.repository == repository and one.matches(row)), None)


def _counting(made: PerLevel, counter: str) -> PerLevel:
    """``made`` growing with ``counter``."""
    return curve(made.kind, per=made.per, base=made.base, x1=made.x1, x2=made.x2, every=made.every,
                 offset=made.offset, counter=counter, round=made.round, formula=made.formula)


def formula_field(repository: str) -> str | None:
    """The field holding a repository's rows' rule as a calculator formula (a ``[[system]]``'s
    ``formula``), or None."""
    return next((one.formula for one in override_file(BonusSystemsFile).system if one.repository == repository), None)


def reads_save(repository: str) -> bool:
    """Whether the repository's bonus mark is the player's own save, not a curve of the row."""
    return any(one.reads_save for one in override_file(BonusSystemsFile).system if one.repository == repository)


def worded(repository: str, row: Mapping[str, JsonLike], text: str, made: PerLevel | None, curve_field: str,
           cut_from: str = "") -> tuple[str, PerLevel | None, dict[str, Json]]:
    """The row's text and curve as a list draws them, and the fields the row gains.

    A row with no curve whose :func:`formula_field` holds its rule takes that as a ``formula``
    curve. The text is cut at ``cut_from``'s phrases. Where an entry names the row, the curve
    counts what its ``counter`` names, and the game's ``]`` (the count the screen draws) is that
    counter, named. Where the text is then empty, it is the entry's: the wiki's words, and the
    row gains ``wording`` ``bot``; a switch (``at``) is ``fixed`` at its curve's value there.
    """
    field = formula_field(repository)
    rule = row.get(field) if field else None
    if made is None and isinstance(rule, str) and rule:
        made = curve("formula", formula=folded(rule))
    if cut_from:
        text = cut(text, cut_from)
    found = wording_for(repository, row)
    if found is None:
        return text, made, {}
    if text or not found.text:
        if made is not None and found.counter:
            made = _counting(made, found.counter)
        return (text.replace(COUNT, f"({found.counter})") if found.counter else text), made, {}
    held = row.get(curve_field) if curve_field else None
    if found.at is not None and is_entry(held):
        return found.text, None, {"wording": "bot", "fixed": LevelCurve.from_entry(held).at(found.at)}
    if made is not None and found.counter:
        made = _counting(made, found.counter)
    return found.text, made, {"wording": "bot"}


#: The game's mark for the count a screen draws in a line beside the value.
COUNT = "]"


#: What fills each of the game's marks in a row's text, as Module:Bonuses fills them: the fields
#: of the row any one of which writes it.
FILLED_BY: dict[str, tuple[str, ...]] = {
    "{": ("curve", "tiers", "brace", "fixed", "readsSave"),
    "}": ("curve", "secondCurve", "fixed", "readsSave"),
    "$": ("dollarCurve",),
}


def unwritten(entry: Mapping[str, JsonLike]) -> str | None:
    """What a list would draw wrong of one row: ``no text``, a mark no field fills
    (``unfilled``), or None."""
    text = entry.get("text")
    if not isinstance(text, str) or not text:
        return "no text"
    marks = entry.get("marks")
    held: Mapping[str, JsonLike] = marks if is_entry(marks) else {}
    for mark, fields in FILLED_BY.items():
        if mark in text and mark not in held and not any(field in entry for field in fields):
            return "unfilled"
    return None


def unwritten_by_system(entries: Sequence[Mapping[str, JsonLike]]) -> dict[str, Counter[str]]:
    """How many rows of each system :func:`unwritten` finds, by what it finds."""
    found: dict[str, Counter[str]] = {}
    for entry in entries:
        kind = unwritten(entry)
        if kind is not None:
            found.setdefault(str(entry.get("system")), Counter())[kind] += 1
    return found
