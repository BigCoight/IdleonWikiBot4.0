"""Each bonus of the gold ball shop as the shop shows it: its text read for its mark, its curve, its
last gold ball level, the shop's top, and its earlier wordings."""

from __future__ import annotations

from idleonwikibot.models._core.common.level_curve import LevelCurve
from idleonwikibot.models._core.text_marks import leading_mark
from idleonwikibot.models.world_2.arcade.arcade_shop_bonus import (
    ArcadeRewording,
    ArcadeShopBonus,
)
from idleonwikibot.repos._core.base import Repository
from idleonwikibot.repos._core.earlier_values import earlier_values
from idleonwikibot.repos._core.places import Place
from idleonwikibot.repos.world_2.arcade.arcade_bonus_repo import ArcadeBonusRepo
from idleonwikibot.repos.world_2.arcade.arcade_level_step_repo import ArcadeLevelStepRepo
from idleonwikibot.repos.world_2.arcade.arcade_overrides import arcade_rotations


class ArcadeShopBonusRepo(Repository[ArcadeShopBonus]):
    """Each bonus of the gold ball shop, keyed by its row in ``ArcadeShopInfo``.

    The last gold ball level is the level under the first one past the gold balls
    (`ArcadeLevelStepRepo`): the first level ``ArcadeCost`` prices on its own. **A build whose
    steps are missing is a problem**, which holds the page.
    """

    place = Place("Arcade")

    bonuses: ArcadeBonusRepo
    steps: ArcadeLevelStepRepo

    def build(self) -> None:
        steps = self.steps.as_list
        if not steps:
            self.version.problem("ArcadeLevelStepRepo holds no level past the gold balls")
            return
        gold, top = steps[0].level - 1, steps[-1]
        earlier = earlier_values(self.version, ArcadeBonusRepo, "effect", arcade_rotations())
        for index, (key, one) in enumerate(self.bonuses.items()):
            effect = str(one.effect)
            said, unit = leading_mark(effect)
            self.add(str(index), ArcadeShopBonus(
                index=index, order=index + 1, effect=effect, bonus=said, unit=unit, curve=LevelCurve.of(one.scaling),
                max_level=gold, top_level=top.level,
                history=[ArcadeRewording.of(held) for held in earlier.get(key, [])],
            ))
