"""Transcribing a hand-written source onto the page of the item it is about.

``{{Sources/datarow}}`` calls sit on hub pages -- the Gem Shop, an event, a card
pack, a boss -- each naming an item that page gives out. The item's own page
says nothing about it. This reads those calls and writes each one onto its
item's page as a ``{{ItemWrittenSourceStore}}`` call, filling **WrittenSourceData**.

**The hub pages keep their calls.** They are not edited, and **ExtraSourceData**
goes on holding what it holds. The new table stands beside the old one, and
``Module:ItemSources`` reads the new one, so a source is drawn once.

**Source and Link are written out.** ``{{Sources/datarow}}`` defaults both to
``{{PAGENAME}}``, which means the hub page a call sits on. The same call on the
item's page would mean the item, so the hub's name is written in as the call is
transcribed. 318 of the calls leave one or both out.
"""

from __future__ import annotations

from dataclasses import dataclass

from idleonwikibot.core.wiki.item_page import closes_at, parameter

#: The call being read.
DATAROW = "{{Sources/datarow"

#: The call being written.
STORE = "{{ItemWrittenSourceStore"

#: Parameters ``{{Sources/datarow}}`` fills from the page it sits on, which is
#: why they have to be written out before the call can move.
FROM_PAGE = ("Source", "Link")

#: Every parameter carried across, in the order the new call writes them.
CARRIED = ("Item", "Source", "Link", "SpecialText", "Category", "EventRules")


@dataclass(frozen=True, slots=True)
class Written:
    """One hand-written source, and the hub page it was written on."""

    item: str
    page: str
    values: dict[str, str]

    def call(self) -> str:
        """The ``{{ItemWrittenSourceStore}}`` call for the item's own page."""
        said = [STORE]
        for name in CARRIED:
            value = self.values.get(name, "")
            if not value and name in FROM_PAGE:
                value = self.page
            if value:
                said.append(f"|{name}={value}")
        return "".join(said) + "}}"


def calls_in(text: str) -> list[str]:
    """Every ``{{Sources/datarow}}`` call a page makes, whole."""
    out, at = [], 0
    while True:
        at = text.find(DATAROW, at)
        if at < 0:
            return out
        end = closes_at(text, at)
        out.append(text[at:end])
        at = end


def written_on(page: str, text: str) -> list[Written]:
    """Every hand-written source a hub page records."""
    out = []
    for call in calls_in(text):
        values = {name: parameter(call, name.lower()) for name in CARRIED}
        item = values.get("Item", "")
        if item:
            out.append(Written(item, page, values))
    return out


def block(rows: list[Written]) -> str:
    """The calls for one item, one per line, in the order they were found.

    The same source written twice on two hub pages is kept once: two identical
    rows would draw the source twice.
    """
    said, seen = [], set()
    for row in sorted(rows, key=lambda one: (one.page, one.values.get("Source", ""))):
        call = row.call()
        if call in seen:
            continue
        seen.add(call)
        said.append(call)
    return "\n".join(said)
