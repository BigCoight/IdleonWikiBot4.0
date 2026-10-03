"""``Module:ItemSource/data.json``: every way the game gives out an item."""

from __future__ import annotations

import json
from typing import Any

from idleonwikibot.core.wiki.source import Source
from idleonwikibot.core.wiki.subjects.shared import (
    JSON_MODEL,
    NOTICE,
    DataPage,
    item_field,
)
from idleonwikibot.models.enums.source_kind import SourceKind
from idleonwikibot.repos.enemy.enemy_repo import EnemyRepo
from idleonwikibot.repos.item.item_source_repo import CUSTOM_ORIGIN, ItemSourceRepo
from idleonwikibot.repos.misc.display_name_repo import DisplayNameRepo
from idleonwikibot.repos.names import NameSource
from idleonwikibot.repos.overrides import load, placeholder_names

#: What one source row carries, in the order the declaration lists it. `name`
#: is published as `SourceName`: a query joining this to `ItemData` has both
#: tables' names in scope, and two columns called `Name` is how the wrong one
#: gets drawn.
SOURCE_FIELDS: tuple[str, ...] = (
    "kind",
    "reference",
    "name",
    "page",
    "quantity",
    "chance",
    "table",
    "rolls",
    "namedBy",
    "origin",
    "runtime",
    "condition",
    "when",
    "gone",
)


def _skill_drops() -> dict[str, tuple[str, str]]:
    """The game's `afkType` to the wiki's page and label for that skill."""
    return {
        str(one["afk_type"]): (str(one["page"]), str(one["label"]))
        for one in load("skill_drops")["skill"]
    }


def _skilling(source: Source, one: Any) -> tuple[str, str] | None:
    """The page and label a skilling node's drops link to, or None.

    A node is not a monster and the wiki gives it no page of its own: it links
    the skill's Drops section and labels it with the skill and the node, so
    `Copper` is written ``[[Mining#Drops|Mining Copper]]``. That holds even
    where the node does have a page -- `Copper Vein` exists and the drop tables
    do not use it.

    **Which skill is the game's answer, not ours.** `MonsterDetails.afkType`
    says MINING, CHOPPIN, CATCHING, FISHING or SPELUNKING on the 60 nodes and
    FIGHTING on everything else, so a forge or a bug nest is not swept in by a
    name that looks like a node's. `overrides/tables/skill_drops.toml` holds
    only the wiki's half of it.
    """
    if one.kind != SourceKind.Drop or not one.reference:
        return None
    enemy = source.repo(EnemyRepo).get(one.reference)
    if enemy is None or enemy.details is None:
        return None
    return _skill_drops().get(str(enemy.details.afk_type))


def _source_name(source: Source, one: Any) -> str:
    """A drop's source as the wiki spells it, and every other kind unchanged.

    `ItemSourceRepo` stores what the game calls a monster, which is right for the
    repository and wrong on a page: the game says ``Bronze Chest(W1)`` where
    the wiki has always written ``Dewdrop Bronze Chest``, naming the colosseum
    rather than the world. Applying the wiki's own naming is the renderer's
    job and this is the renderer, so it happens on the way out and the
    repository keeps saying what the game says.

    **Only a drop is renamed.** Its `reference` is a monster and
    `Source.enemy_name` knows what to do with one. A quest's reference is an
    NPC and its name is the quest; a vendor's is a map index and its name is
    the town. Neither is a monster and neither would survive the lookup.

    **An id is never published as a name.** `enemy_name` answers with the
    internal id where nothing spells one out, which is the right answer to
    `what is this` and the wrong one to print on a page -- `GrasslandsBoss` on
    46 rows reads as a typo rather than as the gap it is. Where that is all the
    resolver has, the name stays empty and `NamedBy` goes on saying so.

    **A name the repository never found is filled where the resolver has one.**
    103 drop rows arrive unnamed and the resolver names 28 of them -- the
    fishing spots, which the drop tables reference but do not spell out. Those
    are a real name from the game, not a guess, and leaving them empty would
    hide a source the bot can see.
    """
    was = (one.name or "").strip()
    if one.kind != SourceKind.Drop or not one.reference:
        return was
    # `resolved` is the question, `enemy_name` is the answer. Asking whether
    # the name came back equal to the id would blank the mining nodes, whose
    # name is their id: `Copper` names the vein on 15 rows and is not a
    # fallback. `resolved` says None where nothing names one, which is the
    # thing actually being asked.
    known = source.repo(DisplayNameRepo).resolved(NameSource.MONSTER, one.reference)
    if known is None or known.strip().lower() in placeholder_names():
        return ""
    found = source.enemy_name(one.reference).strip() or was
    skill = _skilling(source, one)
    # `Mining Copper`, not `Copper`: the label the wiki writes beside the
    # skill's Drops section, and the node alone would read as an ore.
    return f"{skill[1]} {found}" if skill and found else found


def _condition(source: Source, condition: str) -> str:
    """What a source waits on, as the page shows it.

    A quest is linked to the NPC's section that offers it, as the enemy pages
    link it; the game's own words for any other condition are kept as they are.
    """
    if not condition:
        return ""
    found = source.quest(condition)
    if found is None:
        return condition
    npc, title = found
    return f"([[{npc}#{title}|{npc}]])"


#: Kinds the bot works out but does not publish. A `Code` source names the
#: handler that granted the item, which reads as `Killing a monster` at best and
#: as nothing at all on a third of them.
NOT_PUBLISHED = frozenset({SourceKind.Code})


def item_source_data(source: Source, version: str) -> DataPage:
    """Every way the game gives out an item, one row per way.

    6,284 rows over 1,977 items, against the wiki's own cache of 2,041 rendered
    blobs. **Ours is structured where theirs is a sentence**, so a page can ask
    for drops above a rate, or every item a vendor sells, which the blob cannot
    answer at all.

    `ordering` is the source's place in that item's list, published so a page
    can draw them in the order the bot found them rather than whatever order
    Cargo hands back.

    `origin` says **which part of the bot claimed this**, and it is the one
    column here that is not about the game: a row saying `DropTableRepo` is a
    row whose evidence can be found again. It is what makes a disagreement with
    the wiki's own tables a question somebody can answer.

    **Not every kind the bot finds is worth a row.** `Code` is where the game
    hands an item over from its own code rather than from a table, and what it
    can be told about the occasion is `Killing a monster` or nothing at all.
    That is not a source a reader can act on, so those rows are not published.

    **Only what the game says.** The sources a person wrote down --
    `custom_sources.toml`, whose evidence is the wiki rather than the bundle --
    are not here. They are published to `WrittenSourceData` instead, on the page
    of the item each is about, beside the wiki's own hand-written rows. A table
    holding both kinds cannot be asked which it is looking at.
    """
    rows: list[dict[str, Any]] = []
    for item, held in source.repo(ItemSourceRepo).items():
        # Filtered before numbering: `ordering` is the source's place in the
        # item's list, and skipping mid-count would leave gaps in it.
        from_game = [
            one for one in held.sources
            if one.origin != CUSTOM_ORIGIN and one.kind not in NOT_PUBLISHED
        ]
        for at, one in enumerate(from_game, start=1):
            said = one.model_dump(by_alias=True)
            said["name"] = _source_name(source, one)
            # A quest's reference is its NPC, linked by the page's title.
            if one.kind == SourceKind.Quest and one.reference:
                said["reference"] = source.npc_name(str(one.reference))
            # A skilling node's page, where the item has not already been given
            # one by hand: `custom_sources.toml` is a person's decision and
            # outranks a rule.
            skill = _skilling(source, one)
            if skill and not said.get("page"):
                said["page"] = skill[0]
            said["condition"] = _condition(source, one.condition)
            # The editions or periods a time-limited source ran in, and whether
            # the current build no longer gives the item that way.
            said["when"] = ", ".join(one.when)
            said["gone"] = not one.available
            row: dict[str, Any] = {"item": item, "ordering": at}
            for field in SOURCE_FIELDS:
                row.update(item_field(field, said.get(field)))
            rows.append(row)
    payload = {
        "_generated": {
            "by": "IdleonWikiBot",
            "from": version,
            "notice": NOTICE,
            "items": len(source.repo(ItemSourceRepo).items()),
            "sources": len(rows),
        },
        "sources": rows,
    }
    return DataPage(
        title="Module:ItemSource/data.json",
        text=json.dumps(payload, ensure_ascii=False, indent=1) + "\n",
        content_model=JSON_MODEL,
        filename="ItemSource-data.json",
    )
