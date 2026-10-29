"""What the drop-table readers share: a monster named from its reference, and Stencyl's numbered tables."""

from __future__ import annotations

from idleonwikibot.core.extract.game_values import records, whole
from idleonwikibot.models._core.source_named_by import SourceNamedBy
from idleonwikibot.repos._core.version import Version
from idleonwikibot.repos.enemies.monster_repo import MonsterRepo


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

    def _table(self, section: str) -> dict[int, str]:
        """One of Stencyl's numbered tables, as id to name.

        Empty where the capture had no packed asset blob to read it out of. That
        costs the handler names and nothing else, so it is not an error -- a
        bundle handed over on its own has no blob beside it.
        """
        if not self.version.has_section(section):
            return {}
        return {
            whole(row["id"], f"{section} id"): str(row.get("name") or "")
            for row in records(self.version.section(section), f"{self.version.version} section {section}")
            if row.get("id") is not None
        }
