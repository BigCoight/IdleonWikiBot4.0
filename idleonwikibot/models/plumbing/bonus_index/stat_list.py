"""A stat's bonus list: the bonuses that count wherever the stat does, its places, and how each stacks."""

from __future__ import annotations

from idleonwikibot.models._core.base import Model
from idleonwikibot.models.plumbing.bonus_index.stat_bonus import StatBonusPlace


class StatListGroup(Model):
    """A term of the formula that reads more than one bonus."""

    bonuses: list[str]
    #: The game's words for the key the term reads through another table; "" where it reads through none.
    words: str = ""


class StatListPlace(Model):
    """A place of the stat with something said there (``place``, as the formula's guards name it): the
    bonuses that count there, those of them that scale it by a percentage, and the named stats it reads there."""

    place: StatBonusPlace
    bonuses: list[str]
    percent: list[str] = []
    includes: list[str] = []


class StatList(Model):
    """One named stat's list, or a view of one stat's terms that count against some monsters only.

    ``stacks`` is None for a rule that only stores: its rows say what they raise, and a list draws
    no Stacks column. ``target_codes`` holds each bonus's target (``boss``) and ``raises`` what a
    stored bonus raises; ``only_target`` is the target a view is of.
    """

    name: str
    rule: str
    bonuses: list[str]
    includes: list[str]
    stacks: list[str] | None = None
    percent: list[str] = []
    groups: list[StatListGroup] = []
    place_rows: list[StatListPlace] = []
    target_codes: dict[str, str] = {}
    raises: dict[str, str] = {}
    only_target: str = ""

    class Meta:
        match_on = "name"
