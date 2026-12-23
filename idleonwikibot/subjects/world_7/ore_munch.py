"""``Module:OreMunch/data.json``: the Ore Munchers, their foods and the EXP each rank takes.

- **Foods** (`OreMunchFoods`): each Ore Muncher's foods, with the bonus a level gives, the price of
  the next level as a formula on ``L`` (before the cost reductions a player owns), the rank the bonus
  needs and the item it is paid in. A food the game gives nothing yet is left out.
- **Munchers** (`OreMuncherRepo`): each Ore Muncher by its number from 0, with the name its
  picture spells.
- **Ranks** (`OreMuncherExpRepo`, sampled): the EXP each rank takes to reach the next, the same for
  every muncher, from rank 0 to 30.
- **EXP calculator** (`OreMuncherExpCalculatorRepo`): that EXP, the game's rule written in the rank.
"""

from __future__ import annotations

from idleonwikibot.core.wiki.calculator import CalculatorInput, RuleOutput
from idleonwikibot.core.wiki.row import Shown
from idleonwikibot.core.wiki.sampled import Sampled
from idleonwikibot.core.wiki.source import Source
from idleonwikibot.core.wiki.subject import Subject, Table, Values
from idleonwikibot.models.world_1.ore_muncher.ore_muncher import OreMuncherExpFormula
from idleonwikibot.overrides.constants import bot_parameter
from idleonwikibot.repos._core.places import Place
from idleonwikibot.repos.world_1.ore_muncher.ore_munch_food_rows import OreMunchFoods
from idleonwikibot.repos.world_1.ore_muncher.ore_muncher_repos import (
    OreMuncherExpCalculatorRepo,
    OreMuncherExpRepo,
    OreMuncherRepo,
)

#: The ranks the EXP table runs over; the calculator takes any rank.
RANKS = range(bot_parameter(31, why="how far the page's table runs (ranks 0 to 30), not a value of the game"))


class ExpCalculator(Shown[OreMuncherExpFormula]):
    """The rank EXP calculator as ``T.calculator`` draws it: a box for the rank, and the EXP the next
    rank takes, the bot's formula of the game's rule."""

    inputs: list[CalculatorInput]
    outputs: list[RuleOutput]

    @classmethod
    def of(cls, one: OreMuncherExpFormula, source: Source, **given: object) -> ExpCalculator:
        return super().of(one, source, inputs=[CalculatorInput(name="rank", label="Rank")],
                          outputs=[RuleOutput(id="rankExp", label="EXP to the next rank", formula=one.exp)], **given)


class OreMunch(Subject):
    """The Ore Munchers, their foods and their ranks' EXP, data only: ``Module:OreMunch`` lays them out."""

    place = Place("Ore Muncher")
    table_notes = False

    foods = Values(OreMunchFoods, group="muncher")
    munchers = Table(OreMuncherRepo, key="muncher", order="muncher", notes=False)
    ranks = Values(Sampled((OreMuncherExpRepo,), RANKS), key="key")
    exp_calculator = Values(OreMuncherExpCalculatorRepo, row=ExpCalculator)
