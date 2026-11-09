"""``Module:TalentBookLibrary/data.json``: the least and most level of a Talent Book Library book.

`TalentBookLevelFacts` (the ``talent_book_levels`` fact) gives both formulas;
each source is drawn at its most from its own repository: the bribe
(`BribeRepo`), the gem shop purchase (`GemShopItemRepo`), the Oxygen atom
(`AtomColliderRepo`, its most level as the Atom Collider page computes it), the
merit (`TaskShopUpgradeRepo`), the Salt Lick upgrade (`SaltLickRepo`), the
achievement (`AchievementRepo`), the artifact (`SailingArtifactRepo`, its
main bonus at its highest tier) and the Summoning winner bonus: its battles'
sum (`SummoningBattleRepo`, the rifts left out as the game leaves them) times
the game's factor, alone and with every multiplier at its most (the Pristine
Charm, `SneakingItemRepo`; the gem purchase; the artifact; the merit; the two
achievements, each 1; the set, `EquipmentSetRepo`; the bundle). Each total is
the formula's, rounded as the game rounds it.

``Module:TalentBookLibrary`` writes one figure per call, into the page's own
words. The same figures are the ``max_levels`` entries ``least`` and ``most``
that ``Module:Max Level`` draws as tables (:func:`core.wiki.max_levels.counted_level`),
each source named by the bonus flow's grant for it (``minBookLv``, ``maxBookLv``).
"""

from __future__ import annotations

from collections import defaultdict
from typing import Any, NotRequired, TypedDict

from idleonwikibot.core.extract.evaluate_values import js_round
from idleonwikibot.core.wiki.max_levels import (
    Counted,
    CountedLevel,
    counted_level,
    grant_names,
)
from idleonwikibot.core.wiki.subject import Subject, Table
from idleonwikibot.facts.talents.talent_book_library.talent_book_levels import (
    TalentBookLevelsRecord,
)
from idleonwikibot.models.world_6.sneaking.sneaking_item import SneakingPristineCharm
from idleonwikibot.repos._core.places import Place
from idleonwikibot.repos.account.achievements.achievement_repo import AchievementRepo
from idleonwikibot.repos.account.gem_shop.gem_shop_item_repo import GemShopItemRepo
from idleonwikibot.repos.account.merit_shops.task_shop_upgrade_repo import (
    TaskShopUpgradeRepo,
)
from idleonwikibot.repos.items.equipment_sets.equipment_set_repo import EquipmentSetRepo
from idleonwikibot.repos.talents.talent_book_library.talent_book_level_facts import (
    TalentBookLevelFacts,
)
from idleonwikibot.repos.world_1.bribes.bribe_repo import BribeRepo
from idleonwikibot.repos.world_3.construction.salt_lick.salt_lick_repo import SaltLickRepo
from idleonwikibot.repos.world_5.sailing.artifacts.sailing_artifact_repo import (
    SailingArtifactRepo,
)
from idleonwikibot.repos.world_6.sneaking.sneaking_item_repo import SneakingItemRepo
from idleonwikibot.repos.world_6.summoning.summoning_battle_repo import (
    SummoningBattleRepo,
)
from idleonwikibot.subjects.world_3.atom_collider.atom_collider import _cap as atom_most

#: An artifact's tiers past the first, each multiplying its main bonus by one more.
TIERS = ("ancient", "eldritch", "sovereign", "omnipotent", "transcendent", "verisimilitude")


#: Each level's rule as the bonus flow names it, and the repository the flow draws each of its
#: sources from, by the source's key in ``level_values``.
DRAWN_BY = {
    "least": ("WorkbenchStuff.minBookLv", {"bribe": "BribeRepo", "gem": "GemShopItemRepo", "atom": "AtomColliderRepo"}),
    "most": ("WorkbenchStuff.maxBookLv", {
        "merit": "TaskShopUpgradeRepo", "salt": "SaltLickRepo", "achievement": "AchievementRepo",
        "atom": "AtomColliderRepo", "artifact": "SailingArtifactRepo", "winner": "SummoningWinBonusRepo"}),
}
#: What a time is for the sources not counted by their own level: the gem purchases, the artifact's tiers.
COUNTED_BY = defaultdict(str, {"gem": "purchase", "artifact": "whole"})


class Figure(TypedDict):
    """One source of a book level: what it adds each time, how many times at its most (None: no
    top), and its name where the page writes it."""

    each: float
    times: int | None
    name: NotRequired[str]


class Winner(TypedDict):
    """The Summoning winner bonus to the most level: its battles' sum, alone and with every
    multiplier at its most, and each multiplier."""

    battles: float
    alone: float
    most: float
    charm: str
    charm_bonus: float
    gem: str
    gem_bonus: float
    parts: dict[str, float]


class Least(TypedDict):
    """The least level: its base, each source, and the total."""

    base: float
    sources: dict[str, Figure]
    total: int


class Most(Least):
    """The most level, with the winner bonus besides its sources."""

    winner: Winner


class BookLevels(TypedDict, total=False):
    """Every figure the page writes; empty on a build without the levels."""

    least: Least
    most: Most


class TalentBookLibrary(Subject):
    """The least and most Talent Book Library level, and what raises each."""

    place = Place("Talent Book Library")

    levels = Table("_no_rows", key="key", notes=False, values="level_values")
    max_levels = Table("_no_rows", key="key", notes=False, values="max_level_values")

    def _no_rows(self) -> list[dict[str, Any]]:
        return []

    def _gem(self, index: int) -> Any:
        return next(one for one in self.source.repo(GemShopItemRepo).as_list if int(one.purchase_index or -1) == index)

    def _merit(self, shop: int, row: int) -> Any:
        return [one for one in self.source.repo(TaskShopUpgradeRepo).as_list if one.shop == shop][row]

    def _artifact(self, number: int) -> Figure:
        one = self.source.repo(SailingArtifactRepo).as_list[number]
        tiers = 1 + sum(1 for name in TIERS if getattr(one, f"{name}_bonus", ""))
        return Figure(name=str(one.name), each=float(one.qty_bonus), times=tiers)

    def _winner(self, rules: TalentBookLevelsRecord) -> Winner:
        winner = rules.winner
        battles = sum(float(one.win_bonus_value) for one in self.source.repo(SummoningBattleRepo).as_list
                      if int(one.win_bonus) - 1 == winner.bonus and not str(one.enemy_id).startswith("rift"))
        # ``PristineBon`` reads the charm's ``NjEQ`` row, ``NjTrP<n>``.
        charm = next(one for one in self.source.repo(SneakingItemRepo).as_list
                     if isinstance(one, SneakingPristineCharm) and one.internal_name == f"NjTrP{winner.charm}")
        gem = self._gem(winner.gem)
        artifact = self._artifact(winner.artifact)
        merit = self._merit(*winner.merit)
        held = next(one for one in self.source.repo(EquipmentSetRepo).as_list if one.name == winner.set)
        parts: dict[str, float] = {
            "artifact": artifact["each"] * (artifact["times"] or 1),
            "merit": min(winner.merit_most, float(merit.max_level) * float(merit.bonus_per_level)),
            "achievements": float(len(winner.achievements)),
            "set": float(held.bonus_value),
            "bundle": winner.bundle_each,
        }
        alone = winner.times * battles
        most = (alone * (1 + float(charm.bonus_value) / 100) * (1 + winner.gem_each * float(gem.max_purchases) / 100)
                * (1 + sum(parts.values()) / 100))
        return Winner(battles=battles, alone=alone, most=most, charm=str(charm.name),
                      charm_bonus=float(charm.bonus_value), gem=str(gem.shop_name),
                      gem_bonus=winner.gem_each * float(gem.max_purchases), parts=parts)

    def level_values(self) -> BookLevels:
        """Every figure the page writes."""
        rules = self.source.repo(TalentBookLevelFacts).row()
        if rules is None:
            return BookLevels()
        least, most = rules.least, rules.most
        bribe = self.source.repo(BribeRepo).as_list[least.bribe]
        gem = self._gem(least.gem)
        atom_top = atom_most(self.source)
        merit = self._merit(*most.merit)
        salt = self.source.repo(SaltLickRepo).as_list[most.salt]
        achievement = self.source.repo(AchievementRepo).as_list[most.achievement]
        artifact = self._artifact(most.artifact)
        winner = self._winner(rules)
        least_sources = {
            "bribe": Figure(name=str(bribe.name), each=float(bribe.amount), times=1),
            "gem": Figure(name=str(gem.shop_name), each=least.gem_each, times=int(gem.max_purchases)),
            "atom": Figure(each=1.0, times=atom_top),
        }
        most_sources = {
            "merit": Figure(each=float(merit.bonus_per_level), times=int(merit.max_level)),
            "salt": Figure(name=str(salt.display_name), each=float(salt.base_bonus), times=int(salt.max_level)),
            "achievement": Figure(name=str(achievement.name),
                                  each=min(most.achievement_most, most.achievement_each), times=1),
            "atom": Figure(each=most.atom_each, times=1),
            "artifact": artifact,
        }
        # The atom's level has no top where the atoms have none (a Menagerie boost's levels):
        # the least level is then given without it, the page adding the atom's level in words.
        least_total = least.base + sum(one["each"] * one["times"] for one in least_sources.values()
                                       if one["times"] is not None)
        most_total = most.base + sum(one["each"] * (one["times"] or 1) for one in most_sources.values()) + winner["most"]
        return BookLevels(
            least=Least(base=least.base, sources=least_sources, total=int(js_round(least_total))),
            most=Most(base=most.base, sources=most_sources, winner=winner, total=int(js_round(most_total))),
        )

    def max_level_values(self) -> dict[str, CountedLevel]:
        """The least and most book level as ``Module:Max Level`` entries."""
        figures = self.level_values()
        if "least" not in figures or "most" not in figures:
            return {}
        winner = {"winner": Figure(each=figures["most"]["winner"]["most"], times=1)}
        drawn: dict[str, CountedLevel] = {}
        for level, held in (("least", figures["least"]), ("most", figures["most"])):
            rule, drawn_by = DRAWN_BY[level]
            counted = {key: Counted(one["each"], one["times"], COUNTED_BY[key])
                       for key, one in {**held["sources"], **(winner if level == "most" else {})}.items()}
            drawn[level] = counted_level(grant_names(self.source, rule, drawn_by), held["base"], counted, held["total"])
        return drawn
