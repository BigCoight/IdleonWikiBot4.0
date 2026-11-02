"""``Module:Quest/data.json``: every quest an NPC offers, one row each."""

from __future__ import annotations

import json
from typing import TypedDict

from idleonwikibot.core.wiki import npc as npc_module
from idleonwikibot.core.wiki.data_page import JSON_MODEL, NOTICE, DataPage
from idleonwikibot.core.wiki.source import Source
from idleonwikibot.repos._core.places import Place
from idleonwikibot.repos.npcs.npc_repo import NpcRepo
from idleonwikibot.repos.npcs.quests.account_wide_quest_repo import AccountWideQuestRepo
from idleonwikibot.repos.npcs.quests.quest_name_repo import QuestNameRepo
from idleonwikibot.subjects._core.shared import name_key

#: The place this page is filed under: ``places.toml``'s system.
PLACE = Place("Quests")


class QuestRow(TypedDict):
    """One quest as the page's columns."""

    npc: str
    npcKey: str
    name: str
    nameKey: str
    internalName: str
    order: int
    text: str
    difficulty: float
    requirements: str
    consumed: str
    rewards: str
    accountWide: str
    reclaimable: str


def quest_rows(source: Source, only: str | None = None) -> list[QuestRow]:
    """Every quest an NPC offers, rendered as the page's columns; ``only`` limits it to the NPC shown by that name.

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
    reclaimable = {
        one.internal_name for one in source.repo(QuestNameRepo).as_list if one.reclaimable
    }

    rows: list[QuestRow] = []
    for key, one in source.repo(NpcRepo).items():
        npc_name = source.npc_name(str(key))
        if only is not None and npc_name != only:
            continue
        for order, quest in enumerate(one.quests, start=1):
            name = str(quest.name)
            rows.append(
                QuestRow(
                    npc=npc_name,
                    npcKey=name_key(npc_name),
                    name=name,
                    nameKey=name_key(name),
                    internalName=str(quest.internal_name),
                    order=order,
                    text=npc_module._summary(str(quest.text)),
                    difficulty=quest.difficulty,
                    requirements=npc_module._requirements(quest, source),
                    consumed="Yes" if quest.consume_items else "No",
                    rewards=", ".join(npc_module.component(part, source) for part in quest.rewards),
                    accountWide=_yes(str(quest.internal_name) in account_wide),
                    reclaimable=_yes(str(quest.internal_name) in reclaimable),
                )
            )
    return rows


def _yes(flag: bool) -> str:
    """A flag as the wiki's quest table writes one."""
    return "Yes" if flag else "No"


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
