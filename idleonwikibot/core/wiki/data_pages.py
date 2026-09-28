"""The pages this project owns outright, as against the pages it renders.

Every other page here is one the wiki already has and people write on. The
data pages are different: **nothing but this bot writes them**, they are
created by it, and a person editing one is editing something the next run
replaces. They carry that warning on their face, because a warning anywhere
else is a warning nobody reads.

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
`Module:Bribes/data.json` is a Lua module with its data on a ``/data.json``
subpage, and every page below is named the same way. `Module:Gemshop/data.json`
already existed under that convention and is written here rather than
duplicated under a new title.

**The data page is JSON and the wiki knows it.** A ``Module:*.json`` page has
the ``json`` content model, which the wiki validates on save -- so a data page
that is not valid JSON is refused there rather than published broken here.
"""

from __future__ import annotations

import json
import math
import re
import string
from collections.abc import Container, Sequence
from dataclasses import dataclass
from fractions import Fraction
from typing import Any

from idleonwikibot.core.bonuses import marks
from idleonwikibot.core.wiki import npc as npc_module
from idleonwikibot.core.wiki.source import Source
from idleonwikibot.models.enums.source_kind import SourceKind
from idleonwikibot.models.enums.use_kind import UseKind
from idleonwikibot.models.misc.tiered_upgrade import ArmoryUpgrade
from idleonwikibot.repos.arcade.arcade_bonus_repo import ArcadeBonusRepo
from idleonwikibot.repos.enemy.enemy_repo import EnemyRepo
from idleonwikibot.repos.item.item_repo import ItemRepo
from idleonwikibot.repos.item.item_set_repo import ItemSetRepo
from idleonwikibot.repos.item.recipe_repo import RecipeRepo
from idleonwikibot.repos.item.source_repo import CUSTOM_ORIGIN, SourceRepo
from idleonwikibot.repos.item.uses_repo import UsesRepo
from idleonwikibot.repos.misc.companion_repo import CompanionRepo
from idleonwikibot.repos.misc.display_name_repo import DisplayNameRepo
from idleonwikibot.repos.misc.gem_shop_repo import GemShopRepo
from idleonwikibot.repos.misc.readout_repo import ReadoutRepo
from idleonwikibot.repos.misc.tome_repo import TomeRepo
from idleonwikibot.repos.misc.upgrades.armory_upgrade_repo import ArmoryUpgradeRepo
from idleonwikibot.repos.names import NameSource
from idleonwikibot.repos.npc.account_wide_quest_repo import AccountWideQuestRepo
from idleonwikibot.repos.npc.npc_repo import NpcRepo
from idleonwikibot.repos.overrides import load, placeholder_names
from idleonwikibot.repos.talent.talent_repo import TalentRepo
from idleonwikibot.repos.talent.talent_tree_repo import TalentTreeRepo
from idleonwikibot.repos.world7.spelunking.amber_repo import AmberRepo
from idleonwikibot.repos.world7.spelunking.chapter_repo import ChapterRepo
from idleonwikibot.repos.world7.spelunking.discovery_repo import DiscoveryRepo
from idleonwikibot.repos.world7.spelunking.elixir_repo import ElixirRepo
from idleonwikibot.repos.world7.spelunking.haul_repo import HaulRepo
from idleonwikibot.repos.world7.spelunking.tunnel_repo import TunnelRepo
from idleonwikibot.repos.world7.spelunking.upgrade_repo import UpgradeRepo
from idleonwikibot.repos.world7.sushi_repo import SushiRepo
from idleonwikibot.repos.world7.sushi_station_upgrade_repo import (
    SushiStationUpgradeRepo,
)

#: What the game writes as a companion's bonus for a row it has not released.
#: The developer's own sentence, and a better answer than anything derived.
SHELVED = "Not officially in the game and may never be"

#: What the game writes for a companion Pet Mart+ does not sell. Not a price:
#: the seven rows carrying it are Glunko Supreme and the six Champion tiers,
#: none of which the shop offers.
NOT_FOR_SALE = 9999

#: Item id prefixes the gem shop uses for its own services rather than for
#: things the game holds elsewhere. They resolve in the item data and the name
#: they resolve to is a placeholder shared across the block.
PLACEHOLDER_IDS = ("GemP", "GemQ", "Pdaily")

#: What the gem shop writes where a purchase has no limit. Not a count: the
#: 31 rows carrying it are the card packs, the arcade balls, the obol stacks
#: and Cosmic Candy, none of which stops after a hundred thousand.
UNLIMITED = 100000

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
    rows: list[dict[str, Any]] = []
    for key, one in source.repo(CompanionRepo).items():
        if _said(one.desc) == SHELVED:
            continue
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
                "upgradeCost": _cost(one.upgrade_cost),
                "group": one.group,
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

    Two substitutions, both of them the game's own spelling rather than this
    project's.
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


def _cost(cost: int | None) -> int | None:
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


def gem_shop_rows(source: Source) -> list[dict[str, Any]]:
    """Everything the gem shop sells, in the order the shop draws it.

    **The slots the shop does not sell are dropped here**, and not by
    `GemShopRepo`, which keeps the grid whole for consumers that index it by
    position. 35 of the shop's 144 are not purchases: 33 shipped filled in with
    `NAME_OF_ITEM` and no price, which a page renders as rows reading "Name Of
    Item" against a cost of -1, and two more carrying a name and a price but no
    item at all.

    `slot` is kept even though the empties are not, so a slot the game fills in
    a later build is drawn where the game draws it. The shop's lists are eight
    long and mostly not full -- Time Candy sells four, then nothing until the
    eighth.

    **`itemDisplayName` is empty for 37 of the 111.** The shop sells services
    as well as items -- gem bundles, daily resets, chat rings -- and those rows
    name no item the game holds elsewhere. A page wanting a picture falls back
    to the purchase's own name.

    **A section is queried by `sectionKey`, not by its name.** `Dailies N'
    Resets` carries an apostrophe, and a section name reaching a Cargo query
    ends the SQL string early: `Section='Dailies N' Resets'`. The same reason
    `nameKey` exists, and the same fix.
    """
    # Asked of the renderer rather than read off the row: what the wiki calls a
    # thing is the renderer's answer, and a page taking the repository's instead
    # would print the game's name beside another page printing the wiki's.
    named = {key: source.item_name(key) for key, _ in source.repo(ItemRepo).items()}
    rows: list[dict[str, Any]] = []
    order = 0
    for _key, one in source.repo(GemShopRepo).items():
        if not one.sold:
            continue
        name = _shop_name(str(one.shop_name))
        order += 1
        rows.append(
            {
                "name": name,
                "nameKey": _name_key(name),
                "internalName": str(one.item),
                "itemDisplayName": _item_named(named, str(one.item)),
                "tab": one.tab,
                "section": one.section,
                "sectionKey": _name_key(one.section),
                "slot": one.slot,
                "order": order,
                "description": _says(str(one.description))[0],
                "totalBonus": _says(str(one.description))[1],
                "cost": _whole(one.cost),
                "maxPurchases": _limit(one.max_purchases),
                "quantity": one.quantity,
                "costIncrement": _whole(one.cost_increment),
                "no": _whole(one.x1),
            }
        )
    return rows


def _item_named(named: dict[str, str], item: str) -> str:
    """The item's own name, where the game actually holds one.

    **The shop's own ids carry a placeholder rather than a name.** Every
    ``GemP``/``GemQ`` id resolves in the item data, and the name it resolves to
    is shared: `Infinite Forge` sits on 23 of them and `Strung Jewels` on 23
    more, so Royal Egg Cap, Richelin Kitchen and Console Chip all read as
    `Infinite Forge`. `Pdaily` ids are the same. Those rows are the shop's own
    services rather than items it hands over, and their name is the purchase's.

    `DONTFILL` is the game's word for a row it has not written; 278 items carry
    it.

    Returns empty where there is no name, which is a page's cue to fall back to
    the purchase's own. The renderer hands back the id where nothing names a
    row, so that is what "no name" looks like here.
    """
    if item.startswith(PLACEHOLDER_IDS):
        return ""
    name = named.get(item, "")
    return "" if name in ("", item) else name


def _whole(number: object) -> object:
    """A price as a number rather than as a float.

    Every cost, increment and index the shop holds is a whole number, and the
    game stores them as floats. Lua writes a float back out with its point on,
    so a price left alone reaches the page as ``160.0``.
    """
    if number is None:
        return None
    value = float(number)  # type: ignore[arg-type]
    return int(value) if value.is_integer() else value


def _limit(most: int | None) -> int | None:
    """How many times a purchase can be made, or None where there is no limit.

    **A sentinel is not a count.** 31 rows carry 100000 -- the card packs, the
    arcade balls, the obol stacks, Cosmic Candy -- and none of them is a shop
    that stops after a hundred thousand. The wiki already draws these as an
    infinity, and a limit of None is what says so.
    """
    return None if most == UNLIMITED else most


def _shop_name(name: str) -> str:
    """A purchase named as a reader sees it rather than as the game shouts it.

    The shop writes `JUST_ONE,_PLEASE`; the underscores are already spaces by
    the time a `DisplayText` field holds it, and the capitals are the game's
    house style rather than the name. Lowercased before capitalising so the
    shouting does not survive.
    """
    return string.capwords(str(name).lower())


def gem_shop_data(source: Source, version: str) -> DataPage:
    """What the gem shop sells, one row each.

    Written to the title the wiki already uses for this data, so the module and
    the page reading it keep the names they have.
    """
    rows = gem_shop_rows(source)
    payload = {
        "_generated": {
            "by": "IdleonWikiBot",
            "from": version,
            "notice": NOTICE,
            "purchasables": len(rows),
            "sections": len({one["section"] for one in rows}),
        },
        "purchasables": rows,
    }
    return DataPage(
        title="Module:Gemshop/data.json",
        text=json.dumps(payload, ensure_ascii=False, indent=1) + "\n",
        content_model=JSON_MODEL,
        filename="Gemshop-data.json",
    )


def quest_rows(source: Source) -> list[dict[str, Any]]:
    """Every quest an NPC offers, rendered as the page's columns.

    **The rendering is `core.wiki.npc`'s, not a second copy.** That module
    already turns a quest into the six parameters `Template:Quest` takes, and
    it is what `wiki-upload` sends; a reward written one way here and another
    way there would be two answers to the same question.

    `AccountWide` and `Reclaimable` are the game's: 95 quests are named in
    `AccountWideQuests` and 40 in `QuestsToRECLAIM`. `Daily` and `Notes` are
    not in the game at all and stay the wiki's.
    """
    account_wide = {
        str(one.quest) for _key, one in source.repo(AccountWideQuestRepo).items()
    }
    reclaimable = {str(one) for one in source.repo(NpcRepo).section("QuestsToRECLAIM")}

    rows: list[dict[str, Any]] = []
    for key, one in source.repo(NpcRepo).items():
        npc_name = source.npc_name(str(key))
        for order, quest in enumerate(one.quests, start=1):
            name = str(quest.name)
            rows.append(
                {
                    "npc": npc_name,
                    "npcKey": _name_key(npc_name),
                    "name": name,
                    "nameKey": _name_key(name),
                    "internalName": str(quest.internal_name),
                    "order": order,
                    "text": npc_module._summary(str(quest.text)),
                    "difficulty": quest.difficulty,
                    "requirements": npc_module._requirements(quest, source),
                    "consumed": "Yes" if quest.consume_items else "No",
                    "rewards": ", ".join(
                        npc_module.component(part, source) for part in quest.rewards
                    ),
                    "accountWide": _yes(str(quest.internal_name) in account_wide),
                    "reclaimable": _yes(str(quest.internal_name) in reclaimable),
                }
            )
    return rows


def _yes(flag: bool) -> str:
    """A flag as the wiki's quest table writes one."""
    return "Yes" if flag else "No"


def npc_rows(source: Source) -> list[dict[str, Any]]:
    """Each NPC's infobox facts.

    **Only the world is the game's.** It comes from the seven `RANDOlist`
    entries grouping NPCs by world. Location and type are the wiki's, written
    down in `overrides/tables/npc_heads.toml` because the game says neither.

    The three joke fields are the wiki's: no section holds a star sign, a
    maiden name or a birth weight. `NpcHeadRepo` takes the values recorded in
    `npc_heads.toml` and rolls the rest from the NPC's name.

    **The note is not here.** It is written on the NPC's own article, which is
    where somebody adding one looks.
    """
    rows: list[dict[str, Any]] = []
    for key, one in source.repo(NpcRepo).items():
        head = one.head
        name = source.npc_name(str(key))
        rows.append(
            {
                "name": name,
                "nameKey": _name_key(name),
                "internalName": str(one.internal_name),
                "world": str(getattr(head, "world", "") or ""),
                "location": str(getattr(head, "location", "") or ""),
                "kind": str(getattr(head, "kind", "") or ""),
                "questCount": len(one.quests),
                "dialogueLines": len(npc_module.spoken(one)),
                "birthWeight": getattr(head, "birth_weight", None) if head else None,
                "starSign": str(getattr(head, "star_sign", "") or ""),
                "mothersMaidenName": str(getattr(head, "mothers_maiden_name", "") or ""),
            }
        )
    rows.sort(key=lambda row: row["name"])
    return rows


def npc_data(source: Source, version: str) -> DataPage:
    """The NPCs themselves, one row each."""
    rows = npc_rows(source)
    payload = {
        "_generated": {
            "by": "IdleonWikiBot",
            "from": version,
            "notice": NOTICE,
            "npcs": len(rows),
        },
        "npcs": rows,
    }
    return DataPage(
        title="Module:NPC/data.json",
        text=json.dumps(payload, ensure_ascii=False, indent=1) + "\n",
        content_model=JSON_MODEL,
        filename="NPC-data.json",
    )


def dialogue_rows(source: Source) -> list[dict[str, Any]]:
    """Every line an NPC says, in the order it says them.

    1,550 lines across 121 NPCs, 348 of which carry a quest's title. **A title
    does not make a line a quest**: two lines carry one without being quests,
    which is why this table and the quest table are separate rather than joined.
    """
    rows: list[dict[str, Any]] = []
    for key, one in source.repo(NpcRepo).items():
        name = source.npc_name(str(key))
        for position, line in npc_module.spoken(one):
            rows.append(
                {
                    "npc": name,
                    "npcKey": _name_key(name),
                    "position": position,
                    "text": npc_module._said(str(line.text)),
                    "quest": str(line.name),
                }
            )
    return rows


def dialogue_data(source: Source, version: str) -> DataPage:
    """What every NPC says, one row per line."""
    rows = dialogue_rows(source)
    payload = {
        "_generated": {
            "by": "IdleonWikiBot",
            "from": version,
            "notice": NOTICE,
            "lines": len(rows),
            "npcs": len({one["npc"] for one in rows}),
        },
        "lines": rows,
    }
    return DataPage(
        title="Module:NPCDialogue/data.json",
        text=json.dumps(payload, ensure_ascii=False, indent=1) + "\n",
        content_model=JSON_MODEL,
        filename="NPCDialogue-data.json",
    )


def quest_data(source: Source, version: str) -> DataPage:
    """Every NPC's quests, one row each."""
    rows = quest_rows(source)
    payload = {
        "_generated": {
            "by": "IdleonWikiBot",
            "from": version,
            "notice": NOTICE,
            "quests": len(rows),
            "npcs": len({one["npc"] for one in rows}),
        },
        "quests": rows,
    }
    return DataPage(
        title="Module:Quest/data.json",
        text=json.dumps(payload, ensure_ascii=False, indent=1) + "\n",
        content_model=JSON_MODEL,
        filename="Quest-data.json",
    )


def tome_level(position: int) -> int:
    """The account level a tome line unlocks at, by its place in the list.

    The game's own `Summoning.TomeLvReq`, which reproduces every one of the
    118 levels the wiki lists by hand::

        40t + 5max(0, t-35) + 10max(0, t-60) + 10max(0, t-80) + 15max(0, t-100) + 350

    **Worth publishing rather than typing** because a line added in the middle
    moves the level of every line after it, which by hand is an edit to the
    whole table.

    Copied rather than read from the bundle, so a build that moves a breakpoint
    leaves this stale; `tests` holds the check against the extracted logic.
    """
    return (
        40 * position
        + 5 * max(0, position - 35)
        + 10 * max(0, position - 60)
        + 10 * max(0, position - 80)
        + 15 * max(0, position - 100)
        + 350
    )


def tome_rows(source: Source) -> list[dict[str, Any]]:
    """Every line the tome scores, in the order the interface lists them."""
    rows: list[dict[str, Any]] = []
    for key, one in source.repo(TomeRepo).items():
        rows.append(
            {
                "name": str(key),
                "nameKey": _name_key(str(key)),
                "position": one.ui_position,
                "unlockLevel": tome_level(int(one.ui_position)),
                "keyQuantity": one.key_quantity,
                "totalValue": one.total_value,
                "scaling": str(one.scaling),
                "scalingId": one.scaling_id,
            }
        )
    rows.sort(key=lambda row: row["position"])
    return rows


def tome_data(source: Source, version: str) -> DataPage:
    """The tome's lines, one row each."""
    rows = tome_rows(source)
    payload = {
        "_generated": {
            "by": "IdleonWikiBot",
            "from": version,
            "notice": NOTICE,
            "lines": len(rows),
        },
        "lines": rows,
    }
    return DataPage(
        title="Module:Tome/data.json",
        text=json.dumps(payload, ensure_ascii=False, indent=1) + "\n",
        content_model=JSON_MODEL,
        filename="Tome-data.json",
    )


def spelunking_rows(source: Source) -> list[dict[str, Any]]:
    """Every rock a tunnel turns up, in the order the tunnel turns them up.

    **A lore boss is a rock**, in the same section and the same eight columns as
    the pebbles around it. What marks one is its depth: a tunnel's boss is the
    rock whose minimum depth is the tunnel's boss depth, which picks out exactly
    one rock in each of the ten tunnels. It is published as a flag so a page can
    draw the bosses as their own table without knowing that rule.

    **A tunnel's own facts are not copied onto its rocks.** The name and the
    lore bonus belong to :func:`spelunking_tunnel_rows`, and a page that wants
    them beside a rock joins the two tables on the tunnel's number. Carrying a
    copy here would put one fact in two places and make a tunnel's bonus
    findable only through whichever rock happened to hold it.

    ``powRequirement`` is the game's own arithmetic, not a reading of the wiki's
    table: ``100 x the tunnel's factor x the rock's base``. Where the rock
    scales infinitely the game raises ``powMulti`` to the depth past the rock's
    first, and that part is left to whoever draws it -- it depends on how deep
    the player is, which is not a fact about the rock.
    """
    tunnels = {
        int(one.index): one for _key, one in source.repo(TunnelRepo).items()
    }
    factor: dict[int, float] = {}
    for _key, rock in source.repo(DiscoveryRepo).items():
        if rock.tunnel_pow_factor is not None:
            factor.setdefault(int(rock.tunnel), float(rock.tunnel_pow_factor))

    rows: list[dict[str, Any]] = []
    order: dict[int, int] = {}
    for _key, rock in source.repo(DiscoveryRepo).items():
        index = int(rock.tunnel)
        tunnel = tunnels.get(index)
        order[index] = order.get(index, 0) + 1
        boss = tunnel is not None and int(rock.minimum_depth) == int(
            tunnel.boss_depth
        )
        rows.append(
            {
                "name": str(rock.name),
                "nameKey": _name_key(str(rock.name)),
                "tunnel": index,
                "order": order[index],
                "powRequirement": _whole(
                    float(rock.pow_base) * 100 * factor.get(index, 1.0)
                ),
                "powMulti": _whole(rock.pow_multi),
                "infinitePowScaling": int(float(rock.infinite_pow_scaling)),
                "health": _whole(rock.health),
                "amberMultiplier": _whole(rock.amber_multiplier),
                "minimumDepth": int(rock.minimum_depth),
                "isBoss": int(boss),
            }
        )
    rows.sort(key=lambda row: (row["tunnel"], row["order"]))
    return rows


def _named(name: str) -> bool:
    """Whether the game has given this a name or only a position.

    `placeholder_names()` knows `name` and does not know `Name11`, so the
    numbered shape is tested here as well. It is the second place to need it --
    the wiki sweep asks the same question -- which is a sign the shared list
    wants the shape rather than another entry.
    """
    plain = " ".join(name.replace("_", " ").lower().split())
    return bool(plain) and plain not in placeholder_names() and not re.fullmatch(
        r"name\s*\d+", plain
    )


def spelunking_tunnel_rows(source: Source) -> list[dict[str, Any]]:
    """Every tunnel the game has actually named.

    The section holds fifteen and ten have rocks. **The other five are not
    named**: the game writes ``Name11`` through ``Name15``, which is a position
    with nothing in it, and publishing one would put a placeholder on a page as
    though it were a place. They are dropped, and the ten that remain are
    exactly the ten with rocks.
    """
    counted: dict[int, int] = {}
    for _key, rock in source.repo(DiscoveryRepo).items():
        counted[int(rock.tunnel)] = counted.get(int(rock.tunnel), 0) + 1
    return [
        {
            "name": str(one.name),
            "nameKey": _name_key(str(one.name)),
            "position": int(one.index),
            "bossDepth": int(one.boss_depth),
            "loreBonus": str(one.lore_bonus),
            "rocks": counted.get(int(one.index), 0),
        }
        for _key, one in source.repo(TunnelRepo).items()
        if _named(str(one.name))
    ]


#: A parenthesised aside -- ``(You have ^ Discoveries)``. Whether it is a readout
#: is decided by :func:`_only_readout` on what is inside it, not by the brackets.
READOUT = re.compile(r"\([^()]*\)")

#: The marks no page can ever carry, from the one place that says so.
_NEVER = frozenset(
    sign for sign, mark in marks.VOCABULARY.items() if not mark.sayable
)


def _only_readout(text: str) -> bool:
    """Whether every mark in this text is one no page can ever carry.

    The test that separates a clause about the upgrade from a clause about the
    reader. *"You've found # of these so far"* has only ``#``, which is always a
    tally of the reader's own; *"the $ that does #x Damage"* has ``$`` beside it,
    and ``$`` is a number a page sometimes has -- so that clause is about the
    upgrade and stays whole.

    False for text with no mark in it at all, which is most text: a sentence
    with nothing to substitute is not a readout of anything.
    """
    found = {character for character in text if character in marks.VOCABULARY}
    return bool(found) and found <= _NEVER


def _says(description: str) -> tuple[str, str]:
    """One description split into what it does and what the game reads out.

    A shop description is `@`-separated lines, and some of what the game writes
    is a **readout of your own save** rather than anything about the upgrade:
    `Total Bonus:+$ POW`, `(You have ^ Discoveries)`, `You've found # of these so
    far`. Those say nothing on a page -- there is no save behind it -- and the
    wiki has never printed one.

    They are **split off rather than dropped**, so every word the game wrote is
    still published and a page chooses which part to show. What is left is the
    sentence that describes the upgrade, marks and all.

    Three shapes are split, and one principle picks all three: a clause whose
    only marks are ones no page can ever carry. It is applied to a whole
    `@`-separated part, to a parenthesised aside inside one, and to a trailing
    clause after the last comma.

    **A description is never emptied.** Where every part of it reads as a
    readout the whole thing is kept, because a row whose only sentence is about
    the reader still has to say something. `Min-Maxed Nova Blasts` is that row:
    its one sentence is *"the best tool you've unlocked, which is the $ that
    does #x Damage"*, and it stays whole.
    """
    parts = [one.strip() for one in description.split("@")]
    spare = any(
        part and not part.startswith("Total Bonus") and not _only_readout(part)
        for part in parts
    )
    readouts: list[str] = []
    kept: list[str] = []
    for part in parts:
        if not part:
            continue
        if part.startswith("Total Bonus") or (spare and _only_readout(part)):
            readouts.append(part)
            continue
        for aside in READOUT.findall(part):
            if _only_readout(aside):
                readouts.append(aside.strip())
                part = part.replace(aside, "", 1).strip()
        head, comma, tail = part.rpartition(",")
        if comma and _only_readout(tail):
            readouts.append(tail.strip())
            part = head.strip()
        if part:
            kept.append(part)
    return " @ ".join(kept), " ".join(readouts)


#: Which column of ``SpelunkUpg`` holds an upgrade's sentence. Named, because
#: `readouts.toml` addresses a reading by column and the two have to agree.
SHOP_TEXT = 12


def _filled(description: str, readouts: ReadoutRepo, section: str, row: int) -> str:
    """The same sentence, with the numbers a page can carry put in.

    Published **beside** the game's sentence rather than instead of it: a page
    that wants the words the game wrote, marks and all, still has them.

    The marks are addressed before the sentence is cut up, so an entry naming
    the second ``$`` of the game's own column goes on meaning that one after a
    clause between the two has been dropped. A mark with no entry -- because
    nobody has read that section, or because the number comes out of a save --
    comes back as `marks.UNSAYABLE`.

    ``{`` and ``@`` are left in. How a page writes a per-level bonus and a line
    break is the page's business, and the wiki's shapes are ``'''(N/Lvl)'''``
    and nothing at all.
    """
    return marks.resolve(
        _says(marks.address(description))[0],
        readouts.says(section, SHOP_TEXT, str(row)),
    )


#: What ``ShopUpgCost`` multiplies a spelunking shop price by for where the
#: upgrade is drawn: 9.5 per column across, 6.3 per tier down. Held as exact
#: fractions -- the far corner of the shop is 9.5**21 * 6.3**3 * 1e16, and a
#: float carries about seventeen digits of that.
_SHOP_COLUMN_STEP = Fraction(19, 2)
_SHOP_TIER_STEP = Fraction(63, 10)

#: The two jumps the game makes partway along the shop, by the index it tests.
_SHOP_JUMPS = ((52, 10**7), (66, 10**9))


def _shop_cost(upgrade: Any, at: int) -> tuple[str, str]:
    """What an upgrade costs to unlock and what its first level costs.

    Both come out of the game's ``ShopUpgCost``, which is::

        (10 + level) * costBase * 9.5 ** column * 6.3 ** tier

    times a jump at the 52nd and 66th upgrade, and then quartered for a level
    that is already unlocked. So the first level costs ``2.5 * costBase * ...``
    and the unlock costs four times that.

    **The unlock figure follows the wiki's hand-written table, which may be a
    tenth too high.** Read literally, ``ShopUpgCost`` takes ``10 + level`` with
    a level of ``-1`` for an upgrade nobody has bought, which is nine rather
    than ten. The table a person typed uses ten -- four times the first level's
    price -- for all forty-three rows it covers, and that is what is published
    here, so the page does not change under the reader before the question is
    settled.

    Returned as strings. These are exact whole numbers of amber and the top of
    the shop is past 1e30, which no float holds.
    """
    cost = (
        Fraction(str(float(upgrade.cost_base)))
        * _SHOP_COLUMN_STEP ** int(upgrade.column)
        * _SHOP_TIER_STEP ** int(upgrade.tier)
    )
    for index, jump in _SHOP_JUMPS:
        if at >= index:
            cost *= jump
    return str(math.ceil(cost * 10)), str(math.ceil(cost * Fraction(5, 2)))


def spelunking_upgrade_rows(source: Source) -> list[dict[str, Any]]:
    """Every upgrade the spelunking shop sells, in the shop's own order.

    ``column`` is which of the shop's twenty-two columns it sits in, counted
    from 1 as the page counts them. ``order`` is its place across the whole
    shop, which is what the wiki numbers its pictures by.

    ``unlockCost`` and ``levelCost`` are what it costs to open the upgrade and
    what its first level costs, from :func:`_shop_cost`. They are the price with
    no player behind it -- a talent, a meal and a Sushi bonus all discount it,
    and none of them is a fact about the upgrade. ``costBase`` stays beside them
    because it is what the game's own row holds.

    ``description`` keeps the game's own marks. ``{`` is where the per-level
    bonus goes, ``@`` separates lines, and ``$`` and ``#`` are numbers the
    running game fills in. Putting any of them in is presentation -- a page that
    wants the sentence whole and a page that wants the parts both get what they
    need.

    ``filled`` is the same sentence with the numbers a page **can** carry put
    in, from `overrides/tables/readouts.toml`. It is beside the raw sentence and
    not instead of it, and the marks it cannot fill are marked rather than
    guessed. Six of the shop's rows have a number no page will ever have -- the
    stamina regen rate, the Exalted and Prisma drop chances, and the rest --
    and those say so.

    ``unlockedBy`` is **which upgrade has to be owned first**, by the same
    number the page puts on the pictures. The game holds it as a position in its
    own table, counted from 0, and ``ShopUpgVisible`` looks the save up at that
    position -- so it is one upgrade, not a count of them. The first upgrade is
    visible unconditionally and gets nothing.

    ``totalBonus`` is split off rather than dropped. It is the game's own live
    readout -- *"Total Bonus:+$ POW"* -- which says nothing without a save
    behind it, and the wiki has never printed one. Splitting it keeps every word
    the game wrote while letting a page show only the part that is a fact about
    the upgrade.
    """
    readouts = source.repo(ReadoutRepo)
    rows: list[dict[str, Any]] = []
    for at, one in enumerate(source.repo(UpgradeRepo).as_list):
        unlock_cost, level_cost = _shop_cost(one, at)
        said, total = _says(str(one.description))
        rows.append(
            {
                "name": str(one.name),
                "nameKey": _name_key(str(one.name)),
                "order": at + 1,
                "column": int(one.column) + 1,
                "tier": int(one.tier) + 1,
                "unlockCost": unlock_cost,
                "levelCost": level_cost,
                "description": said,
                "filled": _filled(str(one.description), readouts, "SpelunkUpg", at),
                "totalBonus": total,
                "bonusPerLevel": _whole(one.bonus_per_level),
                "costBase": _whole(one.cost_base),
                "costIncrement": _whole(one.cost_increment),
                "maxLevel": _whole(one.max_level),
                "unlockedBy": "" if at == 0 else int(one.unlocked_by) + 1,
            }
        )
    return rows


def spelunking_elixir_rows(source: Source) -> list[dict[str, Any]]:
    """The twelve elixirs, in the order the game lists them.

    The game names none of them -- its name list is twelve copies of ``Name0``
    -- so the position is the identity. The description keeps the game's ``{``
    where the quantity goes and its ``@`` where a line breaks; filling either in
    is presentation.
    """
    return [
        {
            "position": int(one.position),
            "description": str(one.description),
            "quantity": _whole(one.quantity),
        }
        for _key, one in source.repo(ElixirRepo).items()
    ]


def spelunking_haul_rows(source: Source) -> list[dict[str, Any]]:
    """The twelve things a spelunking object can drop.

    ``colour`` is the game's own three numbers, comma-separated, as it writes
    them. Turning them into a hex code here would decide for a page what it
    wants; the three numbers are what the bundle holds.
    """
    return [
        {
            "position": int(one.position),
            "name": str(one.name),
            "nameKey": _name_key(str(one.name)),
            "colour": str(one.colour),
            "x1": _whole(one.x1),
        }
        for _key, one in source.repo(HaulRepo).items()
    ]


def spelunking_amber_rows(source: Source) -> list[dict[str, Any]]:
    """The five amber tiers, base first.

    ``denominator`` goes out as a string. It reaches 1e36, and a page that has
    to print it exactly cannot be handed a float -- Lua's number is one, and
    would write 1e+36.
    """
    return [
        {
            "tier": int(one.tier),
            "denominator": str(one.denominator),
            "colour": str(one.colour),
            "unlockedBy": str(one.unlocked_by),
        }
        for _key, one in source.repo(AmberRepo).items()
    ]


def _quoted(name: str) -> str:
    """A chapter's words, however they are cased or quoted.

    `Chapter One 'The Fear Within'` and the game's own `The fear within` are the
    same chapter said two ways, and this is what makes them match.
    """
    inside = name.split("'")[1] if "'" in name else name
    return " ".join(inside.lower().split())


def spelunking_chapter_rows(source: Source) -> list[dict[str, Any]]:
    """Every chapter bonus, one row each, in the chapter's own order.

    A chapter is not a row -- it is a heading over three to four bonuses -- so
    what is published is the bonuses, each carrying the chapter it belongs to.
    A page draws the heading by grouping on it.

    ``form``, ``x1`` and ``x2`` are the game's own curve for the bonus: the
    function it grows along and the two arguments that function takes. **All
    three or none.** What ``x2`` means depends on the function beside it -- a
    rate under ``add``, an interval under ``intervalAdd`` -- so a page handed one
    without the other has a number it cannot read.

    They are here because the bonus's own sentence needs them. It is written
    with the game's marks -- ``+{% Total Spelunking Efficiency``, ``}x Total
    Amber Found`` -- and both marks are the row's own curve: ``{`` where the
    game writes it as a percentage or a flat number, ``}`` where it writes it as
    a multiplier. Without the curve a page can only drop the mark, and the
    sentence then reads *"x Total Spelunking POW"*.
    """
    #: The chapter's own item -- `Chapter One 'The Fear Within'` -- which is what
    #: a reader collects and what the wiki has a page for. Matched on the words
    #: inside the quotes rather than by position, so an item inserted in the
    #: list cannot shift every chapter onto the wrong page.
    items = {
        _quoted(str(one.display_name)): str(one.display_name)
        for _key, one in source.repo(ItemRepo).items()
        if one.display_name and str(one.display_name).startswith("Chapter ")
    }

    rows: list[dict[str, Any]] = []
    for index, (_key, chapter) in enumerate(source.repo(ChapterRepo).items()):
        item = items.get(_quoted(str(chapter.name)), "")
        for order, bonus in enumerate(chapter.bonuses, start=1):
            rows.append(
                {
                    "chapter": index + 1,
                    "chapterName": str(chapter.name),
                    "chapterItem": item,
                    "order": order,
                    "bonus": str(bonus.name),
                    **_scaling(bonus.scaling),
                    "requiredPages": _whole(bonus.required_pages),
                }
            )
    return rows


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
        },
        "rocks": rows,
        "tunnels": tunnels,
        "upgrades": upgrades,
        "elixirs": elixirs,
        "hauls": hauls,
        "amber": amber,
        "chapters": chapters,
    }
    return DataPage(
        title="Module:Spelunking/data.json",
        text=json.dumps(payload, ensure_ascii=False, indent=1) + "\n",
        content_model=JSON_MODEL,
        filename="Spelunking-data.json",
    )


#: What the arcade caps a shop bonus at. The game's own `ArcadeCost` returns a
#: flat 5 once a bonus reaches this, which is the branch that says where the top
#: is; the Arcade article says the same in words.
ARCADE_MAX_LEVEL = 100

#: `ArcadeCost` by the index it tests, in the order it tests them. Each is what
#: buying the next level costs at level ``L``, before the Gold Ball Stamp's
#: discount -- that reads a save and is not a fact about the bonus.
#:
#: Order matters and the game's is kept: 39 is tested before the ranges, and
#: `>= 70` before `>= 62` before `>= 55`, so a row is priced by the first branch
#: that claims it.
_ARCADE_COSTS: tuple[tuple[Container[int], float, float, float], ...] = (
    #: (which rows, flat, per level, exponent)
    ((39,), 5, 3, 0),
    ((51, 54), 10, 5, 1.43),
    (range(70, 1000), 20, 10, 1.92),
    (range(62, 70), 20, 10, 1.69),
    (tuple(one for one in range(55, 62) if one not in (60, 61)), 20, 10, 1.83),
)
_ARCADE_STANDARD: tuple[float, float, float] = (5, 3, 1.3)


def _arcade_step(at: int, level: int) -> int:
    """What buying one more level of an arcade bonus costs, at that level.

    From the game's ``ArcadeCost``. Rounded the way the game rounds -- half
    away from zero -- rather than the way Python does, which is half to even and
    would be a coin toss off on every level ending in .5.
    """
    flat, rate, power = _ARCADE_STANDARD
    for which, one_flat, one_rate, one_power in _ARCADE_COSTS:
        if at in which:
            flat, rate, power = one_flat, one_rate, one_power
            break
    return math.floor(flat + rate * level + (level**power if power else 0) + 0.5)


def _arcade_cost_to_max(at: int) -> int:
    """Every gold ball a bonus costs, from nothing to full.

    **Levels 0 to 99, not 1 to 100.** The cost of the next level is worked out
    from the level you are on, so the hundredth is bought at level 99; the
    ``level == 100`` branch returns a flat 5, which is what a maxed bonus shows
    rather than a price anybody pays.

    The wiki's Arcade article totals levels 1 to 100 instead and so prints every
    figure one step high -- 33,155 for a standard bonus where the game charges
    32,457.
    """
    return sum(_arcade_step(at, level) for level in range(ARCADE_MAX_LEVEL))


def arcade_shop_rows(source: Source) -> list[dict[str, Any]]:
    """Every bonus the arcade's gold ball shop sells.

    ``order`` counts from 1, which is what the wiki numbers its pictures by:
    ``Gold Ball Shop 28.png`` is the 28th, and the game's own row 27.

    ``bonus`` is the game's sentence with its ``+{`` taken off -- the mark is
    where the running game writes your current total, and the words after it are
    what the bonus does. ``maxBonus`` is the curve at level 100, and
    ``isPercent`` says whether the mark stood in front of a ``%``, because a
    page printing *15* where the game means *15%* has published a wrong number.

    ``costToMax`` is what the whole hundred levels cost. The Gold Ball Stamp
    discounts it by up to 40%, which reads a save and is left out.

    The curve is published beside the value it produces, so a page wanting the
    bonus at some other level has what it needs and cannot disagree with this
    one.
    """
    rows: list[dict[str, Any]] = []
    for at, one in enumerate(source.repo(ArcadeBonusRepo).as_list):
        effect = str(one.effect).replace("_", " ").strip()
        said = effect.removeprefix("+{").strip()
        curve = one.scaling
        rows.append(
            {
                "order": at + 1,
                "bonus": said.removeprefix("%").strip() if said.startswith("%") else said,
                "effect": effect,
                "isPercent": 1 if said.startswith("%") else 0,
                "maxBonus": _whole(curve.at(ARCADE_MAX_LEVEL)) if curve else None,
                "maxLevel": ARCADE_MAX_LEVEL,
                "costToMax": _arcade_cost_to_max(at),
                "func": str(curve.func) if curve else "",
                "x1": _whole(curve.x1) if curve else None,
                "x2": _whole(curve.x2) if curve else None,
            }
        )
    return rows


def arcade_data(source: Source, version: str) -> DataPage:
    """The gold ball shop, which is the arcade's only table a page reads."""
    bonuses = arcade_shop_rows(source)
    payload = {
        "_generated": {
            "by": "IdleonWikiBot",
            "from": version,
            "notice": NOTICE,
            "bonuses": len(bonuses),
        },
        "bonuses": bonuses,
    }
    return DataPage(
        title="Module:Arcade/data.json",
        text=json.dumps(payload, ensure_ascii=False, indent=1) + "\n",
        content_model=JSON_MODEL,
        filename="Arcade-data.json",
    )


#: The smallest max level the levelled-upgrade tables write for "no limit". The
#: developer's notes: `Max LV (99999 = infinite)`; the Armory writes 999999.
ARMORY_NO_LIMIT = 99999


def _price(value: Fraction) -> str:
    """A price as a string a page formats exactly.

    Whole above a hundred, two decimals below it. Kept as a string, as the
    spelunking shop's are: the largest is past 1e60, which no float holds to
    the unit.
    """
    if value >= 100:
        return str(math.floor(value + Fraction(1, 2)))
    cents = math.floor(value * 100 + Fraction(1, 2))
    whole, part = divmod(cents, 100)
    return str(whole) if part == 0 else f"{whole}.{part:02d}"


def _geometric(first: Fraction, ratio: Fraction, count: int) -> Fraction:
    """``first * ratio**level`` summed over levels 0 to ``count - 1``."""
    if count <= 0:
        return Fraction(0)
    if ratio == 1:
        return first * count
    return first * (ratio**count - 1) / (ratio - 1)


#: `ArmoryUpgCost`'s factor for the shelf an upgrade is on: 25 * 1.24**k * (3 + 5k).
_ARMORY_SHELF_STEP = Fraction(124, 100)

#: The two upgrades `ArmoryUpgCost` prices flat for their first levels, by row:
#: (levels priced flat, the flat price).
_ARMORY_FLAT = {46: (3, 2), 58: (1, 3)}


def _armory_costs(
    one: ArmoryUpgrade, row: int, most: int | None
) -> tuple[str | None, str | None]:
    """What the first level and every level cost, before discounts read from a save.

    From the game's ``ArmoryUpgCost``: the shelf's factor times the base cost
    times the scaling to the power of the level, with two upgrades priced flat
    for their first levels. Left out: the masterclass cost reduction and the
    Jelly bonuses on the first five and ten shelves, which read a save.

    None for an upgrade on no shelf, which the game never prices; the second is
    None where the upgrade has no limit.
    """
    if one.shelf is None:
        return None, None
    shelf = int(one.shelf)
    step = (
        25 * _ARMORY_SHELF_STEP**shelf * (3 + 5 * shelf)
        * Fraction(str(float(one.base_cost)))
    )
    scaling = Fraction(str(float(one.cost_scaling)))
    flat_levels, flat_price = _ARMORY_FLAT.get(row, (0, 0))
    first = Fraction(flat_price) if flat_levels else step
    if most is None:
        return _price(first), None
    flat = min(flat_levels, most)
    total = flat * flat_price + _geometric(
        step * scaling**flat, scaling, most - flat
    )
    return _price(first), _price(total)


def royal_armory_rows(source: Source) -> list[dict[str, Any]]:
    """Every upgrade the Armory holds: the 69 on shelves in shelf order, then the rest.

    ``shelf`` counts from 1, as the game's own *"Shelf #N"* does, and is None
    for an upgrade on no shelf. ``resource`` and ``requires`` are that shelf's:
    what it is paid in and the total upgrades at which it opens. A shelf past
    the last upgrade carries a requirement of 8800, and none is published.

    ``baseCost`` and ``costScaling`` are the table's own columns. ``firstCost``
    and ``costToMax`` are the game's prices from them, before discounts read
    from a save (see :func:`_armory_costs`).

    ``maxLevel`` is the game's own number, 999999 included; such a row has no
    ``costToMax``.
    """
    upgrades = source.repo(ArmoryUpgradeRepo).as_list
    rows: list[dict[str, Any]] = []
    for at, one in enumerate(upgrades):
        assert isinstance(one, ArmoryUpgrade)
        name = str(one.name)
        most = int(one.max_level)
        first, total = _armory_costs(
            one, at, None if most >= ARMORY_NO_LIMIT else most
        )
        rows.append(
            {
                "shelf": one.shelf + 1 if one.shelf is not None else None,
                "row": at,
                "name": name,
                "nameKey": _name_key(name),
                "description": str(one.description),
                "resource": one.shelf_cost_type,
                "requires": one.shelf_requires,
                "baseCost": _whole(one.base_cost),
                "costScaling": _whole(one.cost_scaling),
                "bonusPerLevel": _whole(one.value),
                "maxLevel": most,
                "firstCost": first,
                "costToMax": total,
            }
        )
    rows.sort(
        key=lambda row: (row["shelf"] is None, row["shelf"] or 0, row["row"])
    )
    return rows


def royal_armory_data(source: Source, version: str) -> DataPage:
    """The Royal Armory's upgrades and the shelves they sit on."""
    rows = royal_armory_rows(source)
    payload = {
        "_generated": {
            "by": "IdleonWikiBot",
            "from": version,
            "notice": NOTICE,
            "upgrades": len(rows),
            "shelves": sum(1 for row in rows if row["shelf"] is not None),
        },
        "upgrades": rows,
    }
    return DataPage(
        title="Module:RoyalArmory/data.json",
        text=json.dumps(payload, ensure_ascii=False, indent=1) + "\n",
        content_model=JSON_MODEL,
        filename="RoyalArmory-data.json",
    )


#: What the sushi station's upgrade table writes as a max level to mean none:
#: `CanWeBuyUpg` lets any level through where the max is above this.
SUSHI_NO_LIMIT = 998


def _multiplier(value: float) -> str:
    """A multiplier as the game's ``NotateNumber(..., "MultiplierInfo")`` writes it.

    Two decimals always, a whole million shortened to ``M``: 2 is ``2.00``, 1.3
    is ``1.30``. The game's trailing ``#`` is dropped, as the sushi screen drops
    it.
    """
    if value > 1e6:
        return f"{round(value / 1e6 * 100) / 100:.2f}M"
    return f"{round(value * 100) / 100:.2f}"


def _sushi_unlock(text: str, bonus: float) -> str:
    """A sushi's unlock sentence with its number in, as the Bonus screen draws it.

    ``{`` is the bonus, rounded. ``}`` is the multiplier ``1 + bonus/100``. Both
    come from the game's own drawing of `Research[36]` against `Research[37]`.
    """
    return text.replace("{", str(round(bonus))).replace(
        "}", _multiplier(1 + bonus / 100)
    )


def sushi_rows(source: Source) -> list[dict[str, Any]]:
    """Every sushi, by tier.

    ``tier`` counts from 1, which is what the wiki numbers the pictures by:
    ``Sushi Station Sushi 1.png`` is Fish Eggs, the game's row 0.
    ``unlockBonus`` is the sentence the Bonus screen draws, numbers filled in.
    ``knowledge`` is the game's label, marks left in: the number in it reads a
    save.
    """
    rows: list[dict[str, Any]] = []
    for one in source.repo(SushiRepo).as_list:
        name = str(one.name)
        rows.append(
            {
                "tier": int(one.index) + 1,
                "name": name,
                "nameKey": _name_key(name),
                "unlockBonus": _sushi_unlock(
                    str(one.unlock_description), float(one.unlock_bonus)
                ),
                "bonus": _whole(one.unlock_bonus),
                "knowledgeCategory": one.knowledge_category,
                "knowledge": str(one.knowledge_label),
                "knowledgeBase": _whole(one.knowledge_base),
            }
        )
    rows.sort(key=lambda row: row["tier"])
    return rows


def _sushi_research_level(slot: int) -> int:
    """The Research level the upgrade in ``slot`` needs: the game's ``UpgLvREQ``."""
    return math.floor(
        1
        + min(2, slot)
        + min(4, slot)
        + 3 * slot
        - max(0, slot - 4)
        - max(0, slot - 8)
        + slot // 6
        + slot // 17
    )


def _sushi_costs(
    slot: int, multiplier: float, exponent: float, most: int | None
) -> tuple[str | None, str | None]:
    """What the first level and every level cost, before discounts read from a save.

    From the game's sushi ``UpgCost``, which prices by where the upgrade is
    listed::

        max(0.1, multiplier or 1) * (5 + k + max(0, k-1)**2)
            * (1.5 + max(0, k-3)/16)**max(0, k-4) * 1.3**max(0, k-20)
            * exponent**level

    Left out: the upgrade, knowledge, Jelly and Royal Guardian discounts, which
    read a save. None for an upgrade the game never lets be bought (a max of 0);
    the second is None where the upgrade has no limit.
    """
    if most == 0:
        return None, None
    scale = Fraction(str(multiplier)) if multiplier else Fraction(1)
    first = (
        max(Fraction(1, 10), scale)
        * (5 + slot + max(0, slot - 1) ** 2)
        * (Fraction(3, 2) + Fraction(max(0, slot - 3), 16)) ** max(0, slot - 4)
        * Fraction(13, 10) ** max(0, slot - 20)
    )
    if most is None:
        return _price(first), None
    ratio = Fraction(str(exponent))
    return _price(first), _price(_geometric(first, ratio, most))


def sushi_upgrade_rows(source: Source) -> list[dict[str, Any]]:
    """Every upgrade to the station, in the order the Upgrades screen lists them.

    ``order`` counts from 1. ``row`` is the game's own row, which is what the
    wiki names the pictures by: ``SushiUpg41.png`` is Hourly Wage Meter, listed
    first. ``maxLevel`` is the game's own number; a row above 998, which the
    game never stops, has no ``costToMax``.
    ``costExponent`` and ``costMultiplier`` are the table's own columns; a
    multiplier of 0 is read by the game as 1. ``firstCost`` and ``costToMax``
    are the game's prices from them (see :func:`_sushi_costs`).
    """
    rows: list[dict[str, Any]] = []
    for at, one in enumerate(source.repo(SushiStationUpgradeRepo).as_list):
        name = str(one.name)
        slot = int(one.display_order)
        most = int(one.max_level)
        first, total = (
            _sushi_costs(
                slot,
                float(one.cost_multiplier),
                float(one.cost_exponent),
                None if most > SUSHI_NO_LIMIT else most,
            )
            if slot >= 0
            else (None, None)
        )
        rows.append(
            {
                "order": slot + 1 if slot >= 0 else None,
                "row": at,
                "name": name,
                "nameKey": _name_key(name),
                "description": str(one.description),
                "researchLevel": _sushi_research_level(slot) if slot >= 0 else None,
                "bonusPerLevel": _whole(one.bonus_per_level),
                "maxLevel": most,
                "costExponent": _whole(one.cost_exponent),
                "costMultiplier": _whole(one.cost_multiplier),
                "firstCost": first,
                "costToMax": total,
            }
        )
    rows.sort(key=lambda row: (row["order"] is None, row["order"] or 0, row["row"]))
    return rows


def sushi_station_data(source: Source, version: str) -> DataPage:
    """The sushi and the station's upgrades."""
    sushi = sushi_rows(source)
    upgrades = sushi_upgrade_rows(source)
    payload = {
        "_generated": {
            "by": "IdleonWikiBot",
            "from": version,
            "notice": NOTICE,
            "sushi": len(sushi),
            "upgrades": len(upgrades),
        },
        "sushi": sushi,
        "upgrades": upgrades,
    }
    return DataPage(
        title="Module:SushiStation/data.json",
        text=json.dumps(payload, ensure_ascii=False, indent=1) + "\n",
        content_model=JSON_MODEL,
        filename="SushiStation-data.json",
    )


#: The scalar fields an item's kind-specific block can hold, in the order the
#: declaration lists them. **Only scalars**: Cargo has no nesting, so the seven
#: blocks that are objects -- `cardData`, `stampData`, `statueData`,
#: `fishingToolkit`, `goldenFoodData`, `trapBox`, and the set on the item itself
#: -- become tables of their own rather than forty more mostly-empty columns.
#:
#: `dropChance`, `itemId` and `bonus` are absent for the same reason one level
#: down: each is carried by kinds that have a table, so each belongs to that
#: table. `bonus` is the one that shows why -- it is on stamps and statues and
#: nothing else, so a column here would hold two different quantities under one
#: name.
ITEM_FIELDS: tuple[str, ...] = (
    "Type",
    "typeGen",
    "kind",
    "craftCategory",
    "description",
    "sellPrice",
    "itemClass",
    "level",
    "levelReqToCraft",
    "levelReqToEquip",
    "weaponPower",
    "defence",
    "strength",
    "agility",
    "wisdom",
    "luck",
    "speed",
    "reach",
    "upgradeSlotsLeft",
    "maxCharge",
    "skill",
    "skillPower",
    "family",
    "rarity",
    "tier",
    "order",
    "misc1",
    "misc2",
)


def _item_field(field: str, value: Any) -> dict[str, Any]:
    """One field of an item's row, or nothing where it holds nothing.

    A nested block is skipped here rather than flattened: those are tables of
    their own. Everything else is written as the kind Cargo declares -- a whole
    number as a number, and anything else as the text it renders to, because an
    enum written straight out reaches the page as ``TypeGen.dQuest``.
    """
    if value is None or value == "" or isinstance(value, (dict, list)):
        return {}
    if isinstance(value, bool):
        # A false flag is left off, where a zero is kept. They are not the same
        # fact: a helmet with 0 weapon power *has* weapon power and it is zero,
        # while a source that is not worked out at runtime simply has nothing to
        # say about it. 110 of 6,284 source rows are true, so writing the other
        # 6,174 out costs 80 KB of a 2 MB page to say nothing.
        return {field: 1} if value else {}
    if isinstance(value, int):
        return {field: value}
    if isinstance(value, float):
        return {field: _whole(value)}
    return {field: str(value)}


def item_data(source: Source, version: str) -> DataPage:
    """Every item the game defines, as the spine the other item tables join to.

    **`name` is asked of the renderer, not read off the row.** What the wiki
    calls a thing is the renderer's answer -- `Goldfish (Dungeon)` for the
    dungeon copy where the game says `Goldfish` for both -- and a page taking
    the repository's instead would print the game's name beside another page
    printing the wiki's.

    **`nameKey` is the title with apostrophes removed**, and it is what a query
    matches on. 24 item names carry one, and an apostrophe in a Cargo query is
    not a mismatch but a failure: Cargo strips backslashes before building SQL,
    so it cannot be escaped and it ends the string. Checked across all 2,461
    items, no two names share a key.

    **Empty fields are left out of the row.** Every item carries the seven
    fields its kind shares with every other, and beyond that the blocks differ
    -- a helmet has fourteen more, a description item one. Writing all of them
    on every row costs about 290 KB of a 2 MB page limit for nothing, since a
    missing field and an empty one say the same thing to the module.
    """
    items = source.repo(ItemRepo)
    rows: list[dict[str, Any]] = []
    for key, one in items.items():
        name = source.item_name(key)
        row: dict[str, Any] = {
            "internalName": key,
            "name": name,
            "nameKey": _name_key(name),
        }
        if one.slab_order is not None:
            row["slabOrder"] = int(one.slab_order)
        held = one.specific.model_dump(by_alias=True) if one.specific else {}
        for field in ITEM_FIELDS:
            row.update(_item_field(field, held.get(field)))
        rows.append(row)
    payload = {
        "_generated": {
            "by": "IdleonWikiBot",
            "from": version,
            "notice": NOTICE,
            "items": len(rows),
        },
        "items": rows,
    }
    return DataPage(
        title="Module:Item/data.json",
        text=json.dumps(payload, ensure_ascii=False, indent=1) + "\n",
        content_model=JSON_MODEL,
        filename="Item-data.json",
    )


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

    `SourceRepo` stores what the game calls a monster, which is right for the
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
    for item, held in source.repo(SourceRepo).items():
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
            row: dict[str, Any] = {"item": item, "ordering": at}
            for field in SOURCE_FIELDS:
                row.update(_item_field(field, said.get(field)))
            rows.append(row)
    payload = {
        "_generated": {
            "by": "IdleonWikiBot",
            "from": version,
            "notice": NOTICE,
            "items": len(source.repo(SourceRepo).items()),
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


def item_uses_data(source: Source, version: str) -> DataPage:
    """Everything an item is spent on, one row per use.

    1,813 rows over 613 items. The wiki answers this today with
    `{{Usedin}}`, **a live compound query run on 1,849 article pages** -- so
    every reader of every item page pays for it. A table is asked once.

    `repository` is provenance, as `origin` is on the sources: a row saying
    `RecipeRepo` is a row whose evidence can be found again.
    """
    rows: list[dict[str, Any]] = []
    for item, held in source.repo(UsesRepo).items():
        for at, one in enumerate(held.uses, start=1):
            said = one.model_dump(by_alias=True)
            # A quest's key is `NPC: quest`, and the NPC is linked by its page's title.
            if one.kind == UseKind.Quest:
                npc, _, quest = str(one.key).partition(": ")
                said["key"] = f"{source.npc_name(npc)}: {quest}"
            row: dict[str, Any] = {"item": item, "ordering": at}
            for field in ("kind", "key", "repository", "quantity"):
                row.update(_item_field(field, said.get(field)))
            rows.append(row)
    payload = {
        "_generated": {
            "by": "IdleonWikiBot",
            "from": version,
            "notice": NOTICE,
            "items": len(source.repo(UsesRepo).items()),
            "uses": len(rows),
        },
        "uses": rows,
    }
    return DataPage(
        title="Module:ItemUses/data.json",
        text=json.dumps(payload, ensure_ascii=False, indent=1) + "\n",
        content_model=JSON_MODEL,
        filename="ItemUses-data.json",
    )


def item_recipe_data(source: Source, version: str) -> DataPage:
    """Every anvil recipe: its header, and the tree of what it takes.

    Two tables from one page. `recipes` is 410 rows, one per craftable item;
    `steps` is 3,404, one per line of the expanded tree, carrying the `indent`
    that makes it a tree rather than a list.

    **Neither the totals nor the components are stored, because both are the
    steps read differently** -- checked on all 410, not assumed. The components
    are the steps at indent 0, and the totals are the leaf steps summed. Storing
    either would be a second copy to keep true.

    `levelRequired` is the recipe's own requirement and is **not**
    `ItemData.LevelReqToCraft`, which comes off the item. They disagree on 267
    of the 410, so they are two quantities that happen to share a name in the
    game's files, and giving them one column would merge them.
    """
    recipes: list[dict[str, Any]] = []
    steps: list[dict[str, Any]] = []
    for item, held in source.repo(RecipeRepo).items():
        said = held.model_dump(by_alias=True)
        header: dict[str, Any] = {"item": item}
        for field, column in (
            ("levelReqToCraft", "levelRequired"),
            ("expGiven", "expGiven"),
            ("craftNumber", "craftNumber"),
            ("tab", "tab"),
        ):
            header.update(_item_field(column, said.get(field)))
        recipes.append(header)
        detailed = said.get("detailedRecipe") or {}
        for at, one in enumerate(detailed.get("steps") or [], start=1):
            row: dict[str, Any] = {"recipe": item, "ordering": at}
            for field in ("indent", "item", "quantity"):
                row.update(_item_field(field, one.get(field)))
            steps.append(row)
    payload = {
        "_generated": {
            "by": "IdleonWikiBot",
            "from": version,
            "notice": NOTICE,
            "recipes": len(recipes),
            "steps": len(steps),
        },
        "recipes": recipes,
        "steps": steps,
    }
    return DataPage(
        title="Module:ItemRecipe/data.json",
        text=json.dumps(payload, ensure_ascii=False, indent=1) + "\n",
        content_model=JSON_MODEL,
        filename="ItemRecipe-data.json",
    )


def item_extras_data(source: Source, version: str) -> DataPage:
    """The kind-specific blocks, which Cargo cannot hold on the item itself.

    Seven tables from one page. Each is an object hanging off an item -- a
    card's own row, a stamp's curve, a statue's bonus, a fishing toolkit, a
    golden food, a set membership, a trap box's tiers -- and **Cargo has no
    nesting**, so an object becomes a table rather than forty more columns on
    `ItemData` that are empty on nine rows in ten.

    **What duplicates something already published is left out**, checked rather
    than assumed: a card's `displayName`, a toolkit's `name` and `displayName`
    and a trap box's `displayName` are all `ItemData.Name`, and a set's `item`
    is the row's own key. Dropping the trap box's name leaves that block with
    nothing but its tiers, which is why there is no `TrapBoxes` table.

    **A constant is not a column.** A stamp's material carries
    ``quantity: -1`` on all 128 and ``kind: Item`` on all 128 -- the real cost
    is in `materialCostBase` and `materialCostGrowth`, and -1 is the sentinel
    saying so. Only the material's item is worth publishing.
    """
    sets: list[dict[str, Any]] = []
    cards: list[dict[str, Any]] = []
    stamps: list[dict[str, Any]] = []
    statues: list[dict[str, Any]] = []
    toolkits: list[dict[str, Any]] = []
    foods: list[dict[str, Any]] = []
    tiers: list[dict[str, Any]] = []

    for item, one in source.repo(ItemRepo).items():
        said = one.model_dump(by_alias=True)
        held = said.get("specific") or {}

        # Every membership, not the item's first: `ItemSetRepo` is keyed by set
        # and item together because two items are in more than one set, and the
        # row on `Item` carries only the first of them.
        for joined in source.repo(ItemSetRepo).for_item(item):
            membership = joined.model_dump(by_alias=True)
            row: dict[str, Any] = {"item": item}
            for field in ("setName", "slot", "members", "toolsNeeded",
                          "weaponsNeeded", "bonus", "effect"):
                row.update(_item_field(field, membership.get(field)))
            sets.append(row)

        card = held.get("cardData")
        if isinstance(card, dict):
            row = {"item": item}
            row.update(_item_field("cardId", card.get("id")))
            for field in ("monster", "tierRequirement", "effect", "bonus",
                          "category", "order"):
                row.update(_item_field(field, card.get(field)))
            row.update(_item_field("dropChance", held.get("dropChance")))
            cards.append(row)

        stamp = held.get("stampData")
        if isinstance(stamp, dict):
            row = {"item": item}
            row.update(_item_field("itemId", held.get("itemId")))
            # The item's own `bonus` is the sentence a reader sees -- "+{ Base
            # Damage" -- and the block's `effect` is the game's code for it,
            # "BaseDmg". Two different things, so two columns.
            row.update(_item_field("effectText", held.get("bonus")))
            row.update(_item_field("effectCode", stamp.get("effect")))
            scaling = stamp.get("scaling") or {}
            for field, column in (("func", "scalingFunc"), ("x1", "scalingX1"),
                                  ("x2", "scalingX2")):
                row.update(_item_field(column, scaling.get(field)))
            material = stamp.get("material") or {}
            row.update(_item_field("materialItem", material.get("item")))
            for field in ("materialCostBase", "materialCostGrowth",
                          "coinCostBase", "coinCostGrowth", "upgradeInterval",
                          "materialTextOffset", "overlevelSkill", "upgradeText"):
                row.update(_item_field(field, stamp.get(field)))
            stamps.append(row)

        statue = held.get("statueData")
        if isinstance(statue, dict):
            row = {"item": item}
            row.update(_item_field("statueName", statue.get("name")))
            for field, column in (("effect", "effect"),
                                  ("bonus", "bonusPerLevel"), ("dk", "dk")):
                row.update(_item_field(column, statue.get(field)))
            statues.append(row)

        toolkit = held.get("fishingToolkit")
        if isinstance(toolkit, dict):
            row = {"item": item}
            for field in ("fishingExp", "fishingPower", "fishingSpeed",
                          "depth1", "depth2", "depth3", "depth4"):
                row.update(_item_field(field, toolkit.get(field)))
            toolkits.append(row)

        food = held.get("goldenFoodData")
        if isinstance(food, dict):
            row = {"item": item}
            for field in ("effect", "amount"):
                row.update(_item_field(field, food.get(field)))
            foods.append(row)

        box = held.get("trapBox")
        if isinstance(box, dict):
            for at, tier in enumerate(box.get("times") or [], start=1):
                row = {"item": item, "ordering": at}
                for field in ("time", "qtyX", "expX", "shinyX"):
                    row.update(_item_field(field, tier.get(field)))
                tiers.append(row)

    payload = {
        "_generated": {
            "by": "IdleonWikiBot",
            "from": version,
            "notice": NOTICE,
            "sets": len(sets),
            "cards": len(cards),
            "stamps": len(stamps),
            "statues": len(statues),
            "toolkits": len(toolkits),
            "goldenFoods": len(foods),
            "trapBoxTiers": len(tiers),
        },
        "sets": sets,
        "cards": cards,
        "stamps": stamps,
        "statues": statues,
        "toolkits": toolkits,
        "goldenFoods": foods,
        "trapBoxTiers": tiers,
    }
    return DataPage(
        title="Module:ItemExtras/data.json",
        text=json.dumps(payload, ensure_ascii=False, indent=1) + "\n",
        content_model=JSON_MODEL,
        filename="ItemExtras-data.json",
    )


def pages(source: Source, version: str) -> list[DataPage]:
    """Every page this project owns, for one build.

    Only the data page is generated. The module, the store template and the
    page that runs it are written once by a person and do not change with a
    build, so they are not rewritten every run -- a page nothing has to say
    anything new about should not appear in a diff.
    """
    # Imported here: a subject module builds on DataPage, which this module holds.
    from idleonwikibot.core.wiki.subjects.caverns.page import caverns_data
    from idleonwikibot.core.wiki.subjects.sailing import sailing_ships_data

    return [
        companion_data(source, version),
        talent_data(source, version),
        talent_tab_data(source, version),
        gem_shop_data(source, version),
        tome_data(source, version),
        spelunking_data(source, version),
        arcade_data(source, version),
        royal_armory_data(source, version),
        sushi_station_data(source, version),
        quest_data(source, version),
        npc_data(source, version),
        dialogue_data(source, version),
        item_data(source, version),
        item_source_data(source, version),
        item_uses_data(source, version),
        item_recipe_data(source, version),
        item_extras_data(source, version),
        sailing_ships_data(source, version),
        caverns_data(source, version),
    ]
