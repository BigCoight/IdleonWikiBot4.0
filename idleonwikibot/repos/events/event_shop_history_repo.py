"""Every upgrade the event shop has sold, across every archived build."""

from __future__ import annotations

from pathlib import Path
from typing import Any, ClassVar

from idleonwikibot import paths
from idleonwikibot.core.extract.facts import FACTS_SECTION
from idleonwikibot.core.store import history
from idleonwikibot.core.store.event_shop import (
    SEPARATOR,
    UPGRADES,
    UPGRADES_SECTION,
    WIDTH,
    edition,
)
from idleonwikibot.models._core.plain_values import Texts, values_of
from idleonwikibot.models.events.event_shop_history import (
    EventShopEdition,
    EventShopHistory,
)
from idleonwikibot.paths import EXPORTED_ROOT
from idleonwikibot.repos._core.base import Repository
from idleonwikibot.repos._core.declared_sections import Section
from idleonwikibot.repos._core.overrides import load
from idleonwikibot.repos._core.places import Place


class EventShopHistoryRepo(Repository[EventShopHistory]):
    """One row per upgrade index any edition sold, keyed by the index.

    **The history is the editions recorded before this build in
    ``exported/history/event_shop.json``, and this build's own**, read from its
    `_customblocks` (:mod:`core.store.history`). The history holds both archives,
    the builds before the renumbering included. So a build exported before it is
    filed is already in its own history, and an old build's history stops at it.

    An edition is a change of server key or lineup, in the history's order,
    which is build order; a run of builds selling the same lineup
    under the same key is one edition, dated by the first of them. A price
    changed within a run is the first build's; the event's name is the first
    the run states (the game names its events from 1.09a).
    """

    sections = (FACTS_SECTION, UPGRADES_SECTION)
    ninja = Section(Texts, UPGRADES_SECTION)
    place = Place("Events")

    #: Where the history files are. The project's; a test points it elsewhere.
    history_root: ClassVar[Path | None] = None

    def build(self) -> None:
        editions = self._editions()
        named = _wiki_names()
        rows: dict[int, list[EventShopEdition]] = {}
        for label, record in editions:
            key = record.get("event")
            if key not in named:
                self.version.problem(
                    f"event shop edition {label}: event_editions.toml names no edition for {key!r}"
                )
            for position, sold in enumerate(record["lineup"]):
                try:
                    one = EventShopEdition(
                        build=label,
                        event=key,
                        edition=named.get(key) if key is not None else None,
                        event_name=record.get("name"),
                        name=sold.get("name"),
                        price=sold.get("price"),
                        position=position,
                    )
                except ValueError as error:
                    self.version.problem(f"event shop edition {label} {position}: {error}")
                    continue
                rows.setdefault(int(sold["index"]), []).append(one)
        names = self._names()
        for index in sorted(rows):
            self.add(str(index), EventShopHistory(index=index, name=names.get(index), editions=rows[index]))

    def _editions(self) -> list[tuple[str, dict[str, Any]]]:
        """(first build, record) per edition, oldest first, this build's last."""
        root = self.history_root or paths.reading(history.folder(EXPORTED_ROOT))
        sha256 = str(self.version.manifest().get("sha256") or "")
        stored: list[tuple[str, dict[str, Any]]] = []
        for one in history.read(root / history.EVENT_SHOP[0]):
            if one["sha256"] == sha256:
                break
            record = one[history.EVENT_SHOP[1]]
            if record is not None:
                stored.append((str(one["build"]), record))
        own = edition(self.version.fact_records(), values_of(self.ninja))
        if own is not None:
            stored.append((self.version.version, own))
        editions: list[tuple[str, dict[str, Any]]] = []
        for label, record in stored:
            if editions and _same(editions[-1][1], record):
                first = editions[-1][1]
                if first.get("name") is None and record.get("name") is not None:
                    editions[-1] = (editions[-1][0], {**first, "name": record["name"]})
                continue
            editions.append((label, record))
        return editions

    def _names(self) -> dict[int, str]:
        held = self.ninja.get(UPGRADES)
        flat = held.values if held is not None else []
        return {
            index: flat[WIDTH * index].partition(SEPARATOR)[0]
            for index in range(len(flat) // WIDTH)
        }


def _wiki_names() -> dict[str, str]:
    """``{server key: "Event Year"}`` from the editions table."""
    return {
        str(one["key"]): f"{one['event']} {one['year']}"
        for one in load("event_editions").get("edition", [])
        if one.get("key")
    }


def _same(one: dict[str, Any], other: dict[str, Any]) -> bool:
    """One edition: the same server key and the same upgrades in the same order."""
    return one.get("event") == other.get("event") and [
        sold["index"] for sold in one["lineup"]
    ] == [sold["index"] for sold in other["lineup"]]
