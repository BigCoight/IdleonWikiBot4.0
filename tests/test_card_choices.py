"""The card a trap gives for its critter and a Worship battle for its totem, read from their chains.

The reader is checked on snippets written the way the minified bundle writes them.
"""

from __future__ import annotations

from collections import defaultdict

from idleonwikibot.core.extract.locate import parse
from idleonwikibot.facts.cards.card_choices import CARD_CHOICES
from idleonwikibot.models._core.source_kind import SourceKind
from idleonwikibot.models._core.source_named_by import SourceNamedBy
from idleonwikibot.models.cards.card_choice import CardChoicesRecord
from idleonwikibot.models.items.item_source import ItemSource
from idleonwikibot.repos.items.drops import card_choices

NUMBER = 'a.engine.getGameAttribute("DummyNumber")'
PICK = "a.engine.gameAttributes.h.DummyText2"
TOTEM = 'p._customBlock_WorshipStuff("TrialType",a.engine.getGameAttribute("CurrentMap"))'

TRAP = (
    'function f(){var i=this;a.engine.getGameAttribute("PlacedTraps")[0][8]*(1+p._customBlock_TrappingStuffs("RareBonusOnOpen",0)/100);'
    'Math.pow(c.asNumber(a.engine.getGameAttribute("PlacedTraps")[0][6])/3600*4,.62)*x._customBlock_ArbitraryCode("CardChanceMulti")'
    '>100*c.randomFloat()&&(e=a.engine,t=Math.round(c.asNumber(y.replace(""+h.string(a.engine.getGameAttribute("PlacedTraps")[0][3]),"Critter",""))),'
    f'e.gameAttributes.h.DummyNumber=t,4>{NUMBER}?(e=a.engine,t="CardsD"+(18+{NUMBER}),e.gameAttributes.h.DummyText2=t)'
    f':11=={NUMBER}?{PICK}="CardsF47":{PICK}="Blank",q._customBlock_DropSomething({PICK},1))}}'
)
WORSHIP = (
    f'function g(){{.07>c.randomFloat()/x._customBlock_ArbitraryCode("CardChanceMulti")&&(2>{TOTEM}?'
    f'(e=a.engine,t="CardsD"+(17+{TOTEM}),e.gameAttributes.h.DummyText2=t):{PICK}="CardsF45",'
    f'q._customBlock_DropSomething({PICK},1))}}'
)


def read() -> CardChoicesRecord:
    source = (TRAP + WORSHIP).encode()
    return CARD_CHOICES.validate(CARD_CHOICES.read(parse(source).root_node, source))


def test_each_critter_takes_its_arm_s_card() -> None:
    trap = read().trap
    numbers = [trap.number_of(critter) for critter in ("Critter1", "Critter11", "Critter12", "Critter11A")]
    assert numbers == [1, 11, 12, None]
    assert [trap.card(number) for number in (1, 3, 11, 12)] == ["CardsD19", "CardsD21", "CardsF47", "Blank"]


def test_each_totem_takes_its_arm_s_card() -> None:
    worship = read().worship
    assert [worship.card(totem) for totem in (0, 1, 2, 7)] == ["CardsD17", "CardsD18", "CardsF45", "CardsF45"]


def blunder_hills(_map_index: str) -> tuple[str, SourceNamedBy]:
    return "Blunder Hills", SourceNamedBy.Row


def test_a_critters_card_is_its_traps_chain_not_its_own_drop_list() -> None:
    # The critter's own list names a stand-in card; the trap's chain names the real one.
    stand_in = ItemSource(kind=SourceKind.Trapping, reference="CritterCard1", name="Froge",
                          named_by=SourceNamedBy.Monster, origin="MonsterDropRepo", chance=0.0002)
    found: defaultdict[str, list[ItemSource]] = defaultdict(list, {"CardsD10": [stand_in]})
    held = frozenset({"CardsD10", "CardsD17", "CardsD19"})
    card_choices(read(), [("Critter1", "Froge")], [(0, "0")], held, blunder_hills, found)
    assert found["CardsD10"] == []
    assert [(one.kind, one.reference, one.name) for one in found["CardsD19"]] == [(SourceKind.Trapping, "Critter1", "Froge")]
    assert [(one.kind, one.name) for one in found["CardsD17"]] == [(SourceKind.Worship, "Blunder Hills")]
