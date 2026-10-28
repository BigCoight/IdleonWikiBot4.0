"""Legacy's own pull odds, which are a second system rather than a second table.

The game runs **two** companion banners and prices them differently. The one
`facts.account.pets.companion_odds` reads walks four food tiers of cumulative band
thresholds. Legacy walks **five** tiers of multipliers over a per-companion
weight, and the two share no numbers at all.

**The weights are reciprocals, which is why they hide.** The game stores
``350`` and the screen divides -- ``100 / 350`` is King Doot's 0.28% -- so the
percentages the wiki prints appear nowhere in the bundle in any spelling. A
search for them finds nothing and means nothing; the number to look for is
``6.62``.

**The weights are on an actor, not in a `_customBlock_`.** They are pushed onto
the companion screen's own `_GenINFO[137]`, which is why this fact reads the
whole file rather than one dispatch function.

**Which banner is up is a saved option.** `_customBlock_PetSetInfo(999, n)`
reads pool 2 when ``OptionsListAccount[351]`` is nought and pool 0 otherwise,
so the game offers Shallow Waters or Legacy and never pool 1 -- Fallen Spirits
can be seen in the Pet Park and not bought. `COMP_foodCost` and
`COMP_foodtypeOdds` branch on the same option, five tiers against four.

**A band is capped, not scaled past the end.** Each band's scaled share is
taken in order and clipped by what is left, so the commons reach nought at the
fifth tier -- the wiki's "Tier 5 removes Legacy Common Companions" is that
arithmetic rather than a rule of its own. Weights, multipliers and that clip
reproduce **55 of 55** of the wiki's figures, eleven companions across five
tiers.
"""

from __future__ import annotations

from idleonwikibot.core.extract.facts import WHOLE_FILE, Fact
from idleonwikibot.facts.shapes.anchors import Literal, Screen
from idleonwikibot.facts.shapes.gathered import Values
from idleonwikibot.facts.shapes.holes import Number
from idleonwikibot.facts.shapes.join import Join
from idleonwikibot.facts.shapes.pieces import Each, Pieces
from idleonwikibot.models.account.pets.companion_legacy_odds import CompanionLegacyOdds
from idleonwikibot.repos._core.places import Place

COMPANION_LEGACY_ODDS = Fact(
    name="companion_legacy_odds",
    at=WHOLE_FILE,
    about="Legacy's per-companion weights and its five food-tier multipliers",
    read=Join(
        {
            # The companion screen pushes one weight per companion, in the pool's order.
            "weights": Pieces(
                (Each("this._GenINFO[137].push($weights)"),),
                holes={"weights": Number()},
                anchor=Screen(named="scripts.ActorEvents_577"),
            ),
            # Legacy's tier multipliers, written best first.
            "multipliers": Pieces(
                ('if ($_ == "COMP_foodtypeOdds") { return round(OptionsListAccount[$_]) == 1 ? $multipliers : $_ }',),
                holes={"multipliers": Values(last_first=True)},
                anchor=Literal("COMP_foodtypeOdds"),
            ),
        },
        flat=True,
    ),
    gives=CompanionLegacyOdds,
    place=Place("Pets"),
)
