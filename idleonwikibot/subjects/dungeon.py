"""``Module:Dungeon/data.json``: the dungeons' monsters, the Crypt's rooms and the Basement's jobs.

`DungeonEnemyRepo` holds each monster's dungeon copy (``DungMobs``): health,
damage, the two credit chances, coins, the item and card chances.
`DungeonRoomRepo` holds the Crypt of Snakenhotep's rooms, `DungeonJobRepo` the
Glacial Basement's jobs. **Which dungeon a monster or a room belongs to is not
in these rows**: the pages name the ones they draw.

A room's or a job's text is published as the game writes it, its running
counter included (``{s left.``); the module leaves the counter out.

`FrogPartFacts` holds Grandfrog's Gazebo's frog parts: each part's item, the
monster that drops it and the chance, and the monster it summons;
`FrogCauldronStageFacts` each summoning stage's ingredients, from the first.
`DungeonKeychainBonusRepo` holds each keychain's tier and the bonus it rolls at
its three levels; a tier's second roll draws from its keychains' bonuses.

The monsters' {{DungeonEnemy}} boxes are declared as a template a row. The
keys the unconverted ``Module:Dungeon`` reads are published beside the
declared tables until nothing reads them.
"""

from __future__ import annotations

import re
from typing import Any

from idleonwikibot.core.wiki import columns as col
from idleonwikibot.core.wiki.columns import Noted
from idleonwikibot.core.wiki.source import Source
from idleonwikibot.core.wiki.subject import Subject, Table
from idleonwikibot.models.types import GameText
from idleonwikibot.repos.dungeons.dungeon_enemy_repo import DungeonEnemyRepo
from idleonwikibot.repos.dungeons.dungeon_job_repo import DungeonJobRepo
from idleonwikibot.repos.dungeons.dungeon_keychain_bonus_repo import (
    DungeonKeychainBonusRepo,
)
from idleonwikibot.repos.dungeons.dungeon_room_repo import DungeonRoomRepo
from idleonwikibot.repos.dungeons.frog_cauldron_stage_facts import FrogCauldronStageFacts
from idleonwikibot.repos.dungeons.frog_part_facts import FrogPartFacts
from idleonwikibot.repos.item.specific_item_repo import SpecificItemRepo

#: ``card_value`` of a monster with no card.
NO_CARD = -1


def said(text: object) -> str:
    """The game's text with its underscores made spaces."""
    raw = text.raw if isinstance(text, GameText) else str(text)
    return raw.replace("_", " ").strip()


def _enemies(source: Source) -> list[dict[str, Any]]:
    return [
        {
            "internal": one.internal_name,
            "name": str(one.display_name) if one.display_name else source.enemy_name(one.internal_name),
            "health": one.health,
            "damage": one.damage,
            "credits": one.credit1_dr,
            "flurboCredits": one.credit2_dr,
            "coins": one.coins,
            "itemChance": one.item_drop_chance,
            "cardChance": None if one.card_value == NO_CARD else one.card_drop_chance,
        }
        for one in source.repo(DungeonEnemyRepo).as_list
        if one.display_name
    ]


def _frog_parts(source: Source) -> list[dict[str, Any]]:
    items = source.repo(SpecificItemRepo)
    out = []
    for one in source.repo(FrogPartFacts).as_list:
        item = items.get(str(one.item))
        out.append({
            "part": one.part, "item": source.item_name(str(one.item)),
            "description": said(getattr(item, "description", "") or ""),
            "source": source.enemy_name(str(one.source)),
            "summons": source.enemy_name(str(one.summons)) if one.summons else None,
            "chance": one.percent / 100 if one.percent is not None else None,
        })
    return out


def _payload(source: Source) -> dict[str, Any]:
    return {
        "enemies": _enemies(source),
        "rooms": [
            {"room": one.index, "text": said(one.description),
             "pass": one.pass_score, "wazam": one.wazam_score}
            for one in source.repo(DungeonRoomRepo).as_list
        ],
        "jobs": [
            {"job": one.index, "text": said(one.description), "required": one.required_amount}
            for one in source.repo(DungeonJobRepo).as_list
        ],
        "frogParts": _frog_parts(source),
        "keychains": [
            {"tier": one.tier, "name": str(one.display_name),
             "bonuses": [{"bonus": str(b.bonus), "levels": [b.lvl1, b.lvl2, b.lvl3]} for b in one.bonuses]}
            for one in source.repo(DungeonKeychainBonusRepo).as_list
        ],
        "grandfroggers": [
            {"stage": one.stage,
             "ingredients": [{"item": source.item_name(str(part.item)), "count": part.count} for part in one.ingredients]}
            for one in source.repo(FrogCauldronStageFacts).as_list
        ],
    }


def goal(text: str) -> str:
    """A goal as a table shows it: the game's text without the running counter its
    screen ends with ("{s left.", "It has }m to go.", "}% coverage."), and any mark
    left in it written X."""
    sentences = [one.strip() for one in re.findall(r"[^.!?]+[.!?]*", text)]
    while len(sentences) > 1 and re.search(r"[{}\[\]]", sentences[-1]):
        sentences.pop()
    return re.sub(r"[{}\[\]]", "X", " ".join(sentences))


def _monster(head: str, field: str) -> Any:
    """A dungeon monster linked by its page: the wiki's name where the notes give one."""
    return col.link(head, field, noted=Noted("name", table="enemies", key=field), empty="&mdash;")


def figure(value: float | None) -> str | None:
    """A number as the boxes write it, to ten significant figures."""
    return None if value is None else f"{value:.10g}"


class Dungeon(Subject):
    """The dungeons' monsters' boxes, rooms, jobs, frog parts, Grandfroggers and keychains."""

    # A {{DungeonEnemy}} box a monster, in the order an article lists them
    # (name=, a list); its name is a note's name= where the wiki's differs. An
    # attack or card chance of 0 is left out: the box would show a card nobody gets.
    enemies = Table(
        "enemy_rows", key="name", filters=("name",), template="DungeonEnemy",
        columns=[
            col.plain(None, "name"),
            col.plain(None, "hp"),
            col.plain(None, "dmg"),
            col.plain(None, "dcred"),
            col.plain(None, "fcred"),
            col.plain(None, "itemdr"),
            col.plain(None, "coins"),
            col.plain(None, "cdc"),
        ],
    )
    # The rooms an article lists (room=, a list): each goal without the screen's
    # running counter, and the scores that pass it and that wazam it.
    rooms = Table(
        "room_rows", key="room", filters=("room",),
        columns=[
            col.picture(" Img ", file="Dung2Map{room}.png", params="center", id="image"),
            col.plain(" Room ", "goal", id="room"),
            col.amount(' style="width:25%" | Pass ', "pass", before="Score ", after="+", empty="&mdash;"),
            col.amount(' style="width:25%" | Wazam', "wazam", before="Score ", after="+", empty="&mdash;"),
        ],
    )
    jobs = Table(
        "job_rows", key="job",
        columns=[
            col.picture(" Icon ", file="Dung3Job{job}.png", id="icon", link=False),
            col.plain(" Job Description ", "goal", id="text"),
            col.amount(" Req Amt ", "required"),
            col.note(" Notes"),
        ],
    )
    # Grandfrog's Gazebo's frog parts: each part, the monster that drops it and
    # the chance, and the monster it summons.
    frogParts = Table(
        "frog_part_rows", key="part_key", caption="Frog Parts", form="table",
        columns=[
            col.picture("Image", file="{item}.png", id="image", link=False),
            col.link("Name", "item", id="name"),
            col.plain("Description", "description"),
            _monster("Source", "source"),
            _monster("Summons", "summons"),
            col.chance("Drop chance", "chance"),
        ],
    )
    # Each summoning stage's ingredients; the Grandfrogger it summons is the
    # wiki's name for the stage: a note's boss=.
    grandfroggers = Table(
        "frogger_rows", key="stage_key", caption="Summoning Grandfrogger", form="table",
        columns=[
            col.picture("Image", file="Stage {stage_key} Idle.gif", id="image", size=72, link=False,
                        noted=Noted("boss", format="{} Idle.gif")),
            col.link("Boss", "stage_name", id="boss", noted=Noted("boss")),
            col.list_of("Ingredients", "ingredients", col.amount(field="count", before="* ", after="x ",
                                                                  then=[col.plain(field="item")]),
                        id="parts", sep="\n", before="\n"),
        ],
    )
    # One summoning stage's ingredients (stage=, from 0), for its Grandfrogger's page.
    summonItems = Table(
        "summon_rows", key="item", caption="Items needed to summon {{PAGENAME}}", filters=["stage"], form="table",
        collapsible=True, style="margin:left", notes=False,
        columns=[col.item("Items Needed", "item", quantity=col.amount(field="count"))],
    )
    # One keychain tier's bonuses (tier=1, 2 or 3): each bonus its keychains roll,
    # at its low, medium and high level.
    keychains = Table(
        "keychain_rows", key="bonus", caption="Tier {tier} Keychains", filters=["tier"], form="table", notes=False,
        columns=[
            col.plain("Bonus", "bonus"),
            col.amount("Low", "low"),
            col.amount("Medium", "medium"),
            col.amount("High", "high"),
        ],
    )

    def call_for(self, function: str, args: str, page: str | None = None) -> tuple[str, str]:
        """An article's ``names=`` and ``rooms=`` lists are the ``name=`` and ``room=`` filters."""
        return function, args.replace("|names=", "|name=").replace("|rooms=", "|room=")

    def enemy_rows(self) -> list[dict[str, Any]]:
        return [
            {"name": one["name"], "hp": figure(one["health"]),
             "dmg": figure(one["damage"]) if one["damage"] > 0 else None,
             "dcred": figure(one["credits"]), "fcred": figure(one["flurboCredits"]),
             "itemdr": figure(one["itemChance"]), "coins": figure(one["coins"]),
             "cdc": figure(one["cardChance"]) if one["cardChance"] else None}
            for one in _enemies(self.source)
        ]

    def room_rows(self) -> list[dict[str, Any]]:
        return [one | {"goal": goal(one["text"])} for one in _payload(self.source)["rooms"]]

    def job_rows(self) -> list[dict[str, Any]]:
        return [one | {"goal": goal(one["text"])} for one in _payload(self.source)["jobs"]]

    def frog_part_rows(self) -> list[dict[str, Any]]:
        return [one | {"part_key": f"{int(one['part'])}"} for one in _frog_parts(self.source)]

    def frogger_rows(self) -> list[dict[str, Any]]:
        return [
            {"stage_key": f"{int(one['stage'])}", "stage_name": f"Stage {int(one['stage'])}",
             "ingredients": one["ingredients"]}
            for one in _payload(self.source)["grandfroggers"]
        ]

    def summon_rows(self) -> list[dict[str, Any]]:
        return [part | {"stage": one["stage"]} for one in _payload(self.source)["grandfroggers"]
                for part in one["ingredients"]]

    def keychain_rows(self) -> list[dict[str, Any]]:
        return [
            {"tier": one["tier"], "bonus": bonus["bonus"], "low": bonus["levels"][0], "medium": bonus["levels"][1],
             "high": bonus["levels"][2]}
            for one in _payload(self.source)["keychains"] for bonus in one["bonuses"]
        ]

    def module_keys(self) -> dict[str, Any]:
        """The keys ``Module:Dungeon`` reads until its tables are drawn from ``_tables``."""
        return _payload(self.source)
