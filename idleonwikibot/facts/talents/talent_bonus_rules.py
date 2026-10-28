"""What the game's code does with a talent's bonuses beyond its formula: bounds, buff times and casts.

Three kinds of rule, each read wherever the bundle writes it:

- **Bounds**: a bonus read inside ``Math.min(n, ...)`` or ``Math.max(n, ...)``, alone or as a
  multiplier ``1 + bonus / 100``::

      Math.min(4, GetTalentNumber(2, 483))                       # bonus 2 at most 4
      Math.min(1.012, 1 + GetTalentNumber(1, 59) / 100)           # bonus 1 at most 1.2

  A bound is kept only where every read of that bonus carries the same one (a read only compared,
  ``0 < bonus``, takes no value and is not counted); a bonus read bare somewhere else is not
  bounded there, and is listed in ``partial``.
- **Buff times**: ``AddBuffType(t, seconds)``, a fixed number of seconds, the talent's own bonus,
  or a number raised by another talent's bonus in percent (a talent started with different times
  in different places is listed in ``mixed_buffs``)::

      AddBuffType(318, 360)
      AddBuffType(302, Math.ceil(30 * (1 + GetTalentNumber(1, 424) / 100)))

- **Casts**: a talent whose cast picks another talent's attack by chance, in ``if (t == e)``::

      .45 > c.randomFloat() ? CastAttackofID1(451) : .6 > c.randomFloat() ? CastAttackofID1(466)
          : CastAttackofID1(467)

  read as each attack and the chance it is picked (0.45, 0.55 x 0.6, the rest).
"""

from __future__ import annotations

from typing import NotRequired, TypedDict

from idleonwikibot.core.extract.facts import WHOLE_FILE, Fact
from idleonwikibot.facts.talents.talent_bonus_reader import TalentBonusRules
from idleonwikibot.models._core.base import Model
from idleonwikibot.repos._core.places import Place


class BoundRow(TypedDict):
    """One of ``TalentBonusRulesRecord.bounds``."""

    bonus: int
    most: NotRequired[int | float]
    least: NotRequired[int | float]


class BuffRow(TypedDict):
    """One of ``TalentBonusRulesRecord.buffs``."""

    bonus: NotRequired[int]
    seconds: NotRequired[int | float]
    raised_by: NotRequired[int]
    raised_bonus: NotRequired[int]


class CastRow(TypedDict):
    """One of ``TalentBonusRulesRecord.casts``."""

    talent: int
    chance: int | float

class TalentBonusRulesRecord(Model):
    """The ``talent_bonus_rules`` record, each part keyed by the talent's id."""

    bounds: dict[str, list[BoundRow]]
    #: Bonuses bounded in some reads and not in others, as ``talent:bonus``.
    partial: list[str]
    buffs: dict[str, BuffRow]
    #: Talents whose buff is started with different times in different places.
    mixed_buffs: list[str]
    casts: dict[str, list[CastRow]]


TALENT_BONUS_RULES = Fact(
    name="talent_bonus_rules",
    at=WHOLE_FILE,
    about="the bounds the code puts on talents' bonuses, their buffs' times and the attacks a cast picks",
    read=TalentBonusRules(),
    gives=TalentBonusRulesRecord,
    place=Place("Talents"),
)
