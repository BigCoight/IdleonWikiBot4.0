"""``Module:Spelunking/data.json``: every Spelunking table, on one page."""

from __future__ import annotations

import json

from idleonwikibot.core.wiki.source import Source
from idleonwikibot.core.wiki.subjects.shared import (
    JSON_MODEL,
    NOTICE,
    DataPage,
)
from idleonwikibot.core.wiki.subjects.spelunking.auto import spelunking_auto_rows
from idleonwikibot.core.wiki.subjects.spelunking.rocks import (
    spelunking_rows,
    spelunking_tunnel_rows,
)
from idleonwikibot.core.wiki.subjects.spelunking.shop import spelunking_upgrade_rows
from idleonwikibot.core.wiki.subjects.spelunking.tables import (
    spelunking_amber_rows,
    spelunking_chapter_rows,
    spelunking_elixir_rows,
    spelunking_haul_rows,
    spelunking_page_read_rows,
)


def spelunking_data(source: Source, version: str) -> DataPage:
    """The spelunking rocks and the tunnels that turn them up.

    One page holding two lists, because they are one subject and the page is the
    bot's own business. They fill **two** Cargo tables: a rock is one thing and a
    tunnel is another, and a field belongs to exactly one of them.
    """
    rows = spelunking_rows(source)
    tunnels = spelunking_tunnel_rows(source)
    upgrades = spelunking_upgrade_rows(source)
    elixirs = spelunking_elixir_rows(source)
    hauls = spelunking_haul_rows(source)
    amber = spelunking_amber_rows(source)
    chapters = spelunking_chapter_rows(source)
    auto = spelunking_auto_rows(source)
    payload = {
        "_generated": {
            "by": "IdleonWikiBot",
            "from": version,
            "notice": NOTICE,
            "rocks": len(rows),
            "bosses": sum(one["isBoss"] for one in rows),
            "tunnels": len(tunnels),
            "upgrades": len(upgrades),
            "elixirs": len(elixirs),
            "hauls": len(hauls),
            "amber": len(amber),
            "chapters": len(chapters),
            "autoTiers": len(auto["tiers"]) if auto else 0,
        },
        "rocks": rows,
        "tunnels": tunnels,
        "upgrades": upgrades,
        "elixirs": elixirs,
        "hauls": hauls,
        "amber": amber,
        "chapters": chapters,
        "auto": auto,
        "pageReads": spelunking_page_read_rows(source),
    }
    return DataPage(
        title="Module:Spelunking/data.json",
        text=json.dumps(payload, ensure_ascii=False, indent=1) + "\n",
        content_model=JSON_MODEL,
        filename="Spelunking-data.json",
    )
