"""Which of the game's caps a player meets: each cap on a bonus beside the most its bonuses reach.

A bonus's most is its curve's at its most levels (a decaying curve's top), its fixed amount or its
highest tier's, times its system's doubler where it has one: a bubble's is the multiplier of a Prisma
Bubble. A term that reads a level rather than the bonus (a card's stars, a purchase count) is measured
in levels. A cap is

- ``met``: the bonus passes it alone, or the bonuses sharing it do together;
- ``matched``: they come to it exactly, so nothing is lost;
- ``short``: they never come to it;
- ``open``: a bonus it counts has no most the game's rows say, and the rest do not pass it.
"""

from __future__ import annotations

import math
from collections.abc import Iterable
from dataclasses import dataclass
from enum import StrEnum
from functools import cached_property

from idleonwikibot.core.bonuses.caps import amount_at
from idleonwikibot.core.logic.term_names import called_row
from idleonwikibot.models._core.bonus_face import BonusFace, face_of
from idleonwikibot.models._core.common.counted_curve import CountedCurve
from idleonwikibot.models._core.common.level_curve import LevelCurve
from idleonwikibot.models._core.units import Percent
from idleonwikibot.models.plumbing.bonus_index.bonus_cap import BonusCap, CappedBonus
from idleonwikibot.models.plumbing.bonus_index.stat_bonus import StatBonusGrant
from idleonwikibot.overrides.constants import bot_parameter
from idleonwikibot.repos._core.base import AnyRepository
from idleonwikibot.repos._core.registry import all_repositories
from idleonwikibot.repos.account.pets.companion_repo import CompanionRepo
from idleonwikibot.repos.cards.card_repo import CardRepo
from idleonwikibot.repos.plumbing.bonus_index.bonus_cap_repo import BonusCapRepo
from idleonwikibot.repos.plumbing.bonus_index.stat_bonus_repo import StatBonusRepo
from idleonwikibot.repos.talents.talent_book_library.talent_book_repo import (
    TalentBookRepo,
)
from idleonwikibot.repos.talents.talent_repo import TalentRepo
from idleonwikibot.repos.world_2.alchemy.alchemy_bubbles.alchemy_bubble_repo import (
    VIALS,
    AlchemyBubbleRepo,
)
from idleonwikibot.repos.world_6.tesseract.tesseract_rules_repo import TesseractRulesRepo
from idleonwikibot.views.most_levels import most_levels
from idleonwikibot.views.upgrade_cap_parts import Repositories
from idleonwikibot.views.upgrade_caps import Doubling, doubling

#: How near the most of a bonus must come to its cap to match it, as a share of the cap.
SAME = bot_parameter(1e-6, why="a float's rounding on a solved amount")

#: The most stars a card reaches.
CARD_STARS = bot_parameter(7, why="CardLv counts 4 stars and one each for ruby, 6-star and the seventh tier")

#: What multiplies a bubble's bonus, as the wiki names it, and the stat that adds to its multiplier.
PRISMA, PRISMA_STAT = "Prisma Bubble", "ArcaneType.PrismaBonusMult"


class Meets(StrEnum):
    """How a cap stands to the most its bonuses reach."""

    Met = "met"
    Matched = "matched"
    Short = "short"
    Open = "open"


@dataclass(frozen=True, slots=True)
class Reached:
    """One bonus of a cap, with the most it reaches undoubled in the units the cap counts it in (None where
    no row says) and the doubler that takes it further."""

    bonus: CappedBonus
    most: float | None
    doubler: Doubling | None = None

    def share(self, doubled: bool) -> float | None:
        """How much of the cap the bonus fills at its most, its doubler counted or not; None where that is not known."""
        if self.bonus.counted is None:
            return 0.0
        if self.most is None:
            return None
        return self.most * (self.doubler.times if doubled and self.doubler is not None else 1.0) / self.bonus.counted


@dataclass(frozen=True, slots=True)
class MetCap:
    """One cap and how its bonuses stand to it, with their doublers and without."""

    cap: BonusCap
    reached: tuple[Reached, ...]

    @property
    def meets(self) -> Meets:
        """How the bonuses stand to the cap, each with its doubler."""
        return _meets(one.share(doubled=True) for one in self.reached)

    @property
    def needs_doubler(self) -> bool:
        """Whether the cap is met only with a doubler."""
        return self.meets is Meets.Met and _meets(one.share(doubled=False) for one in self.reached) is not Meets.Met


def _curve_most(curve: LevelCurve, levels: float | None) -> float | None:
    if curve.kind == "decay":
        return curve.base + curve.x1
    if curve.kind == "decayMulti":
        return 1 + curve.x1
    if curve.kind == "constant":
        return curve.base
    return None if levels is None or curve.kind == "formula" else curve.at(levels)


def _curve_of(face: BonusFace, slot: int | None) -> CountedCurve | None:
    """The curve of a row's effect: its second's (``slot`` 1) where the row has one."""
    return face.second_curve if slot == 1 and face.second_curve is not None else face.curve


def _face_most(face: BonusFace, slot: int | None, levels: float | None) -> float | None:
    """The most a row's bonus gives; its second effect's (``slot`` 1) by its second curve."""
    if face.fixed is not None:
        return face.fixed
    curve = _curve_of(face, slot)
    if curve is not None:
        return _curve_most(curve.curve, levels)
    return max(face.tiers) if face.tiers else levels


class Rows:
    """The build's rows, by repository name."""

    def __init__(self, source: Repositories) -> None:
        self.source = source
        self.classes: dict[str, type[AnyRepository]] = {one.__name__: one for one in all_repositories()}

    @cached_property
    def prisma(self) -> Doubling | None:
        """What a Prisma Bubble multiplies a bubble's bonus by, at the most the game's rows say."""
        rules = self.source.repo(TesseractRulesRepo).as_list
        stat = self.source.repo(StatBonusRepo).get(PRISMA_STAT)
        if not rules or stat is None:
            return None
        found = (self.reached(CappedBonus(grant=grant)) for grant in stat.grants)
        added = sum(one.most * one.bonus.grant.scale * (one.doubler.times if one.doubler else 1.0)
                    for one in found if one.most is not None)
        base, most = rules[0].prisma_mult_base, rules[0].prisma_mult_cap
        return Doubling(PRISMA, min(most, base + Percent.to_fraction(added)))

    def _levels(self, held: AnyRepository, grant: StatBonusGrant) -> float | None:
        """The most levels of the row ``grant`` reads: a card's stars, a talent's highest book."""
        if grant.repository == CardRepo.__name__:
            return CARD_STARS
        if grant.repository == TalentRepo.__name__:
            books = self.source.repo(TalentBookRepo).get(grant.key)
            return None if books is None else books.max_level
        return most_levels(held, grant.key)

    def _doubler(self, grant: StatBonusGrant) -> Doubling | None:
        if grant.repository == AlchemyBubbleRepo.__name__:
            bubbles = self.source.repo(AlchemyBubbleRepo)
            bubble = bubbles.get(grant.key)
            return self.prisma if bubble is not None and bubble.cauldron in bubbles.groups()[:VIALS] else None
        call = called_row(grant.term)
        return None if call is None else doubling(self.source, call.block, call.key, call.number)

    def reached(self, bonus: CappedBonus) -> Reached:
        """The most ``bonus`` reaches, and the doubler that takes it further."""
        grant = bonus.grant
        held = self.source.repo(self.classes[grant.repository]) if grant.repository in self.classes else None
        row = None if held is None else held.get(grant.key)
        if held is None or row is None:
            return Reached(bonus, None)
        pet = self.source.repo(CompanionRepo).get(grant.key) if grant.repository == CompanionRepo.__name__ else None
        if pet is not None:
            return Reached(bonus, pet.most_bonus if grant.term.startswith("Companions(") else None)
        levels = self._levels(held, grant)
        if grant.term.startswith("save.") or "'CardLv'" in grant.term:
            return Reached(bonus, levels)
        return Reached(bonus, _face_most(face_of(row, grant.slot, grant.text), grant.slot, levels), self._doubler(grant))

    def name(self, repository: str, key: str) -> str | None:
        """The name of a row by its repository's name and its key; None where the build has no such row."""
        row = self.source.repo(self.classes[repository]).get(key) if repository in self.classes else None
        return None if row is None else face_of(row, None, "").name or key

    def met(self, cap: BonusCap) -> MetCap:
        """``cap``, with how its bonuses stand to it."""
        return MetCap(cap, tuple(self.reached(one) for one in cap.bonuses))

    def level(self, one: Reached) -> int | None:
        """The level at which the bonus meets its cap; None where no curve of its own level does."""
        grant, counted = one.bonus.grant, one.bonus.counted
        row = self.source.repo(self.classes[grant.repository]).get(grant.key)
        curve = None if row is None else _curve_of(face_of(row, grant.slot, grant.text), grant.slot)
        amount = None if curve is None or counted is None else amount_at(curve.curve.at, "min", counted * (1 - SAME))
        return None if amount is None else math.ceil(amount * (1 - SAME))


def _meets(shares: Iterable[float | None]) -> Meets:
    held = list(shares)
    known = sum(one for one in held if one is not None)
    if known > 1 + SAME:
        return Meets.Met
    if None in held:
        return Meets.Open
    return Meets.Matched if known >= 1 - SAME else Meets.Short


def met_caps(source: Repositories) -> list[MetCap]:
    """Every cap of the build, with how its bonuses stand to it."""
    rows = Rows(source)
    return [rows.met(cap) for cap in source.repo(BonusCapRepo).as_list]


def caps_by_row(source: Repositories) -> dict[str, list[str]]:
    """The caps the build's code puts on each bonus, met or not, by ``<repository>|<key>``."""
    found: dict[str, dict[str, None]] = {}
    for cap in source.repo(BonusCapRepo).as_list:
        for one in cap.bonuses:
            found.setdefault(f"{one.grant.repository}|{one.grant.key}", {})[cap.render()] = None
    return {row: [*caps] for row, caps in found.items()}
