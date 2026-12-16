"""``Module:FriendBonuses/data.json``: every friend bonus the game has offered.

- **Bonuses** (`FriendBonusOfferRepo`): each bonus the friend screen has held, in the game's order, with
  its base, its worth at the curve's level cap and by level (``L`` the sender's account level, in the
  calculator gadget's language), and the builds and days it was offered.
- **Values**: each curve the bonuses have been worked out by, newest first, with the builds and days it
  held (`FriendCurveRunRepo`); the level the curve stops at, the server variable that lists the offered
  bonuses, and the companions that raise every bonus (`FriendBonusSummaryRepo`).
"""

from __future__ import annotations

from idleonwikibot.core.wiki import declare as d
from idleonwikibot.repos.account.friends import index as friends


class FriendBonuses(d.Subject):
    """Every friend bonus, what it is worth by the sender's level, and when it was offered."""

    place = d.Place("Friends")

    bonuses = d.Table(friends.FriendBonusOfferRepo, key="name", notes=False, names={
        "published": "from", "first": "from_build", "until_build": "until_build", "server_read": "server_read",
        "in_server_list": "in_server_list", "last_listed": "last_listed", "unlisted_since": "unlisted_since"})
    curves = d.Values(friends.FriendCurveRunRepo, table="bonuses", names={"published": "from"})
    summary = d.Values(friends.FriendBonusSummaryRepo, table="bonuses", one=True, under="",
                       names={"level_cap": "level_cap", "offered_by": "offered_by"})
