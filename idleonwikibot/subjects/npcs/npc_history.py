"""An NPC's History."""

from __future__ import annotations

from idleonwikibot.core.wiki.history.subject import HistorySubject


class NpcHistory(HistorySubject):
    """Every NPC's article. NPCs has no History of its own."""

    kind = "npc"
    system = "NPCs"
    drawn = False
