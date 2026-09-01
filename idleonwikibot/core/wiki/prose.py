"""The wiki's own prose, and the titles that differ from a thing's name.

A wiki page is mostly what the game says and partly what a person wrote about it
-- where an NPC stands, which quest a drop is attached to. The game ships none of
that, and this reads the file that holds it.

**Absent and empty are different answers here**, and the page renders them
differently, so both are kept: a quest nobody has written a note for gets a
single space, and a quest somebody looked at and found nothing to say about gets
nothing. Collapsing the two would quietly claim that every unwritten note had
been checked.
"""

from __future__ import annotations

from dataclasses import dataclass
from functools import cache
from typing import Any

from idleonwikibot.repos.overrides import load

#: What a quest with no entry of its own renders as. A single space rather than
#: nothing, because that is what says *nobody wrote one*.
UNWRITTEN = " "


@dataclass(frozen=True, slots=True)
class Prose:
    """What the wiki says about one thing, over and above the game's data."""

    #: The page's title. The thing's own name unless a title was written down.
    title: str
    #: The paragraph under the infobox. Empty where none was written.
    notes: str
    #: Quest title to its note, holding only the quests somebody wrote about.
    quests: dict[str, str]

    def quest_note(self, name: str) -> str:
        """The note for one quest, or a space where nobody has written one."""
        return self.quests.get(name, UNWRITTEN)


EMPTY = Prose(title="", notes="", quests={})


@cache
def _npc_table() -> dict[str, Prose]:
    rows: dict[str, Prose] = {}
    for entry in load("wiki_pages").get("npc", []):
        name = str(entry["name"])
        rows[name] = Prose(
            title=str(entry.get("title") or name),
            notes=str(entry.get("notes") or ""),
            quests={
                str(one["name"]): str(one.get("notes") or "")
                for one in _rows(entry.get("quests"))
            },
        )
    return rows


def _rows(value: Any) -> list[dict[str, Any]]:
    return list(value) if value else []


def for_npc(name: str) -> Prose:
    """What the wiki says about this NPC, keyed as ``NpcRepo`` keys it.

    Returns:
        An entry with the name as its title and nothing else, for an NPC nobody
        has written about. Every NPC gets a page; not every NPC gets a paragraph.
    """
    found = _npc_table().get(name)
    return found if found is not None else Prose(title=name, notes="", quests={})
