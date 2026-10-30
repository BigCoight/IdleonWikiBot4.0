"""``Module:Arcade/data.json``: the arcade's gold ball shop, its buckets, the odds per ball and the
levels past the gold balls, each table over its repository."""

from __future__ import annotations

from idleonwikibot.core.wiki import declare as d
from idleonwikibot.repos.world_2.arcade import index as arcade


class Arcade(d.Subject):
    """``Module:Arcade/data.json``'s tables, data only: ``Module:Arcade`` draws them itself."""

    place = d.Place("Arcade")
    table_notes = False

    bonuses = d.Table(arcade.ArcadeShop, key="order")
    buckets = d.Table(arcade.ArcadeBucketRepo, key="tier")
    odds = d.Table(arcade.ArcadeOddsTotalRepo, key="id", order="-per_launch", names={"reward": "id"})
    beyond = d.Table(arcade.ArcadeLevelStepRepo, key="level")
