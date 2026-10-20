"""Stats the game computes inline in a screen's or an event's code, not in a stat block.

Most stats are a branch of a ``_customBlock_`` function (:mod:`stat_formulas`).
A few are computed where they are used: the Alchemy screen counts its bubble
slots in its own loop, the shrine code decides whether a shrine keeps its EXP.
Each is stored here as a rule of the ``Screen`` block, in the record shape of
``stat_formulas``, so `StatBonusRepo` reads its terms like any other stat's.

Each site is named by the game's own term it holds (:data:`SITES`), and its
rule is the expression around that term: from the term out to the first
``,``, ``;``, assignment or bracket that encloses it. The terms are what the
rule is read for; the expression keeps them in the code's own words.

Each site is found by its term's pattern in the scopes of a literal it holds,
and its rule is climbed to on the syntax tree: out through operators,
brackets and the calls that only wrap a value (:data:`WRAPPERS`), stopping at a
comma sequence, an assignment, or a call's arguments.
"""

from __future__ import annotations

from tree_sitter import Node

from idleonwikibot.core.extract.code_literals import text_of
from idleonwikibot.core.extract.facts import WHOLE_FILE, Fact, FactNotFound, Record
from idleonwikibot.facts.misc.stat_formulas import StatFormulasRecord
from idleonwikibot.facts.shapes.anchors import Anchor, Literal
from idleonwikibot.facts.shapes.pattern import pattern
from idleonwikibot.facts.shapes.pieces import candidates, scopes_of

#: The block the rules are filed under.
BLOCK = "Screen"
#: Each rule, by its branch name: a literal its site holds, and the site's pattern.
SITES: dict[str, tuple[Anchor, str]] = {
    # The Alchemy screen: 2 bubble slots with the bribe, 3 with the Pet Arena bonus too.
    "BubbleSlots": (Literal("15"), 'GetBribeBonus("15") != 0 ? $_ : $_'),
    # The shrines gain EXP away from their map with the legend talent.
    "ShrineAwayExp": (Literal("LegendPTS_bonus"), 'Thingies("LegendPTS_bonus", 38, 0)'),
    # A moved shrine keeps its EXP with the Jade Emporium upgrade.
    "ShrineMoveExp": (Literal("EmporiumBonus"), 'Ninja("EmporiumBonus", 19, 0)'),
    # A crafted item's rolled stats: up to +12 with the bribe, +4 without.
    "CraftedStatRoll": (Literal("28"), 'random.randomInt(GetBribeBonus("28") * 6 + 1, $$$)'),
    # Worship Tower Defence's starting points.
    "WorshipStartPoints": (Literal("18c"), 'DNSM.h.BoxRewards.h["18c"]'),
    # A bubble cauldron's brewing: the player's brew speed times the cauldron's own speed bonuses,
    # per second (the progress step; the display and the task total repeat the product without `/ 3600`).
    "BubbleBrewing": (Literal("SpecificSpdBonuses"),
                      '$_ * CauldronStats("ResearchSpeed", $_, 0, 0) * CauldronStats("SpecificSpdBonuses", $_, 0, 0) / 3600'),
    # The daily ribbons Cooking gives: the count rolled each day.
    "DailyRibbons": (Literal("MeritocBonusz"), 'floor((Summoning2("MeritocBonusz", 11, 0) / 100 + 1) * $_)'),
    # Each daily ribbon's rank: rank 1, then one more for each roll won, at this chance...
    "RibbonRankChance": (Literal("GrimoireUpgBonus"),
                         'min(0.65, (BundlesReceived.h.bun_v * 15 + Summoning("GrimoireUpgBonus", 5, 0)) / 100 + 0.1)'),
    # ...and the ranks added on top, each its own step of the loop's comma sequence.
    "RibbonRankBonus": (Literal("BonusAmountcook"), 'Companions(169) == 1 && $_'),
}

#: Rules whose site is one step of a comma sequence: the rule is the whole sequence.
SEQUENCES = frozenset({"RibbonRankBonus"})

#: Calls that only wrap a value; a term inside one belongs to the expression around it.
WRAPPERS = frozenset({"asNumber", "round", "min", "max", "floor", "ceil", "pow"})

#: What a rule climbs out through.
CLIMBED = frozenset({
    "binary_expression", "unary_expression", "ternary_expression", "parenthesized_expression",
    "member_expression", "subscript_expression",
})


def _wrapper(call: Node, source: bytes) -> bool:
    called = call.child_by_field_name("function")
    return called is not None and text_of(called, source).rsplit(".", 1)[-1] in WRAPPERS


def enclosing(site: Node, source: bytes, sequence: bool = False) -> Node:
    """The expression a rule's site sits in: out through operators, brackets and
    value wrappers, up to a comma sequence, an assignment or another call; with
    ``sequence``, out through the comma sequence too."""
    node = site
    while node.parent is not None:
        parent = node.parent
        if parent.type in CLIMBED or (sequence and parent.type == "sequence_expression"):
            node = parent
        elif parent.type == "arguments" and parent.parent is not None and _wrapper(parent.parent, source):
            node = parent.parent
        elif parent.type == "call_expression" and node == parent.child_by_field_name("function"):
            node = parent
        else:
            break
    return node


def _sites(root: Node, source: bytes, anchor: Anchor, wanted: str) -> list[Node]:
    """Each place the site's pattern matches, as the syntax tree's node."""
    found, _refused = candidates(pattern(wanted), {}, scopes_of(root, source, anchor), source)
    spans = sorted({(one.node.start, one.node.end) for one in found})
    sites = []
    for start, end in spans:
        node = root.descendant_for_byte_range(start, end)
        if node is not None:
            sites.append(node)
    return sites


def read_screen_formulas(root: Node, source: bytes) -> Record:
    """Each site's rule; a site the build lacks, or holds twice, is refused by name.

    Raises:
        FactNotFound: If no site is found at all.
    """
    rules: dict[str, object] = {}
    refused: dict[str, str] = {}
    for name, (anchor, wanted) in SITES.items():
        sites = _sites(root, source, anchor, wanted)
        if len(sites) != 1:
            refused[f"{BLOCK}.{name}"] = f"{wanted} occurs {len(sites)} times"
            continue
        expression = text_of(enclosing(sites[0], source, name in SEQUENCES), source).strip()
        rules[name] = {"inputs": [], "statements": [], "expression": expression}
    if not rules:
        raise FactNotFound("screen formulas: none of the sites is in this build")
    return {"blocks": {BLOCK: rules}, "refused": refused}


SCREEN_FORMULAS = Fact(
    name="screen_formulas",
    at=WHOLE_FILE,
    about="stats the game computes inline in a screen's or an event's code",
    read=read_screen_formulas,
    gives=StatFormulasRecord,
)
