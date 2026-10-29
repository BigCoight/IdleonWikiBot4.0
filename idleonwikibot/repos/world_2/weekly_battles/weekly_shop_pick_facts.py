"""Which Gold Food and Statue the Weekly Battles shop can sell, by progress."""

from __future__ import annotations

from idleonwikibot.core.extract.arithmetic import whole
from idleonwikibot.core.logic.run_rule import RuleRefused, run_rule
from idleonwikibot.facts.world_2.weekly_battles.weekly_shop_picks import WEEKLY_SHOP_PICKS
from idleonwikibot.models.world_2.weekly_battles.weekly_shop_pick import WeeklyShopPick
from idleonwikibot.repos._core.base import Repository
from idleonwikibot.repos._core.places import Place

#: How the pick's expressions name the week's seed and the progress level.
SEED, LEVEL = "this._GenINFO[37]", "DummyNumber2"


class WeeklyShopPickFacts(Repository[WeeklyShopPick]):
    """One row per prefix, progress level and item, keyed ``prefix:level:item``.

    **Every seed is run.** The seed is ``floor(seed * random())``, each of its
    values as likely, so an item's chance is the share of seeds whose pick
    names it.
    """
    place = Place("Weekly Battles")

    def build(self) -> None:
        fact = self.fact(WEEKLY_SHOP_PICKS)
        if fact is None:
            return
        seeds = int(fact.seed)
        levels = [(fact.default, None)] + [(one.level, one.map_) for one in fact.ladder]
        for prefix, expression in fact.picks.items():
            for level, map_at in levels:
                counts: dict[int, int] = {}
                try:
                    for seed in range(seeds):
                        pick = whole(run_rule(expression, bindings={SEED: seed, LEVEL: level}))
                        counts[pick] = counts.get(pick, 0) + 1
                except (RuleRefused, ValueError) as error:
                    self.refused(f"{WEEKLY_SHOP_PICKS.name} {prefix}", error)
                    break
                for pick, count in sorted(counts.items()):
                    item = f"{prefix}{pick}"
                    self.add(f"{prefix}:{level}:{item}", WeeklyShopPick(
                        prefix=prefix, level=level, map=map_at, item=item, chance=count / seeds))
