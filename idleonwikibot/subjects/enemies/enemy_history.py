"""An enemy's History."""

from __future__ import annotations

from idleonwikibot.core.wiki.history.subject import HistorySubject


class EnemyHistory(HistorySubject):
    """Every enemy's article. Enemies has no History of its own."""

    kind = "enemy"
    system = "Enemies"
    drawn = False
    # Keyed by a monster and about something else: a pet's stats, a companion, a Rift or
    # Death Note entry, a dungeon's copy.
    not_about = frozenset({"BreedingPetStatRepo", "CompanionRepo", "DeathNoteMonsterRepo", "DungeonEnemyRepo",
                           "RiftMonsterRepo"})
