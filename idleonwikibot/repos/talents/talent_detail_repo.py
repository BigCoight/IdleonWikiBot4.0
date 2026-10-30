"""The talent table, in the order the game numbers them."""

from __future__ import annotations

from typing import Any

from idleonwikibot.models._core.common.scaling import Scaling
from idleonwikibot.models._core.plain_values import TextRows, Texts, values_of
from idleonwikibot.models._core.types import titlecase
from idleonwikibot.models.talents.talent_detail import (
    NO_FORMULA,
    TalentDetail,
)
from idleonwikibot.repos._core.base import Repository
from idleonwikibot.repos._core.declared_sections import Section, Value
from idleonwikibot.repos._core.overrides import load
from idleonwikibot.repos._core.places import Place


class TalentDetailRepo(Repository[TalentDetail]):
    """Every talent as the talent table has it, indexed by id.

    The attack moves and the enhancements are two other tables about the same
    talents, keyed by name and by id. `TalentRepo` joins all three; this is the
    one to read when the talent table alone is wanted.

    ``TalentIconNames`` is the English name list -- despite the name, it is what
    the game shows, and it is the list the icon numbering follows. Descriptions
    come from ``TalentDescriptions``, whose entries are four parallel lists.

    **Six names are spelled by hand.** `TitleText` uppercases every word, which
    is right for 347 of the 353 talents the wiki's class pages name and wrong
    for six -- a small word, an acronym, a letter after an apostrophe. The
    template writes `[[File:<name>.png]]`, so a name spelled the other way is a
    talent with no icon; `overrides/wiki/talent_names.toml` holds the six.

    **The second list is the talent's two scalings.** It holds
    ``[x1, x2, form1, y1, y2, form2]``, which is what a description means by
    *(Table 1)* and *(Table 2)*; against the wiki's hand-written parameters for
    every Barbarian talent it agrees **63 of 63**.
    """

    icon_names = Value(Texts, "TalentIconNames")
    descriptions = Section(TextRows, "TalentDescriptions")
    place = Place("Talents")

    def build(self) -> None:
        spelled = {
            str(one["ours"]): str(one["name"])
            for one in load("talent_names").get("talent", [])
        }
        names = self.icon_names.values
        details = values_of(self.descriptions)
        if len(details) != len(names):
            self.version.problem(
                f"TalentDescriptions has {len(details)} entries but TalentIconNames "
                f"has {len(names)}; descriptions may be misaligned."
            )
        for index, name in enumerate(names):
            detail: list[list[str]] = details[index] if index < len(details) else []
            scalings = _scalings(detail)
            self.add(
                str(index),
                TalentDetail(
                    id=index,
                    name=_spelled(name, spelled),
                    description=_line(detail, 0),
                    bonus=_line(detail, 2),
                    first=scalings["first"],
                    second=scalings["second"],
                ),
            )


def _spelled(raw: str, spelled: dict[str, str]) -> str:
    """A talent's name as the wiki writes it, where the two differ.

    Title-cased first, then corrected. The override is keyed by the title-cased
    spelling -- its ``ours`` field -- rather than by the game's, so an entry
    reads as the correction it is and a
    reader can see what would have been written instead.
    """
    derived = titlecase(raw)
    return spelled.get(derived, derived)


def _scalings(detail: Any) -> dict[str, Scaling | None]:
    """A talent's two scalings, read off the second parallel list.

    The list is ``[x1, x2, form1, y1, y2, form2]``. The game writes ``_`` for a
    number a talent does not have and ``txt`` for the function of a scaling
    that is not there, and both come back as None -- **a talent with one
    scaling and a talent whose second does nothing are different things.**
    """
    row = detail[1] if isinstance(detail, list) and len(detail) > 1 else []
    if not isinstance(row, list) or len(row) < 6:
        return {"first": None, "second": None}
    return {
        "first": _one(row[2], row[0], row[1]),
        "second": _one(row[5], row[3], row[4]),
    }


def _one(func: Any, x1: Any, x2: Any) -> Scaling | None:
    """One scaling, or None where the game says there is not one."""
    name = str(func)
    if not name or name == NO_FORMULA:
        return None
    return Scaling(func=name, x1=_number(x1), x2=_number(x2))


def _number(value: Any) -> float | None:
    """A coefficient, or None for the game's own blank.

    The game writes `.15` and `_`; the first is a number and the second is the
    absence of one, and neither is a nought.
    """
    text = str(value)
    if text == "_":
        return None
    try:
        return float(text)
    except ValueError:
        return None


def _line(detail: Any, at: int) -> str:
    """One of a talent's parallel single-item lists, or blank."""
    if not isinstance(detail, list) or at >= len(detail):
        return ""
    part = detail[at]
    if isinstance(part, list):
        return str(part[0]) if part else ""
    return str(part)
