"""LastOnlyStats."""

from __future__ import annotations

from idleonwikibot.models._core.base import Model


class LastOnlyStats(Model):
    """A row whose game text adds every entry's stats where its code keeps only the last entry's."""

    #: The stats each entry sets rather than adds, so only the last entry's count; empty where
    #: every entry's add up.
    last_only: list[str] = []
