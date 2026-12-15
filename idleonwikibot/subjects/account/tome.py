"""``Module:Tome/data.json``: the tome's lines and the account level each unlocks at, and its bonuses.

- **lines** (`TomeListingRepo`): each line in the order the interface lists them: its name, place, key
  quantity, total points and shape, the account level it opens at (``TomeLvReq``), ``pointsFormula`` (its
  points with ``L`` its quantity, ``TomePTS`` priced at that level, for a calculator), and, where the screen
  explains a line when it is tapped, ``explanation``: the game's text, its glyphs left for ``Module:Tome``.
- **pages** (`TomeBonusListingRepo`): each formula bonus of the Summoning block's ``TomeBonus``, with the text the
  Tome screen draws, its rule's numbers, what it needs (an account slot, an event-shop upgrade, named by the
  shop), and, for a multiplier, the bonus it sits beside;
- **bubbles** (`TomeBubbleRepo`): the bubbles whose value is a Tome bonus, then every other bubble whose text
  counts Tome Completion Points, with its curve;
- **epilogue** (`TomeEpilogueRepo`): each bonus, its most and the points it counts from, in the epilogue
  rule's shape;
- **nametagReset** (`TomeRulesFacts`): the nametag claim interval's length; ``Module:Tome`` dates the
  intervals around the day a page is drawn.

The **wishes** (`TomeTierWishes`): each Tome tier by the screen's number, its name, and the
Glimmerwick Candle's chance to come true there; the tier below 0, an account in no tier, has no name.

Each is a data-only table: ``Module:Tome`` draws them itself.
"""

from __future__ import annotations

from idleonwikibot.core.wiki import declare as d
from idleonwikibot.core.wiki.source import Source
from idleonwikibot.core.wiki.words import name_key
from idleonwikibot.models.account.tome.tome_rules import TomeBubble
from idleonwikibot.repos.account.tome.tome_bonus_listing_repo import (
    TomeBonusListingRepo,
    TomeBubbleRepo,
    TomeEpilogueRepo,
)
from idleonwikibot.repos.account.tome.tome_listing_repo import (
    TomeListingRepo,
    TomeListingRepoRow,
)
from idleonwikibot.repos.account.tome.tome_rules_facts import TomeRulesFacts
from idleonwikibot.repos.account.tome.tome_wish_repos import TomeTierWishes


class LineShown(d.Shown[TomeListingRepoRow]):
    """A line's key for its notes and level box: its name as a page key."""

    name_key: str

    @classmethod
    def of(cls, one: TomeListingRepoRow, source: Source, **given: object) -> LineShown:
        return super().of(one, source, name_key=name_key(one.name))


class BubbleShown(d.Shown[TomeBubble]):
    """A bubble's curve as the module reads it: the function's name and its two arguments."""

    curve: str
    x1: float
    x2: float

    @classmethod
    def of(cls, one: TomeBubble, source: Source, **given: object) -> BubbleShown:
        return super().of(one, source, curve=one.scaling.func, x1=one.scaling.x1, x2=one.scaling.x2)


class Tome(d.Subject):
    """The tome's lines and its bonuses: data-only tables, drawn by ``Module:Tome`` itself (its Cargo store, a
    line's points box, the bonuses table)."""

    place = d.Place("Tome")

    lines = d.Table(TomeListingRepo, key="nameKey", row=LineShown, order="ui_position", notes=False,
                    hidden=("index", "description", "decimal_display"), written=("ui_position", "scaling_id", "scaling"),
                    names={"ui_position": "position", "points": "pointsFormula"})
    bonusPages = d.Table(TomeBonusListingRepo, key="bonus", where="coefficient", notes=False,  # noqa: N815 - the module's name
                         hidden=("bubble", "label", "upgrade"),
                         written=("text", "beside", "from_points", "slot", "upgrade_name"),
                         names={"from_points": "from", "upgrade_name": "upgrade"})
    bonusBubbles = d.Table(TomeBubbleRepo, key="name", row=BubbleShown, hidden=("scaling",), notes=False)  # noqa: N815
    bonusEpilogue = d.Table(TomeEpilogueRepo, key="index", notes=False,  # noqa: N815
                            names={"bonus": "text", "bonus_max": "most", "tome_score_threshold": "from"})
    nametagReset = d.Table(TomeRulesFacts, key="seconds", where="nametag_reset_seconds", notes=False,  # noqa: N815
                           hidden=("bonuses", "epilogue"), names={"nametag_reset_seconds": "seconds"})
    # Each Tome tier's name and the Glimmerwick Candle's chance to come true there.
    wishes = d.Table(TomeTierWishes, key="tier", fields=("name", "chance"), notes=False)
