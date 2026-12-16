"""How a row gives its bonus: its face (name, words, curves, amounts), read by the bonus index.

A row model a stat's bonus is read from gives its face by its type: the common shape needs
nothing (a ``name`` field, ``BonusCurved.bonus_curve`` and a ``dollar_curve``); a row of another shape says it with a
``bonus_face(slot, text)`` method (`GivesBonus`), from its own typed fields.
"""

from __future__ import annotations

from collections.abc import Sequence
from typing import Protocol, runtime_checkable

from pydantic import BaseModel

from idleonwikibot.models._core.base import Model
from idleonwikibot.models._core.common.counted_curve import CountedCurve
from idleonwikibot.models._core.common.level_curve import BonusCurved, LevelCurve
from idleonwikibot.models._core.rule_price import RulePrice


class BonusFace(Model):
    """A bonus as its row gives it. Every mark of ``text`` is filled from these: ``{`` from
    ``curve`` (or ``fixed``, or ``tiers``), ``}`` from ``second_curve`` where the row has one,
    ``$`` from ``dollar_curve``, ``[`` from ``amount``, any mark of ``marks`` from its own curve."""

    #: The row's name; none where the row has none, and its key names it.
    name: str | None = None
    #: The effect's words, marks and all; "" takes the grant's.
    text: str = ""
    curve: CountedCurve | None = None
    second_curve: CountedCurve | None = None
    #: What ``{`` reads where it is not a fill (a gemstone's ``+``).
    brace: str = ""
    #: The amount at each tier, where it grows by tier and not by level.
    tiers: list[float] = []
    #: A fixed amount (no level); with ``fixed_raw`` both marks are the number as it is.
    fixed: float | None = None
    fixed_raw: bool = False
    #: The curve, or the game's formula on the level, each mark of the text fills from.
    marks: dict[str, LevelCurve | RulePrice] = {}
    dollar_curve: LevelCurve | None = None
    #: A fixed amount the game writes as ``[``.
    amount: float | None = None


@runtime_checkable
class GivesBonus(Protocol):
    """A row whose bonus face is not the common shape."""

    def bonus_face(self, slot: int | None, text: str) -> BonusFace: ...


@runtime_checkable
class DollarCurved(Protocol):
    """A row whose screen fills ``$`` from its level."""

    @property
    def dollar_curve(self) -> LevelCurve | None: ...


@runtime_checkable
class Named(Protocol):
    """A row with a name of its own."""

    @property
    def name(self) -> object: ...


def varying(curve: LevelCurve | None) -> LevelCurve | None:
    """``curve``; none for a constant, which a page writes as its number."""
    return None if curve is None or curve.kind == "constant" else curve


def counted(curve: LevelCurve | None, counter: str = "level", offset: int = 0) -> CountedCurve | None:
    """``curve`` growing with ``counter``; none for no curve or a constant, which a page writes as its number."""
    held = varying(curve)
    return None if held is None else CountedCurve(curve=held, counter=counter, offset=offset)


def without_marks(text: str, marks: str) -> str:
    """``text`` without the display marks ``marks`` (``&`` is the game's line break, read as a space)."""
    kept = "".join(" " if one == "&" else "" if one in marks else one for one in text)
    return " ".join(kept.split())


def cut_from(text: str, phrase: str) -> str:
    """``text`` up to ``phrase``, a line the screen fills from a save."""
    return text[:text.find(phrase)].rstrip(" @") if phrase in text else text


def face_of(row: BaseModel, slot: int | None, text: str) -> BonusFace:
    """``row``'s bonus face: its own (`GivesBonus`), else its name and its ``bonus_curve``."""
    if isinstance(row, GivesBonus):
        return row.bonus_face(slot, text)
    return BonusFace(name=str(row.name) if isinstance(row, Named) else None, text=text,
                     curve=counted(row.bonus_curve) if isinstance(row, BonusCurved) else None,
                     dollar_curve=varying(row.dollar_curve) if isinstance(row, DollarCurved) else None)


class _Valued(Protocol):
    @property
    def name(self) -> object: ...
    @property
    def bonus_value(self) -> float: ...


class _Amounted(Protocol):
    @property
    def name(self) -> object: ...
    @property
    def bonus_amount(self) -> float: ...


class _Bonused(Protocol):
    @property
    def bonus(self) -> float: ...


class _Curved(Protocol):
    @property
    def bonus_curve(self) -> LevelCurve | None: ...


class _Slotted(Protocol):
    @property
    def name(self) -> object: ...
    @property
    def bonuses(self) -> Sequence[_Curved]: ...


class GivesItsValue:
    """A row whose bonus is the fixed amount in its ``bonus_value`` (an equipment set, a pristine charm)."""

    def bonus_face(self: _Valued, slot: int | None, text: str) -> BonusFace:
        return BonusFace(name=str(self.name), text=text, fixed=self.bonus_value)


class GivesItsAmount:
    """A row whose bonus is the fixed amount in its ``bonus_amount`` (a jelly obstruction, a Minehead opponent)."""

    def bonus_face(self: _Amounted, slot: int | None, text: str) -> BonusFace:
        return BonusFace(name=str(self.name), text=text, fixed=self.bonus_amount)


class GivesItsBonus:
    """A row with no name of its own whose bonus is the fixed amount in its ``bonus`` (a ballot, a meritocracy bonus)."""

    def bonus_face(self: _Bonused, slot: int | None, text: str) -> BonusFace:
        return BonusFace(text=text, fixed=self.bonus)


class GivesASlotsCurve:
    """A row of several bonuses (``bonuses``), the slot a grant reads picking one's curve (a post office box,
    a spelunking chapter)."""

    def bonus_face(self: _Slotted, slot: int | None, text: str) -> BonusFace:
        return BonusFace(name=str(self.name), text=text, curve=counted(self.bonuses[slot or 0].bonus_curve))
