"""Where an item comes from when the game's own files do not say.

The wiki keeps these on hub pages -- the Gem Shop, an event, a card pack, a boss
-- each recording what that page gives out. The item's own page says nothing
about it. This reads them and writes each as an
``{{ItemWrittenSourceStore}}`` call for the page of the item it is about,
filling **WrittenSourceData**.

**Read from the table, not from the pages.** A call is not always written in a
page's wikitext: ``{{Skilling/row}}`` on the Mining page makes one for every
node, so parsing for the literal call misses about a hundred rows, every mining,
fishing, choppin and catching node among them. ``ExtraSourceData`` holds them
all, already resolved -- including the 318 calls that leave ``Source`` and
``Link`` to default to the page they sit on.

**The hub pages keep their calls.** Nothing is stripped, and ``ExtraSourceData``
goes on holding what it holds. The new table stands beside the old one and
``Module:ItemSources`` reads the new one, so a source is drawn once.
"""

from __future__ import annotations

import html as H
from dataclasses import dataclass, field

#: The call this writes.
STORE = "{{ItemWrittenSourceStore"

#: Every parameter carried, in the order the call writes them.
CARRIED = ("Item", "Source", "Link", "SpecialText", "Category", "EventRules")

#: What the wiki's own template stores for an optional part left unsaid. Written
#: out it would say the word rather than leave the column empty.
NOTHING = ("", "None", "0")


@dataclass(frozen=True, slots=True)
class Written:
    """One hand-written source, for one item."""

    item: str
    values: dict[str, str] = field(default_factory=dict)

    def call(self) -> str:
        """The store call for the item's own page.

        A pipe inside a value is written ``{{!}}``. The table stores what the
        wiki's own call expanded to, so a link naming a section --
        ``Events/Anniversary|4th Anniversary Event`` -- arrives with a real pipe
        in it, which would end the parameter and leave the rest as a positional
        one.
        """
        said = [STORE]
        for name in CARRIED:
            value = (self.values.get(name) or "").strip()
            if value and value not in NOTHING:
                said.append(f"|{name}=" + value.replace("|", "{{!}}"))
        return "".join(said) + "}}"


def from_table(rows: list[dict[str, str]]) -> list[Written]:
    """The rows of ``ExtraSourceData``, as calls for the item pages.

    A row whose ``Source`` still holds ``{{{`` came from a call somebody got
    wrong and belongs to no item, so it is dropped rather than copied forward.
    """
    out = []
    for row in rows:
        item = H.unescape(row.get("Item") or "").strip()
        said = H.unescape(row.get("Source") or "")
        if not item or "{{{" in said or "{{{" in item:
            continue
        out.append(Written(item, {
            name: H.unescape(row.get(name) or "") for name in CARRIED
        } | {"Item": item}))
    return out


def from_override(named: dict[str, str]) -> list[Written]:
    """The bot's own hand-written sources, read from its override file.

    ``overrides/tables/custom_sources.toml`` records where an item comes from
    when the game says nothing, and its own header says its evidence is the
    wiki. It is published here rather than to ``ItemSourceData``, which holds
    what the game states.

    Args:
        named: internal name to the item's name, from ``ItemData``. An item the
            wiki does not name is skipped: there is no page to write a call on.
    """
    from idleonwikibot.repos.overrides import load

    out = []
    for entry in load("custom_sources").get("source", []):
        name = str(entry.get("name", ""))
        page = str(entry.get("page", "")) or name
        for internal in entry.get("items", []):
            item = named.get(str(internal))
            if item:
                out.append(Written(item, {
                    "Item": item, "Source": name, "Link": page,
                }))
    return out


def block(rows: list[Written]) -> str:
    """The calls for one item, one per line, in a settled order.

    The same source recorded twice -- by the wiki and by the override, or by two
    hub pages -- is written once, or the tables would draw it twice.
    """
    said, seen = [], set()
    for row in sorted(rows, key=lambda one: (one.values.get("Source") or "",
                                             one.values.get("Link") or "")):
        call = row.call()
        if call in seen:
            continue
        seen.add(call)
        said.append(call)
    return "\n".join(said)
