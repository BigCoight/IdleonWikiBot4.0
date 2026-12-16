"""Every repository at Quests and its row model, for a subject's one import. Written by ``library``; a test fails when it is out of date."""

from __future__ import annotations

from idleonwikibot.models.npcs.quests.quest_meta import (
    AccountWideQuest as AccountWideQuest,
)
from idleonwikibot.models.npcs.quests.quest_meta import MainQuestLine as MainQuestLine
from idleonwikibot.models.npcs.quests.quest_name import QuestName as QuestName
from idleonwikibot.repos.npcs.quests.account_wide_quest_repo import (
    AccountWideQuestRepo as AccountWideQuestRepo,
)
from idleonwikibot.repos.npcs.quests.main_quest_repo import MainQuestRepo as MainQuestRepo
from idleonwikibot.repos.npcs.quests.quest_name_repo import QuestNameRepo as QuestNameRepo
