"""``Module:TalentTab/data.json``: which talents each tab shows, and where."""

from __future__ import annotations

import functools
from typing import Any

from idleonwikibot.core.wiki.data_page import NOTICE
from idleonwikibot.core.wiki.source import Source
from idleonwikibot.core.wiki.subject import Subject, Table
from idleonwikibot.repos.talent.talent_tree_repo import TalentTreeRepo


def talent_tab_rows(source: Source) -> list[dict[str, Any]]:
    """Which talents each tab shows, and where.

    **The arrangement is its own table.** A talent sits on up to four tabs and
    the tabs are what a class page asks about, so joining the two in one table
    would repeat every talent's description once per tab it appears on.
    """
    rows: list[dict[str, Any]] = []
    for name, tree in source.repo(TalentTreeRepo).items():
        # The tab holds the talents themselves; this table keeps only the id
        # and the name, because the description belongs on the talent's own row
        # and a tab that repeats it would store it once per tab it appears on.
        for at, one in enumerate(tree.talents):
            rows.append(
                {
                    "tab": name,
                    "tabName": str(name).title(),
                    "special": tree.special,
                    "position": at + 1,
                    "talentId": one.id,
                    "talentName": str(one.name),
                }
            )
    return rows


def _payload(source: Source, version: str) -> dict[str, Any]:
    """Which talents each tab shows, and where."""
    rows = talent_tab_rows(source)
    return {
        "_generated": {
            "by": "IdleonWikiBot",
            "from": version,
            "notice": NOTICE,
            "tabSlots": len(rows),
            "tabs": len({one["tab"] for one in rows}),
        },
        "tabs": rows,
    }


class TalentTab(Subject):
    """``Module:TalentTab/data.json``'s rows as data-only tables, and its other keys as
    the values of ``values``: ``Module:TalentTab`` draws them itself."""

    tabs = Table("_tabs_rows", key="position", notes=False)

    @functools.cached_property
    def _built(self) -> dict[str, Any]:
        found = _payload(self.source, self.version)
        found.pop("_generated", None)
        return found

    def _found(self) -> dict[str, Any]:
        return self._built

    def _tabs_rows(self) -> list[dict[str, Any]]:
        return list(self._found()["tabs"])

    def module_keys(self) -> dict[str, Any]:
        """The keys the module drew from before it read the tables, kept until
        the module reading the tables is live."""
        return dict(self._found())
