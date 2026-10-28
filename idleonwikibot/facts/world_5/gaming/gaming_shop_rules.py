"""How Gaming's upgrade shops price and pay out, as ``_customBlock_GamingStatType`` computes them.

Each is one branch of the block, on the upgrade's ``t`` and its level in the save:

    ImportItemBonus / ImportItemCOST   an import's bonus and its next level's bit cost
    AcornShopBonus / AcornShopCost     the Autumn Squirrel's acorn upgrades
    RatShopBonuses / RatShopCost       King Rat of Olde's upgrades, bought with King Tokens
    SproutGrowthCHANCEperMUT           the evolution chance the Mutate upgrade gives
    MutateUpgCosts                     the Mutate upgrade's next level's bit cost
    LogGameMulti                       the Bog Log's bit multiplier by the highest round
    RatCrownOdds                       the chance a Royale plant finds a crown, by its evolution
    SnailStuff                         the snail's success and reset chances and bits multiplier

``repos.world5.gaming_shop_upgrade_repo`` writes each as a formula of the level, with the
words the screen draws it with (``gaming_shop_texts``).
"""

from __future__ import annotations

from idleonwikibot.core.extract.facts import WHOLE_FILE, Fact, FactNotFound, Record
from idleonwikibot.core.extract.game_values import Json
from idleonwikibot.core.extract.rule_expressions import rules_fact
from idleonwikibot.facts.shapes.anchors import Literal
from idleonwikibot.facts.shapes.holes import Code, Int, Number, Text, Words
from idleonwikibot.facts.shapes.pieces import Pieces
from idleonwikibot.facts.shapes.values import dug
from idleonwikibot.models._core.base import Model
from idleonwikibot.models.world_5.gaming.gaming_crowns import GamingCrowns
from idleonwikibot.repos._core.places import Place

#: The branches, by the game's key.
KEYS = ("ImportItemBonus", "ImportItemCOST", "AcornShopBonus", "AcornShopCost",
        "RatShopBonuses", "RatShopCost", "SproutGrowthCHANCEperMUT", "MutateUpgCosts",
        "LogGameMulti", "RatCrownOdds", "SnailStuff")

GAMING_SHOP_RULES = rules_fact(
    "gaming_shop_rules", "GamingStatType", KEYS,
    "how Gaming's imports, Acorn Shop, King Rat and Mutate upgrades pay out and are priced",
    place=Place("Gaming"),
)


class GamingShopTextsRecord(Model):
    """The ``gaming_shop_texts`` record: the words each upgrade is drawn with,
    ``{`` where the screen writes the amount."""

    acorn: list[str]
    rat: list[str]


def _texts(holes: dict[str, Json]) -> Record:
    said = {name: dug(holes, str, name) for name in ("times", "bits", "plus", "faster", "luck", "percent")}
    acorn: list[Json] = [said["times"] + "{" + said["bits"], said["plus"] + "{" + said["faster"],
                         said["luck"] + "{" + said["percent"]]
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
    place=Place("Gaming"),
)


#: Collecting a Royale plant (type 10) rolls the crown chance at its
#: evolution; on a hit, a row and a column are rolled, and the crown is kept
#: only if the Log Book (``Gaming[11]``) has that plant at that evolution and it
#: is not reclaimed already. Nothing is rolled again.
CROWN_PIECES = (
    '10 == GamingSprout[$plant][1] && random.randomFloat() < GamingStatType("RatCrownOdds", GamingSprout[$plant][3], 0)',
    "for (i = this._DN1 = 0; $row_rolls > i && (n = i++, $row_chance > random.randomFloat()); ) this._DN1 = round(n + 1)",
    "for (i = this._DN2 = 0; $column_rolls > i && (n = i++, $column_chance > random.randomFloat()); ) "
    "this._DN2 = round(n + 1)",
    '1 / GamingStatType("RatCrownOdds", 0, 0) * pow($display_growth, Research[11].length)',
)

GAMING_CROWNS = Fact(
    name="gaming_crowns",
    at=WHOLE_FILE,
    about="how a Royale plant's crown is picked once found",
    read=Pieces(
        anchor=(Literal("GamingCrownGet.png"), Literal("Reclaim_1_Crown_first...")),
        pieces=CROWN_PIECES,
        holes={"plant": Code(), "row_rolls": Int(), "row_chance": Number(), "column_rolls": Int(),
               "column_chance": Number(), "display_growth": Number()},
        record=lambda holes: {name: holes[name] for name in
                              ("row_rolls", "row_chance", "column_rolls", "column_chance", "display_growth")},
    ),
    gives=GamingCrowns,
    place=Place("Gaming"),
)
