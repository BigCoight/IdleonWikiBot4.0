"""The pages this project owns outright, as against the pages it renders.

Every other page here is one the wiki already has and people write on. These
five are different: **nothing but this bot writes them**, they are created by
it, and a person editing one is editing something the next run replaces. They
carry that warning on their face, because a warning anywhere else is a warning
nobody reads.

**The data page is not the JSON export.** The export is keyed by internal name
and carries every field a model has; this is ordered the way the game orders
companions, holds only what a page needs, and has the game's underscores taken
out of the text. It is a rendering, and it lives beside the wikitext for the
same reason.

**A page title is not a filename here**, which is the one way this differs from
`export.py`. ``Module:Companion/data.json`` holds a colon and a slash and cannot
be a file on Windows, so the titles travel in a manifest beside the files rather
than as their names.

**The title follows the wiki's own convention**, not one invented here:
`Module:Bribes/data.json` and `Module:Gemshop/data.json` are both a Lua module
with its data on a ``/data.json`` subpage, and this is the third.

**The data page is JSON and the wiki knows it.** A ``Module:*.json`` page has
the ``json`` content model, which the wiki validates on save -- so a data page
that is not valid JSON is refused there rather than published broken here.
"""

from __future__ import annotations

import json
from dataclasses import dataclass
from typing import Any

from idleonwikibot.core.wiki.source import Source
from idleonwikibot.repos.misc.companion_pool_repo import CompanionPoolRepo
from idleonwikibot.repos.misc.companion_repo import CompanionRepo

#: What the game writes as a companion's bonus for a row it has not released.
#: The developer's own sentence, and a better answer than anything derived.
SHELVED = "Not officially in the game and may never be"

#: The content model a data page is created under.
JSON_MODEL = "json"

#: The warning every one of these pages carries. On the page, because a page
#: that says it elsewhere says it to nobody.
NOTICE = (
    "This page is written by IdleonWikiBot from the game's own files. "
    "**Do not edit it**: the next run replaces it and your change is lost. "
    "Anything wrong here is wrong in the bot, and is fixed there."
)


@dataclass(frozen=True, slots=True)
class DataPage:
    """One page this project owns, and where it goes."""

    #: The page's full title, namespace included.
    title: str
    text: str
    #: The content model to create it under; empty means the wiki decides.
    content_model: str = ""
    #: A filename safe on any platform, for writing it out beside the export.
    filename: str = ""

    def as_manifest(self) -> dict[str, str]:
        return {
            "title": self.title,
            "file": self.filename,
            "contentModel": self.content_model,
        }


def companion_rows(source: Source) -> list[dict[str, Any]]:
    """Every companion the game has released, in the game's own order.

    **The shelved rows are left out.** 81 of the 175 carry the developer's own
    sentence saying they are not in the game, and publishing those would put
    companions on the wiki that nobody can obtain.
    """
    pools = {int(key): one for key, one in source.repo(CompanionPoolRepo).items()}
    rows: list[dict[str, Any]] = []
    for key, one in source.repo(CompanionRepo).items():
        if _said(one.desc) == SHELVED:
            continue
        pool = pools.get(one.pool) if one.pool is not None else None
        rows.append(
            {
                "name": str(one.display_name or key),
                "internalName": key,
                "order": one.order,
                "effect": _said(one.desc),
                "bonus": one.bonus,
                "effectUpgraded": _said(one.desc2),
                "bonusUpgraded": one.bonus2,
                "recycleCrystals": one.recycle_crystals,
                "group": pool.name if pool else "",
                "groupOrder": one.pool,
                "band": one.band,
                "chances": one.chances,
                "bundle": one.bundle,
            }
        )
    rows.sort(key=lambda row: row["order"] if row["order"] is not None else -1)
    return rows


def _said(text: object) -> str:
    """One of the game's strings as a reader sees it.

    Two substitutions, both of them the game's own spelling rather than ours.
    The underscore is the game's space. **The brace is the game's plus**: it
    writes ``{5% All Skill Efficiency`` where the wiki writes ``+5%``, and the
    number is already in the string -- checked against the ``bonus`` field on
    every row that starts with one, where **23 of 26 agree**. So it is not a
    slot to fill, which is what the brace means in a talent's description; here
    filling it would write the number twice.

    Nothing here touches ``}``: **no companion string contains one.**
    """
    return str(text).replace("_", " ").replace("{", "+")


def companion_data(source: Source, version: str) -> DataPage:
    """The companion data page, warning and all.

    JSON takes no comments, so the warning is a field. It leads the object so a
    person opening the page reads it before the rows.
    """
    rows = companion_rows(source)
    payload = {
        "_generated": {
            "by": "IdleonWikiBot",
            "from": version,
            "notice": NOTICE,
            "companions": len(rows),
        },
        "companions": rows,
    }
    return DataPage(
        title="Module:Companion/data.json",
        text=json.dumps(payload, ensure_ascii=False, indent=1) + "\n",
        content_model=JSON_MODEL,
        filename="Companion-data.json",
    )


def pages(source: Source, version: str) -> list[DataPage]:
    """Every page this project owns, for one build.

    Only the data page is generated. The module, the store template and the
    page that runs it are written once by a person and do not change with a
    build, so they are not rewritten every run -- a page nothing has to say
    anything new about should not appear in a diff.
    """
    return [companion_data(source, version)]
