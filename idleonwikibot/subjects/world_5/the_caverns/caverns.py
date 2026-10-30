"""``Module:Caverns/data.json``: every Caverns table, each over its repository."""

from __future__ import annotations

from idleonwikibot.core.wiki import declare as d
from idleonwikibot.repos.world_5.the_caverns import index as caverns


class Caverns(d.Subject):
    """``Module:Caverns/data.json``'s tables, data only: ``Module:Caverns`` draws them itself."""

    place = d.Place("The Caverns")
    table_notes = False

    studies = d.Table(caverns.Study, key="index")
    gambit = d.Table(caverns.Gambit, key="index")
    sediments = d.Table(caverns.WellSedimentRepo, key="index")
    bellActions = d.Table(caverns.BellActionRepo, key="index", order="index")  # noqa: N815 - the module's name for the table
    bellMethods = d.Table(caverns.BellMethodRepo, key="index")  # noqa: N815 - the module's name for the table
    bellBonuses = d.Table(caverns.BellBonusRepo, key="index")  # noqa: N815 - the module's name for the table
