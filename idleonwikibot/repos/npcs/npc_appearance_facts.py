"""When each NPC is shown, from the game's code, by the NPC's internal name."""

from __future__ import annotations

from idleonwikibot.facts.npcs.npc_appearance import NPC_APPEARANCE
from idleonwikibot.models._core.plain_values import Texts
from idleonwikibot.models.npcs.npc_appearance import NpcAppearance
from idleonwikibot.repos._core.base import Repository
from idleonwikibot.repos._core.places import Place
from idleonwikibot.repos._core.section import Section


class NpcAppearanceFacts(Repository[NpcAppearance]):
    """The ``npc_appearance`` code fact, keyed by the NPC's internal name, each class named by
    ``ClassNames``. A build extracted before the fact existed holds nothing here."""

    class_names = Section(Texts, "ClassNames", one=True)
    place = Place("NPCs")
    facts_optional = True

    def build(self) -> None:
        fact = self.fact(NPC_APPEARANCE)
        if fact is None:
            return
        names = [one.replace("_", " ").title() for one in self.class_names.values]
        for npc, one in fact.npcs.items():
            self.add(npc, NpcAppearance(
                npc=npc, first_level=one.get("first_level"), highest_level=one.get("highest_level"),
                classes=[names[at] for at in one.get("classes", []) if at < len(names)],
                talk_level=one.get("talk_level")))
