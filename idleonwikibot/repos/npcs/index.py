"""Every repository at NPCs and its row model, for a subject's one import. Written by ``library``; a test fails when it is out of date."""

from __future__ import annotations

from idleonwikibot.models.npcs.dialogue_line import DialogueLine as DialogueLine
from idleonwikibot.models.npcs.frame_rules import FrameRules as FrameRules
from idleonwikibot.models.npcs.npc import Npc as Npc
from idleonwikibot.models.npcs.npc_appearance import NpcAppearance as NpcAppearance
from idleonwikibot.models.npcs.npc_head import NpcHead as NpcHead
from idleonwikibot.repos.npcs.dialogue_line_repo import (
    DialogueLineRepo as DialogueLineRepo,
)
from idleonwikibot.repos.npcs.frame_rules_facts import FrameRulesFacts as FrameRulesFacts
from idleonwikibot.repos.npcs.npc_appearance_facts import (
    NpcAppearanceFacts as NpcAppearanceFacts,
)
from idleonwikibot.repos.npcs.npc_head_repo import NpcHeadRepo as NpcHeadRepo
from idleonwikibot.repos.npcs.npc_repo import NpcRepo as NpcRepo
