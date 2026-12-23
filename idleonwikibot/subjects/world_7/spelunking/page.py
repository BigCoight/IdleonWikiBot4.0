"""``Module:Spelunking/data.json``: every Spelunking table, on one page."""

from __future__ import annotations

from typing import Any

from idleonwikibot.core.wiki.data_page import NOTICE
from idleonwikibot.core.wiki.source import Source
from idleonwikibot.core.wiki.subject import Subject, Table, Values
from idleonwikibot.repos._core.places import Place
from idleonwikibot.repos.world_7.spelunking.spelunking_misc_drop_repo import (
    SpelunkingMiscDropRepo,
)
from idleonwikibot.repos.world_7.spelunking.spelunking_shop.spelunking_upgrade_repo import (
    SpelunkingUpgradeRepo,
)
from idleonwikibot.subjects.world_7.spelunking.auto import spelunking_auto_rows
from idleonwikibot.subjects.world_7.spelunking.misc_drops import SpelunkingDropChance
from idleonwikibot.subjects.world_7.spelunking.rocks import (
    spelunking_rows,
    spelunking_tunnel_rows,
)
from idleonwikibot.subjects.world_7.spelunking.shop import spelunking_upgrade_rows
from idleonwikibot.subjects.world_7.spelunking.tables import (
    spelunking_amber_rows,
    spelunking_chapter_rows,
    spelunking_elixir_rows,
    spelunking_haul_rows,
    spelunking_page_read_rows,
)


def _payload(source: Source, version: str) -> dict[str, Any]:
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
    return {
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


class Spelunking(Subject):
    """``Module:Spelunking/data.json``'s rows as data-only tables, and its other keys as
    the values of ``values``: ``Module:Spelunking`` draws them itself."""

    place = Place("Spelunking")

    rocks = Table("_rocks_rows", key="name", notes=False)
    tunnels = Table("_tunnels_rows", key="name", notes=False)
    upgrades = Table("_upgrades_rows", key="name", notes=False, caps=(SpelunkingUpgradeRepo, "name"))
    elixirs = Table("_elixirs_rows", key="position", notes=False)
    hauls = Table("_hauls_rows", key="name", notes=False)
    amber = Table("_amber_rows", key="tier", notes=False)
    chapters = Table("_chapters_rows", key="position", notes=False)
    values = Table("_no_rows", key="key", notes=False, values="_page_values")
    miscDrops = Values(SpelunkingMiscDropRepo, key="haul", row=SpelunkingDropChance)  # noqa: N815 - the module's name for the table

    built_by = _payload

    def _found(self) -> dict[str, Any]:
        return self._built

    def _rocks_rows(self) -> list[dict[str, Any]]:
        return list(self._found()["rocks"])

    def _tunnels_rows(self) -> list[dict[str, Any]]:
        return list(self._found()["tunnels"])

    def _upgrades_rows(self) -> list[dict[str, Any]]:
        return list(self._found()["upgrades"])

    def _elixirs_rows(self) -> list[dict[str, Any]]:
        return list(self._found()["elixirs"])

    def _hauls_rows(self) -> list[dict[str, Any]]:
        return list(self._found()["hauls"])

    def _amber_rows(self) -> list[dict[str, Any]]:
        return list(self._found()["amber"])

    def _chapters_rows(self) -> list[dict[str, Any]]:
        return list(self._found()["chapters"])

    def _no_rows(self) -> list[dict[str, Any]]:
        return []

    def _page_values(self) -> dict[str, Any]:
        found = self._found()
        return {name: found[name] for name in ("auto", "pageReads")}
