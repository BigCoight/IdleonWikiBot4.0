"""Every upgrade the event shop has sold, across every archived build."""

from __future__ import annotations

from typing import Any, ClassVar

from idleonwikibot.core.store.archive import Archive
from idleonwikibot.core.store.event_shop import (
    SEPARATOR,
    UPGRADES,
    UPGRADES_SECTION,
    WIDTH,
    edition,
    read_edition,
)
from idleonwikibot.models.misc.event_shop_history import (
    EventShopEdition,
    EventShopHistory,
)
from idleonwikibot.repos.base import Repository
from idleonwikibot.repos.code_facts import FACTS


class EventShopHistoryRepo(Repository[EventShopHistory]):
    """One row per upgrade index any edition sold, keyed by the index.

    **The history is the editions stored with the captures before this build,
    and this build's own**, read from its `_customblocks` (see
    :mod:`core.store.event_shop`). So a build exported before it is archived is
    already in its own history, and an old build's history stops at it.

    An edition is a change of server key or lineup, in build order
    (:meth:`Archive.in_build_order`); a run of builds selling the same lineup
    under the same key is one edition, dated by the first of them. A price
    changed within a run is the first build's; the event's name is the first
    the run states (the game names its events from 1.09a).
    """

    sections = (FACTS, UPGRADES_SECTION)
    category = "Events"

    #: Where the stored editions are read from. The project's archive; a test
    #: points it elsewhere.
    archive: ClassVar[Archive | None] = None

    def build(self) -> None:
        editions = self._editions()
        rows: dict[int, list[EventShopEdition]] = {}
        for label, record in editions:
            for position, sold in enumerate(record["lineup"]):
                try:
                    one = EventShopEdition(
                        build=label,
                        event=record.get("event"),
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
        archive = self.archive or Archive()
        sha256 = str(self.version.manifest().get("sha256") or "")
        stored: list[tuple[str, dict[str, Any]]] = []
        for entry in archive.in_build_order():
            if entry.sha256 == sha256:
                break
            record = read_edition(archive.root / entry.directory)
            if record is not None:
                stored.append((entry.label, record))
        own = edition(self.section(FACTS), self.section(UPGRADES_SECTION))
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
        entries = self.section(UPGRADES_SECTION)
        flat = entries[UPGRADES] if len(entries) > UPGRADES else []
        return {
            index: str(flat[WIDTH * index]).partition(SEPARATOR)[0]
            for index in range(len(flat) // WIDTH)
        }


def _same(one: dict[str, Any], other: dict[str, Any]) -> bool:
    """One edition: the same server key and the same upgrades in the same order."""
    return one.get("event") == other.get("event") and [
        sold["index"] for sold in one["lineup"]
    ] == [sold["index"] for sold in other["lineup"]]
