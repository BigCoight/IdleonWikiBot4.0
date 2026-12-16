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

from idleonwikibot.core.extract.facts import WHOLE_FILE, Fact
from idleonwikibot.facts.plumbing.bonus_index.stat_formulas import StatFormulasRecord
from idleonwikibot.facts.shapes.anchors import Anchor, Literal
from idleonwikibot.facts.shapes.rules import RuleSet, SiteRule
from idleonwikibot.repos._core.places import Place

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
    # The Gaming shovel's nuggets per dig: the nugget count by the time stored, times the percent sum
    # of the Fractal Island, the bribe and the Arcade, and the Meritocracy vote's multiplier.
    "NuggetRegen": (Literal("FractalIslandBonus"), 'RandomEvent("FractalIslandBonus", 4, 999)'),
    # The Arcade's Gold Balls from one pachinko hole: the hole's balls and the Slime's, times the
    # extra percent and the server's multiplier, added to the balls owned.
    "GoldBallGain": (Literal("ArcGballPCT"), '$_ + Companions(7)'),
    # The Snail Mail each daily reset gives once Gaming is unlocked: a roll raised by the snail's
    # level, times the vote, the Gambit bonus and a chance to double.
    "SnailMailDaily": (Literal("GambitBonuses"), 'Holes("GambitBonuses", 10, 0)'),
}

#: Rules whose site is one step of a comma sequence: the rule is the whole sequence.
SEQUENCES = frozenset({"RibbonRankBonus"})

SCREEN_FORMULAS = Fact(
    name="screen_formulas",
    at=WHOLE_FILE,
    about="stats the game computes inline in a screen's or an event's code",
    read=RuleSet(
        {name: SiteRule(anchor, wanted, name in SEQUENCES) for name, (anchor, wanted) in SITES.items()},
        block=BLOCK,
        alone=True,
    ),
    gives=StatFormulasRecord,
    place=Place("Bonus Index"),
)
