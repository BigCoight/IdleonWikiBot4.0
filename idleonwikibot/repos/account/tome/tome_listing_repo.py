"""The Tome's lines as its page lists them: each with the account level it opens at (``TomeLvReq``) and its
points by the player's quantity (``TomePTS``), priced at that level."""

from __future__ import annotations

from idleonwikibot.facts.account.tome.tome_points_rules import TOME_POINTS
from idleonwikibot.facts.account.tome.tome_unlock_rules import TOME_UNLOCK
from idleonwikibot.models._core.rule_price import RulePrice
from idleonwikibot.models._core.types import Numeric
from idleonwikibot.models.account.tome.tome_line import TomeLine
from idleonwikibot.repos._core.combined import Combined
from idleonwikibot.repos._core.join import Join
from idleonwikibot.repos._core.rule_declaration import Mode, Rule
from idleonwikibot.repos.account.tome.tome_line_repo import TomeLineRepo


class TomeOpeningRepoRow(TomeLine):
    """A line with the account level it opens at (``TomeLvReq`` at its place)."""

    unlock_level: Numeric | None = None


class TomeOpeningRepo(Combined[TomeOpeningRepoRow]):
    """Each line of `TomeLineRepo` with ``TomeLvReq`` at its place in the Tome's list."""

    primary = TomeLineRepo
    joins = (Join(Rule(TOME_UNLOCK, "TomeLvReq", over=TomeLineRepo, args=("ui_position",), mode=Mode.AT),
                  drop=("level",), rename={"value": "unlock_level"}),)


class TomeListingRepoRow(TomeOpeningRepoRow):
    """A line with its points by the player's quantity ``L`` (``TomePTS``), the account level at its opening."""

    points: RulePrice | None = None


class TomeListingRepo(Combined[TomeListingRepoRow]):
    """Each line of `TomeOpeningRepo` with ``TomePTS`` by the quantity ``L``, the account level its opening's."""

    primary = TomeOpeningRepo
    joins = (Join(Rule(TOME_POINTS, "TomePTS", over=TomeOpeningRepo, args=("index",),
                       page_from={"accountLevel": "unlock_level"}, mode=Mode.PRICED), into="points"),)
