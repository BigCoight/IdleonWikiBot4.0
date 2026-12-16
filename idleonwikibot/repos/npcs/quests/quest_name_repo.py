"""The quest log's titles."""

from __future__ import annotations

import re

from idleonwikibot.models._core.plain_values import Texts, whole_of
from idleonwikibot.models.npcs.quests.quest_name import QuestName
from idleonwikibot.overrides.constants import section_column
from idleonwikibot.repos._core.base import Repository
from idleonwikibot.repos._core.places import Place
from idleonwikibot.repos._core.section import Section

TITLE = section_column(0)
NPC = section_column(1)
DIFFICULTY = section_column(2)
DIALOGUE_INDEX = section_column(3)

#: The game's blank. One whole row of the section is four of these.
BLANK = "f"

#: Leading digits, for a column that is a number with a stray letter on two rows.
LEADING_DIGITS = re.compile(r"\d+")


class QuestNameRepo(Repository[QuestName]):
    """`SceneNPCquestInfo`, keyed by the NPC and the dialogue line.

    **The difficulty is the row's leading digits, not `diff[0]`.** Taking the
    first *character* publishes the three quests at difficulty 10 as difficulty
    1, and gets the one row reading `4f` right by luck rather than by reading.

    **Two tables beside it are read as well.** `SceneNPCquestOrder` is 349 long,
    the same as this one, and its *n*th entry is the internal name of the quest
    the *n*th row describes -- so a row gains the string `NpcRepo` already
    carries, and the two join directly instead of by position.
    `QuestsToRECLAIM` names the 40 quests that can be handed in again.
    """

    infos = Section(Texts, "SceneNPCquestInfo")
    quest_order = Section(Texts, "SceneNPCquestOrder", one=True)
    reclaim = Section(Texts, "QuestsToRECLAIM", one=True)
    columns_from = "SceneNPCquestInfo"
    place = Place("Quests")

    def build(self) -> None:
        order = self.quest_order.values
        reclaimable = set(self.reclaim.values)
        rows = self.infos

        if len(order) != len(rows):
            self.version.problem(
                f"SceneNPCquestInfo holds {len(rows)} row(s) and "
                f"SceneNPCquestOrder names {len(order)} quest(s); they are "
                f"joined by position"
            )

        for index, info in rows.items():
            row = info.values
            if row[DIALOGUE_INDEX] == BLANK:
                continue
            difficulty = LEADING_DIGITS.match(row[DIFFICULTY])
            if difficulty is None:
                self.version.problem(
                    f"SceneNPCquestInfo row {index} ({row[TITLE]!r}) has "
                    f"{row[DIFFICULTY]!r} where every other row has a number"
                )
                continue
            npc = row[NPC].replace("_", " ")
            self.add(
                f"{npc}{row[DIALOGUE_INDEX]}",
                QuestName(
                    npc=npc,
                    dialogue_index=whole_of(row[DIALOGUE_INDEX]),
                    internal_name=order[index] if index < len(order) else "",
                    reclaimable=order[index] in reclaimable
                    if index < len(order)
                    else False,
                    name=row[TITLE],
                    difficulty=int(difficulty.group(0)),
                ),
            )
