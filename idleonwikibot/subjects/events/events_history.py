"""The events' History: none."""

from __future__ import annotations

from idleonwikibot.core.wiki.history.subject import HistorySubject


class EventsHistory(HistorySubject):
    """An event is read against the same event of another year, not as one page of every event's."""

    system = "Events"
    drawn = False


class EventShopHistory(HistorySubject):
    """As Events."""

    system = "Event Shop"
    drawn = False
