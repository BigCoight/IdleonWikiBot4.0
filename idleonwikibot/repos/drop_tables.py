"""What the drop-table readers share: a monster named from its reference, and Stencyl's numbered tables."""

from __future__ import annotations

from idleonwikibot.models.enums.source_named_by import SourceNamedBy
from idleonwikibot.repos.enemy.monster_repo import MonsterRepo
from idleonwikibot.repos.version import Version


class DropTableReads:
    """Shared by the repositories that read the game's drop tables."""

    version: Version
    monsters: MonsterRepo

    def _monster(self, reference: str) -> tuple[str, SourceNamedBy]:
        """A monster's display name, or an admitted gap.

        Five references in the drop tables are tables rather than monsters -- a
        boss's shared list, the giant-mob mechanic, two extra tree nodes -- and
        `scripts.MonsterDefinitions` defines none of them. Their drops are real
        and are kept; naming one after the monster whose list it most resembles
        would be an invention, because the chances differ.
        """
        monster = self.monsters.get(reference)
        if monster is None:
            return "", SourceNamedBy.Unnamed
        return str(monster.name), SourceNamedBy.Monster
