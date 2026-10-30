"""``Module:ItemSource/data.json``: every way the game gives out an item."""

from __future__ import annotations

import json
import string
from typing import Any

from idleonwikibot.core.wiki.cargo_fields import item_field
from idleonwikibot.core.wiki.data_page import JSON_MODEL, NOTICE, DataPage
from idleonwikibot.core.wiki.source import Source
from idleonwikibot.models._core.source_kind import SourceKind
from idleonwikibot.repos._core.names import NameSource
from idleonwikibot.repos._core.overrides import load, placeholder_names
from idleonwikibot.repos._core.places import Place
from idleonwikibot.repos.cards.card_repo import CardRepo
from idleonwikibot.repos.enemies.enemy_repo import EnemyRepo
from idleonwikibot.repos.items.item_source_repo import ItemSourceRepo
from idleonwikibot.repos.plumbing.text.display_name_repo import DisplayNameRepo

#: The place this page is filed under: ``places.toml``'s system.
PLACE = Place("Items")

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


#: The kinds named by an offer title the game writes in capitals.
SHOP_TITLED = frozenset({SourceKind.GemShop, SourceKind.LimitedSpecial})

#: The shop's own name, which a title adds nothing to.
SHOP_WORDS = frozenset({"gem", "shop"})

#: Where a bubble's cauldron page lives: ``Alchemy/<cauldron>``.
CAULDRON_PAGE = "Alchemy/{cauldron}"
#: The wiki's page of every town's shop; each town is a section of it, under the town's name.
VENDOR_PAGE = "Vendors"


def _words(text: str) -> set[str]:
    """A label's words, lowercased, punctuation dropped."""
    return {"".join(c for c in word if c.isalnum()) for word in text.lower().split()} - {""}


def _capitalised(text: str) -> str:
    """The game's capitals as a title: ``JUST ONE, PLEASE`` is ``Just One, Please``."""
    return string.capwords(text)


def _presented(source: Source, item: str, one: Any, said: dict[str, Any]) -> None:
    """Apply the wiki's naming to one row, in place.

    - **A Gem Shop or Limited Special row keeps its offer title only where the
      title says more than the item's name.** The game writes every offer in
      capitals, and many Limited Specials are titled with the item's own name;
      such a title is dropped, and a kept one is capitalised as a title.
      The module draws the shop's link before it.
    - **A Liquid Shop purchase's title** is capitalised the same way.
    - **A bubble links its cauldron's page at its own heading**:
      ``Alchemy/Kazam Cauldron#Level_Up_Gift``, the heading being the bubble's
      name capitalised. The bubble's reference is its cauldron.
    - **A vendor** links its town's section of the vendors page.
    - **A drop or a dungeon the game leaves unnamed** takes the name and page
      `overrides/wiki/source_names.toml` gives its reference.
    """
    name = str(one.name or "")
    if one.kind in SHOP_TITLED:
        title = _capitalised(name)
        mine, theirs = _words(title), _words(source.item_name(item))
        said["name"] = (
            "" if not mine or mine <= SHOP_WORDS or mine <= theirs or theirs <= mine else title
        )
    elif one.kind == SourceKind.LiquidShop:
        said["name"] = _capitalised(name)
    elif one.kind == SourceKind.Bubble and one.reference:
        heading = _capitalised(name)
        said["name"] = heading
        said["page"] = CAULDRON_PAGE.format(cauldron=one.reference) + "#" + heading.replace(" ", "_")
    elif one.kind == SourceKind.Vendor and name:
        said["page"] = VENDOR_PAGE + "#" + name.replace(" ", "_")
    elif one.kind in (SourceKind.Drop, SourceKind.Dungeon) and one.reference in _unnamed_sources():
        said["name"], said["page"] = _unnamed_sources()[one.reference]


def published_name(source: Source, item: str, one: Any) -> str:
    """A source's name as the item's sources list publishes it."""
    said: dict[str, Any] = {"name": _source_name(source, one)}
    _presented(source, item, one, said)
    return str(said.get("name") or "")


def _own_monster_first(source: Source, item: str, held: list[Any]) -> list[Any]:
    """A card's list with its own monster's drop row first, the rest in order."""
    card = source.repo(CardRepo).get(item.removeprefix("Cards")) if item.startswith("Cards") else None
    if card is None:
        return held
    monster = str(card.monster)
    return sorted(held, key=lambda one: not (one.kind == SourceKind.Drop and one.reference == monster))


def _unnamed_sources() -> dict[str, tuple[str, str]]:
    """`overrides/wiki/source_names.toml`: a drop reference to its name and page."""
    return {
        str(one["reference"]): (str(one["name"]), str(one["page"]))
        for one in load("source_names").get("source", [])
    }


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
    Cargo hands back. A card's own monster's drop row comes first.

    `origin` says **which part of the bot claimed this**, and it is the one
    column here that is not about the game: a row saying `DropTableRepo` is a
    row whose evidence can be found again. It is what makes a disagreement with
    the wiki's own tables a question somebody can answer.

    **Not every kind the bot finds is worth a row.** `Code` is where the game
    hands an item over from its own code rather than from a table, and what it
    can be told about the occasion is `Killing a monster` or nothing at all.
    That is not a source a reader can act on, so those rows are not published.

    A source no route reads from the game is written on the item's own page
    (`{{ItemWrittenSourceStore}}`), not here.
    """
    rows: list[dict[str, Any]] = []
    for item, held in source.repo(ItemSourceRepo).items():
        # Filtered before numbering: `ordering` is the source's place in the
        # item's list, and skipping mid-count would leave gaps in it.
        from_game = _own_monster_first(
            source, item, [one for one in held.sources if one.kind not in NOT_PUBLISHED])
        for at, one in enumerate(from_game, start=1):
            said = one.model_dump(by_alias=True)
            said["name"] = _source_name(source, one)
            # A quest's reference is its NPC, linked by the page's title.
            if one.kind == SourceKind.Quest and one.reference:
                said["reference"] = source.npc_name(str(one.reference))
            # A skilling node's page, where the source has none of its own.
            skill = _skilling(source, one)
            if skill and not said.get("page"):
                said["page"] = skill[0]
            said["condition"] = _condition(source, one.condition)
            _presented(source, item, one, said)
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
