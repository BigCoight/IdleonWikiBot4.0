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
from collections.abc import Sequence
from dataclasses import dataclass
from typing import Any

from idleonwikibot.core.wiki.source import Source
from idleonwikibot.repos.misc.companion_pool_repo import CompanionPoolRepo
from idleonwikibot.repos.misc.companion_repo import CompanionRepo
from idleonwikibot.repos.talent.talent_repo import TalentRepo
from idleonwikibot.repos.talent.talent_tree_repo import TalentTreeRepo

#: What the game writes as a companion's bonus for a row it has not released.
#: The developer's own sentence, and a better answer than anything derived.
SHELVED = "Not officially in the game and may never be"

#: What the game writes for a companion Pet Mart+ does not sell. Not a price:
#: the seven rows carrying it are Glunko Supreme and the six Champion tiers,
#: none of which the shop offers.
NOT_FOR_SALE = 9999

#: The content model a data page is created under.
JSON_MODEL = "json"

#: What a page this project may send has to be called. The wiki's own
#: convention for a Lua module's data, and the check below leans on it.
DATA_SUFFIX = "/data.json"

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


class NotOurs(ValueError):
    """A page the bot may not send."""


def only_data(pages: Sequence[DataPage]) -> list[DataPage]:
    """The pages, having checked every one is data rather than presentation.

    **The bot sends JSON and nothing else.** A module, a store template, a
    display template and a notes page are all written once by a person and then
    belong to whoever maintains the wiki; a run that overwrote one would undo
    an editor's work with no record that it had. The data pages are the only
    ones this project can regenerate, so they are the only ones it may send.

    Raises:
        NotOurs: If any page is not a ``Module:*/data.json`` under the JSON
            content model. **Refused rather than skipped**: a page reaching
            this list is a change somebody made deliberately, and silently
            dropping it would hide the decision rather than settle it.
    """
    for page in pages:
        if not page.title.endswith(DATA_SUFFIX) or page.content_model != JSON_MODEL:
            raise NotOurs(
                f"{page.title!r} is not a {DATA_SUFFIX} page under the "
                f"{JSON_MODEL!r} model; the bot sends data, not presentation"
            )
    return list(pages)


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
                "nameKey": _name_key(str(one.display_name or key)),
                "internalName": key,
                "order": one.order,
                "effect": _said(one.desc),
                "bonus": one.bonus,
                "effectUpgraded": _said(one.desc2),
                "bonusUpgraded": one.bonus2,
                "recycleCrystals": one.recycle_crystals,
                "tournamentPower": one.tournament_power,
                "tournamentPowerPlus": one.tournament_power_plus,
                "upgradeGems": _gems(one.upgrade_gems),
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


def _gems(cost: int | None) -> int | None:
    """What upgrading a companion costs, or None where it cannot be bought.

    **A sentinel is not a price.** Seven rows carry 9999, and publishing it
    would put a cost on the page for companions Pet Mart+ does not sell.
    """
    return None if cost == NOT_FOR_SALE else cost


def _talent_said(text: object) -> str:
    """One of the game's talent strings as a template call can carry it.

    Three substitutions, and each is forced rather than chosen. The underscore
    is the game's space. **The pipe is the game's line break and cannot survive
    a template call**, where it would start a new parameter and silently take
    the rest of the sentence with it. And ``{`` and ``}`` are left exactly
    alone: here they are the two value slots, which is the opposite of what
    they mean in a companion's text, where the number is already written and
    the brace stands for a plus.
    """
    return str(text).replace("_", " ").replace("|", "<br/>")


def _scaling(one: object) -> dict[str, Any]:
    """One scaling as three fields, or three blanks where there is none."""
    func = getattr(one, "func", "") if one is not None else ""
    return {
        "form": str(func),
        "x1": getattr(one, "x1", None) if one is not None else None,
        "x2": getattr(one, "x2", None) if one is not None else None,
    }


def _name_key(name: str) -> str:
    """A talent's name in a form a Cargo query can carry.

    Used for companions as well as talents. **No companion name carries an
    apostrophe today** -- 93 of 93 are clean -- but 18 talent names do, and the
    two lists are written by the same person about the same game; waiting for
    the first one to arrive would mean discovering it as a broken page.

    **Apostrophes are removed, not escaped.** Cargo strips backslashes before
    building SQL, so an apostrophe cannot be escaped into a query -- it ends
    the string and the query fails. Two apostrophes are also italic markup,
    which eats the opening quote as well. Removing them sidesteps both, and
    across the game's 390 distinct talent names it produces **no collisions**.

    Computed here rather than in wikitext so that a page never has to do it: 18
    names carry an apostrophe and the value a query template receives may be
    HTML-escaped, so the same strip written on the wiki has two spellings to
    catch and one chance to be wrong.
    """
    return name.replace("'", "")


def talent_rows(source: Source) -> list[dict[str, Any]]:
    """Every talent the game defines, by the id it indexes them with.

    **Keyed by id and not by name.** 680 rows carry 390 distinct names, and the
    same talent appears on as many as four class tabs; a table keyed by name
    would lose rows and join the wrong ones together.
    """
    rows: list[dict[str, Any]] = []
    for _key, one in source.repo(TalentRepo).items():
        first = _scaling(one.detail.first)
        second = _scaling(one.detail.second)
        active = one.active
        rows.append(
            {
                "id": one.id,
                "name": str(one.name),
                "nameKey": _name_key(str(one.name)),
                "description": _talent_said(one.detail.description),
                "bonus": _talent_said(one.detail.bonus),
                "form1": first["form"],
                "x1": first["x1"],
                "x2": first["x2"],
                "form2": second["form"],
                "y1": second["x1"],
                "y2": second["x2"],
                "cooldown": active.cooldown if active else None,
                "actionTime": active.cast_time if active else None,
                "manaCost": active.mana_cost if active else None,
                "enhancement": _talent_said(one.enhancement),
            }
        )
    rows.sort(key=lambda row: row["id"])
    return rows


def talent_tab_rows(source: Source) -> list[dict[str, Any]]:
    """Which talents each tab shows, and where.

    **The arrangement is its own table.** A talent sits on up to four tabs and
    the tabs are what a class page asks about, so joining the two in one table
    would repeat every talent's description once per tab it appears on.
    """
    rows: list[dict[str, Any]] = []
    talents = {one.id: one for _key, one in source.repo(TalentRepo).items()}
    for name, tree in source.repo(TalentTreeRepo).items():
        for at, which in enumerate(tree.talents):
            one = talents.get(int(which))
            if one is None:
                continue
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


def talent_data(source: Source, version: str) -> DataPage:
    """The talents themselves, one row each.

    **The arrangement is a separate page.** A talent and the tabs that show it
    are two tables and two things a reader asks about; keeping them apart means
    a build that only moves a talent between tabs leaves this page untouched.
    """
    rows = talent_rows(source)
    payload = {
        "_generated": {
            "by": "IdleonWikiBot",
            "from": version,
            "notice": NOTICE,
            "talents": len(rows),
        },
        "talents": rows,
    }
    return DataPage(
        title="Module:Talent/data.json",
        text=json.dumps(payload, ensure_ascii=False, indent=1) + "\n",
        content_model=JSON_MODEL,
        filename="Talent-data.json",
    )


def talent_tab_data(source: Source, version: str) -> DataPage:
    """Which talents each tab shows, and where."""
    rows = talent_tab_rows(source)
    payload = {
        "_generated": {
            "by": "IdleonWikiBot",
            "from": version,
            "notice": NOTICE,
            "tabSlots": len(rows),
            "tabs": len({one["tab"] for one in rows}),
        },
        "tabs": rows,
    }
    return DataPage(
        title="Module:TalentTab/data.json",
        text=json.dumps(payload, ensure_ascii=False, indent=1) + "\n",
        content_model=JSON_MODEL,
        filename="TalentTab-data.json",
    )


def pages(source: Source, version: str) -> list[DataPage]:
    """Every page this project owns, for one build.

    Only the data page is generated. The module, the store template and the
    page that runs it are written once by a person and do not change with a
    build, so they are not rewritten every run -- a page nothing has to say
    anything new about should not appear in a diff.
    """
    return [
        companion_data(source, version),
        talent_data(source, version),
        talent_tab_data(source, version),
    ]
