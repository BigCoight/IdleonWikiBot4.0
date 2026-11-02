"""Each event box's loot table as it opens with no event running."""

from __future__ import annotations

from idleonwikibot.repos.events.event_box_table_repo import EventBoxTableRepo


class EventBoxIdleTableRepo(EventBoxTableRepo):
    """`EventBoxTableRepo` with the leaves that need a running event left out
    and the test that none runs no longer a condition: what an item gives when
    opened in this build outside any event."""

    idle = True
