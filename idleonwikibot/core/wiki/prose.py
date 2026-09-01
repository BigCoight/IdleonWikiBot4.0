"""The wiki's own prose, and the titles that differ from a thing's name.

A wiki page is mostly what the game says and partly what a person wrote about it
-- where an NPC stands, which quest a drop is attached to. The game ships none of
that, and this reads the files that hold it.

**Every note comes from the wiki itself.** `wiki_prose.toml` is what the pages
said when they were last read, and it is the only source of a paragraph or a
quest's note. Nothing falls back to an older copy: the only prose an older copy
can supply is prose the wiki no longer has, which is somebody's deletion and not
a gap to fill in. A thing whose page was not read has no note, and says so.

Titles are not prose and come from `wiki_pages.toml`: a title is the name of the
page this project asks the wiki for, so it has to be known before anything is
read rather than found by reading.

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
def _titles() -> dict[str, str]:
    """The page title each NPC is filed under, where it is not the name.

    Kept apart from the prose because it is not prose: it is what this project
    asks the wiki for, so it has to be known before a page can be read.
    """
    return {
        str(entry["name"]): str(entry.get("title") or entry["name"])
        for entry in load("wiki_pages").get("npc", [])
    }


@cache
def _npc_table() -> dict[str, Prose]:
    return {
        str(entry["name"]): Prose(
            title=_titles().get(str(entry["name"]), str(entry["name"])),
            notes=str(entry.get("notes") or ""),
            quests=_quests(entry),
        )
        for entry in load("wiki_prose").get("npc", [])
    }


def _quests(entry: dict[str, Any]) -> dict[str, str]:
    return {
        str(one["name"]): str(one.get("notes") or "")
        for one in _rows(entry.get("quests"))
    }


def _rows(value: Any) -> list[dict[str, Any]]:
    return list(value) if value else []


def _notes_by_name(section: str) -> dict[str, str]:
    """One section of the live read, by the key that section is keyed by."""
    return {
        str(entry["name"]): str(entry.get("notes") or "")
        for entry in load("wiki_prose").get(section, [])
    }


@cache
def _item_table() -> dict[str, str]:
    return _notes_by_name("item")


@cache
def _enemy_table() -> dict[str, str]:
    return _notes_by_name("enemy")


def for_enemy(internal: str) -> str:
    """The paragraph the wiki shows under this monster's infobox.

    Keyed by the game's own name for the same reason an item's is: two monsters
    can reach the wiki under one display name, and the id is what tells them
    apart.

    Returns:
        Empty where the wiki has no paragraph for it, and the page then carries
        no ``notes`` parameter at all.
    """
    return _enemy_table().get(internal, "")


def for_item(internal: str) -> str:
    """The paragraph the wiki shows under this item's infobox.

    Keyed by the game's own name rather than the display name, because two
    items have shared a display name.

    Returns:
        Empty where the wiki has never had a paragraph for it -- and the page
        then carries no ``notes`` parameter at all, which is a different claim
        from carrying an empty one.
    """
    return _item_table().get(internal, "")


@cache
def _set_table() -> dict[str, str]:
    return {
        str(entry["name"]): str(entry.get("set") or "")
        for entry in load("wiki_pages").get("set", [])
    }


def set_of(internal: str) -> str:
    """Which equipment set this item's page shows it in, if any.

    The game does not group equipment into sets. The wiki does, by eye, and an
    item outside every set shows none rather than an empty one.
    """
    return _set_table().get(internal, "")


def for_npc(name: str) -> Prose:
    """What the wiki says about this NPC, keyed as ``NpcRepo`` keys it.

    Returns:
        An entry with the NPC's title and nothing else, for an NPC whose page
        has not been read or has nothing written on it. **The title survives
        where the prose does not**: it is how the page is found, so an NPC with
        no prose is still filed where the wiki files it.
    """
    found = _npc_table().get(name)
    if found is not None:
        return found
    return Prose(title=_titles().get(name, name), notes="", quests={})
