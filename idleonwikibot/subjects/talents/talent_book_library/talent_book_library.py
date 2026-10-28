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
words.
"""

from __future__ import annotations

from typing import Any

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


def js_round(value: float) -> int:
    """``Math.round``: halves up."""
    return int(value + 0.5) if value >= 0 else -int(-value + 0.5)


class TalentBookLibrary(Subject):
    """The least and most Talent Book Library level, and what raises each."""

    place = Place("Talent Book Library")

    levels = Table("_no_rows", key="key", notes=False, values="level_values")

    def _no_rows(self) -> list[dict[str, Any]]:
        return []

    def _gem(self, index: int) -> Any:
        return next(one for one in self.source.repo(GemShopItemRepo).as_list if int(one.purchase_index or -1) == index)

    def _merit(self, shop: int, row: int) -> Any:
        return [one for one in self.source.repo(TaskShopUpgradeRepo).as_list if one.shop == shop][row]

    def _artifact(self, number: int) -> dict[str, Any]:
        one = self.source.repo(SailingArtifactRepo).as_list[number]
        tiers = 1 + sum(1 for name in TIERS if getattr(one, f"{name}_bonus", ""))
        return {"name": str(one.name), "each": float(one.qty_bonus), "times": tiers}

    def _winner(self, rules: TalentBookLevelsRecord) -> dict[str, Any]:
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
        parts = {
            "artifact": artifact["each"] * artifact["times"],
            "merit": min(winner.merit_most, float(merit.max_level) * float(merit.bonus_per_level)),
            "achievements": float(len(winner.achievements)),
            "set": float(held.bonus_value),
            "bundle": winner.bundle_each,
        }
        alone = winner.times * battles
        most = (alone * (1 + float(charm.bonus_value) / 100) * (1 + winner.gem_each * float(gem.max_purchases) / 100)
                * (1 + sum(parts.values()) / 100))
        return {"battles": battles, "alone": alone, "most": most, "charm": str(charm.name),
                "charm_bonus": float(charm.bonus_value), "gem": str(gem.shop_name),
                "gem_bonus": winner.gem_each * float(gem.max_purchases), "parts": parts}

    def level_values(self) -> dict[str, Any]:
        """Every figure the page writes."""
        rules = self.source.repo(TalentBookLevelFacts).row()
        if rules is None:
            return {}
        least, most = rules.least, rules.most
        bribe = self.source.repo(BribeRepo).as_list[least.bribe]
        gem = self._gem(least.gem)
        atom_top = atom_most(self.source)
        merit = self._merit(*most.merit)
        salt = self.source.repo(SaltLickRepo).as_list[most.salt]
        achievement = self.source.repo(AchievementRepo).as_list[most.achievement]
        artifact = self._artifact(most.artifact)
        winner = self._winner(rules)
        least_sources: dict[str, dict[str, Any]] = {
            "bribe": {"name": str(bribe.name), "each": float(bribe.amount), "times": 1},
            "gem": {"name": str(gem.shop_name), "each": least.gem_each, "times": int(gem.max_purchases)},
            "atom": {"each": 1.0, "times": atom_top},
        }
        most_sources: dict[str, dict[str, Any]] = {
            "merit": {"each": float(merit.bonus_per_level), "times": int(merit.max_level)},
            "salt": {"name": str(salt.display_name), "each": float(salt.base_bonus), "times": int(salt.max_level)},
            "achievement": {"name": str(achievement.name),
                            "each": min(most.achievement_most, most.achievement_each), "times": 1},
            "atom": {"each": most.atom_each, "times": 1},
            "artifact": artifact,
        }
        # The atom's level has no top where the atoms have none (a Menagerie boost's levels):
        # the least level is then given without it, the page adding the atom's level in words.
        least_total = least.base + sum(one["each"] * one["times"] for one in least_sources.values()
                                       if one["times"] is not None)
        most_total = most.base + sum(one["each"] * one["times"] for one in most_sources.values()) + winner["most"]
        return {
            "least": {"base": least.base, "sources": least_sources, "total": js_round(least_total)},
            "most": {"base": most.base, "sources": most_sources, "winner": winner, "total": js_round(most_total)},
        }
