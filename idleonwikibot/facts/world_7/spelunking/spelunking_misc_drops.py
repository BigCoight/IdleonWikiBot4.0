"""What a broken Spelunking rock's misc drop gives, and its chance.

A rock rolls the misc drop ``random() < Spelunk("MiscDropChance") && 0 < Spelunk("ShopUpgBonus", upgrade)``
(``scripts.ActorEvents_713``): only once the shop upgrade ``upgrade`` is owned. The drop is then picked by a
chain, ``share > random() ? push(Number2Letter[letter]) : ...``, each step tried only where the steps before
it failed; a drop is ``Spelunky``'s haul at that letter's index, one per drop.
``Spelunk("MiscDropChance")`` is a rules fact, its term on the upgrade's bonus the page's input ``shopBonus``.
"""

from __future__ import annotations

from idleonwikibot.core.extract.facts import WHOLE_FILE, Fact, FactNotFound
from idleonwikibot.core.extract.game_values import Json
from idleonwikibot.core.extract.rule_expressions import rules_fact
from idleonwikibot.facts.shapes.anchors import Literal
from idleonwikibot.facts.shapes.collect import Collect
from idleonwikibot.facts.shapes.holes import Int, Number
from idleonwikibot.facts.shapes.join import Join
from idleonwikibot.facts.shapes.pieces import Pieces
from idleonwikibot.models._core.base import Model
from idleonwikibot.repos._core.places import Place

#: The Spelunk branch giving the misc drop's chance, and its page input: the shop upgrade's bonus.
CHANCE_RULE, SHOP_BONUS = "MiscDropChance", "shopBonus"

SPELUNKING_DROP_RULES = rules_fact(
    "spelunking_drop_rules", "Spelunk", (CHANCE_RULE,),
    "the chance a broken Spelunking rock rolls its misc drop",
    page_inputs={CHANCE_RULE: {SHOP_BONUS: 'Spelunk("ShopUpgBonus",29,0)'}},
    place=Place("Spelunking"),
)


class SpelunkingMiscStep(Model):
    """One step of the chain: its share of what reaches it, and the drop's letter index."""

    share: float
    letter: int


class SpelunkingMiscDropsRecord(Model):
    """The ``spelunking_misc_drops`` record."""

    #: The shop upgrade that must be owned for the drop to roll.
    upgrade: int
    #: The chain's steps, in the order the code tries them.
    steps: list[SpelunkingMiscStep]


def _record(parts: dict[str, Json]) -> Json:
    """The head's upgrade and the chain's steps as one record."""
    head = parts["head"]
    if not isinstance(head, dict):
        raise FactNotFound("the misc drop's roll reads no upgrade")
    return {"upgrade": head["upgrade"], "steps": parts["chain"]}


SPELUNKING_MISC_DROPS = Fact(
    name="spelunking_misc_drops",
    at=WHOLE_FILE,
    about="what a broken Spelunking rock's misc drop gives, by its share of the roll, and the upgrade it needs",
    read=Join(
        {
            "head": Pieces((f'Spelunk("{CHANCE_RULE}", 0, 0) > random.randomFloat() && Spelunk("ShopUpgBonus", $upgrade, 0) > 0 && $_',),
                           {"upgrade": Int()}, anchor=Literal(CHANCE_RULE)),
            "chain": Collect("$share > random.randomFloat() ? $_.push(Number2Letter[$letter]) : $_",
                             holes={"share": Number(), "letter": Int()}, anchor=Literal(CHANCE_RULE)),
        },
        record=_record,
    ),
    gives=SpelunkingMiscDropsRecord,
    place=Place("Spelunking"),
)
