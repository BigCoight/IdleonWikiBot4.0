"""What the drop-table readers share: a monster named from its reference, and Stencyl's numbered tables."""

from __future__ import annotations

from idleonwikibot.models._core.source_named_by import SourceNamedBy
from idleonwikibot.models.plumbing.assets.asset_records import ResourceRecord
from idleonwikibot.repos._core.declared_sections import rows_of
from idleonwikibot.repos._core.handler_sections import RESOURCES_SECTION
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

    def _actor_names(self) -> dict[int, str]:
        """Stencyl's resource table, as id to name.

        Empty where the capture had no packed asset blob to read it out of. That
        costs the handler names and nothing else, so it is not an error -- a
        bundle handed over on its own has no blob beside it. The scene table is
        :meth:`Version.scene_names`, absent for the same reason.
        """
        if not self.version.has_section(RESOURCES_SECTION):
            return {}
        return {row.id: row.name for row in rows_of(self.version, ResourceRecord, RESOURCES_SECTION).values()}
