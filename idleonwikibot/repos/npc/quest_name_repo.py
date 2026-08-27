"""The quest log's titles."""

from __future__ import annotations

import re

from idleonwikibot.models.npc.quest_name import QuestName
from idleonwikibot.repos.base import Repository

TITLE, NPC, DIFFICULTY, DIALOGUE_INDEX = range(4)

#: The game's blank. One whole row of the section is four of these.
BLANK = "f"

#: Leading digits, for a column that is a number with a stray letter on two rows.
LEADING_DIGITS = re.compile(r"\d+")


class QuestNameRepo(Repository[QuestName]):
    """`SceneNPCquestInfo`, keyed by the NPC and the dialogue line.

    3.0 read the difficulty as `diff[0]` -- the first *character* -- so the three
    quests at difficulty 10 were published as difficulty 1, and the one row
    reading `4f` came out as 4 by luck rather than by reading. The leading digits
    are parsed here, which gets both right.

    Two tables beside it had never been read. `SceneNPCquestOrder` is 349 long,
    the same as this one, and its *n*th entry is the internal name of the quest
    the *n*th row describes -- so a row gains the string `NpcRepo` already
    carries, and the two join directly instead of by position.
    `QuestsToRECLAIM` names the 40 quests that can be handed in again.
    """

    sections = ("SceneNPCquestInfo", "SceneNPCquestOrder", "QuestsToRECLAIM")
    columns_from = "SceneNPCquestInfo"
    category = "Npc"

    def build(self) -> None:
        order = self.section("SceneNPCquestOrder")
        reclaimable = {str(one) for one in self.section("QuestsToRECLAIM")}
        rows = self.section("SceneNPCquestInfo")

        if len(order) != len(rows):
            self.version.problem(
                f"SceneNPCquestInfo holds {len(rows)} row(s) and "
                f"SceneNPCquestOrder names {len(order)} quest(s); they are "
                f"joined by position"
            )

        for index, row in enumerate(rows):
            if str(row[DIALOGUE_INDEX]) == BLANK:
                continue
            difficulty = LEADING_DIGITS.match(str(row[DIFFICULTY]))
            if difficulty is None:
                self.version.problem(
                    f"SceneNPCquestInfo row {index} ({row[TITLE]!r}) has "
                    f"{row[DIFFICULTY]!r} where every other row has a number"
                )
                continue
            npc = str(row[NPC]).replace("_", " ")
            self.add(
                f"{npc}{row[DIALOGUE_INDEX]}",
                QuestName(
                    npc=npc,
                    dialogue_index=row[DIALOGUE_INDEX],
                    internal_name=str(order[index]) if index < len(order) else "",
                    reclaimable=str(order[index]) in reclaimable
                    if index < len(order)
                    else False,
                    name=row[TITLE],
                    difficulty=int(difficulty.group(0)),
                ),
            )
