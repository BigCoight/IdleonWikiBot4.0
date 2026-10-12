"""How Gaming's upgrade shops price and pay out, as ``_customBlock_GamingStatType`` computes them.

Each is one branch of the block, on the upgrade's ``t`` and its level in the save:

    ImportItemBonus / ImportItemCOST   an import's bonus and its next level's bit cost
    AcornShopBonus / AcornShopCost     the Autumn Squirrel's acorn upgrades
    RatShopBonuses / RatShopCost       King Rat of Olde's upgrades, bought with King Tokens
    SproutGrowthCHANCEperMUT           the evolution chance the Mutate upgrade gives
    MutateUpgCosts                     the Mutate upgrade's next level's bit cost
    LogGameMulti                       the Bog Log's bit multiplier by the highest round

``repos.world5.gaming_shop_upgrade_repo`` writes each as a formula of the level, with the
words the screen draws it with (``gaming_shop_texts``).
"""

from __future__ import annotations

from typing import Any

from idleonwikibot.core.extract.facts import WHOLE_FILE, Fact, FactNotFound, Record
from idleonwikibot.core.extract.rule_expressions import rules_fact
from idleonwikibot.facts.shapes.anchors import Literal
from idleonwikibot.facts.shapes.holes import Code, Text, Words
from idleonwikibot.facts.shapes.pieces import Pieces
from idleonwikibot.models.base import Model

#: The branches, by the game's key.
KEYS = ("ImportItemBonus", "ImportItemCOST", "AcornShopBonus", "AcornShopCost",
        "RatShopBonuses", "RatShopCost", "SproutGrowthCHANCEperMUT", "MutateUpgCosts",
        "LogGameMulti")

GAMING_SHOP_RULES = rules_fact(
    "gaming_shop_rules", "GamingStatType", KEYS,
    "how Gaming's imports, Acorn Shop, King Rat and Mutate upgrades pay out and are priced",
)


class GamingShopTextsRecord(Model):
    """The ``gaming_shop_texts`` record: the words each upgrade is drawn with,
    ``{`` where the screen writes the amount."""

    acorn: list[str]
    rat: list[str]


def _texts(holes: dict[str, Any]) -> Record:
    acorn = [holes["times"] + "{" + holes["bits"], holes["plus"] + "{" + holes["faster"],
             holes["luck"] + "{" + holes["percent"]]
    if (holes["first"], holes["second"]) != ("0", "1"):
        raise FactNotFound(f"the Acorn Shop's drawing tests {holes['first']} and {holes['second']}, not 0 and 1")
    return {"acorn": acorn, "rat": holes["rat"]}


#: The Acorn Shop draws each upgrade as its amount between two words; King
#: Rat's three upgrades are one packed string the screen splits on ``|``.
ACORN_DRAWN = (
    '$first == $s ? $times + floor(100 * GamingStatType("AcornShopBonus", $s, 0)) / 100 + $bits'
    ' : $second == $s ? $plus + floor(10 * GamingStatType("AcornShopBonus", $s, 0)) / 10 + $faster'
    ' : $luck + floor(10 * GamingStatType("AcornShopBonus", $s, 0)) / 10 + $percent'
)

GAMING_SHOP_TEXTS = Fact(
    name="gaming_shop_texts",
    at=WHOLE_FILE,
    about="the words the Acorn Shop's and King Rat's upgrades are drawn with",
    read=Pieces(
        anchor=(Literal("AcornShopCost"), Literal("RatShopCost")),
        pieces=(ACORN_DRAWN, "this._DT2 = $rat"),
        holes={"first": Code(), "second": Code(), "s": Code(), "times": Text(), "bits": Text(),
               "plus": Text(), "faster": Text(), "luck": Text(), "percent": Text(),
               "rat": Words("|", least=3)},
        record=_texts,
    ),
    gives=GamingShopTextsRecord,
)
