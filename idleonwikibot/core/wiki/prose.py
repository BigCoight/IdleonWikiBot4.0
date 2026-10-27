"""The wiki's own prose, and the titles that differ from a thing's name.

A wiki page is mostly what the game says and partly what a person wrote about it
-- where an NPC stands, which quest a drop is attached to. The game ships none of
that, and this reads the files that hold it.

**Every note comes from the wiki itself.** `wiki_prose.toml` is what the pages
said when they were last read, and it is the only source of a paragraph or a
quest's note. Nothing falls back to an older copy: the only prose an older copy
can supply is prose the wiki no longer has, which is somebody's deletion and not
a gap to fill in. A thing whose page was not read has no note, and says so.

Titles are not prose: a title is the name of the page this project asks the wiki
for, so it has to be known before anything is read rather than found by reading.
An NPC's title is its name unless `item_tables.toml`'s `[wiki_names]` renames it
(`npc:D._Coral` is `Dancing Coral`).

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

from idleonwikibot.models._core.types import spaced
from idleonwikibot.repos._core.overrides import load, wiki_names

#: What a quest with no entry of its own renders as. A single space rather than
#: nothing, because that is what says *nobody wrote one*.
UNWRITTEN = " "


@dataclass(frozen=True, slots=True)
class Prose:
    """What the wiki says about one thing, over and above the game's data."""

    #: The page's title. The thing's own name unless a title was written down.
    title: str
    #: The paragraph under the infobox, and **three answers rather than two**:
    #: a paragraph somebody wrote, ``""`` where the infobox carries the
    #: parameter and nobody has filled it in, and None where the infobox has no
    #: such parameter at all. The wiki's own pages are overwhelmingly the middle
    #: one, so a reader that cannot say it writes no line where the page has an
    #: empty one -- which is a difference on every page it touches.
    notes: str | None
    #: Quest title to its note, holding only the quests somebody wrote about.
    quests: dict[str, str]

    def quest_note(self, name: str) -> str:
        """The note for one quest, or a space where nobody has written one."""
        return self.quests.get(name, UNWRITTEN)


EMPTY = Prose(title="", notes=None, quests={})

#: The namespace of an NPC's line in ``[wiki_names]``.
NPC = "npc:"


@cache
def _titles() -> dict[str, str]:
    """The page title each NPC is filed under, by the name ``NpcRepo`` keys it by, where it is not the name.

    Kept apart from the prose because it is not prose: it is what this project
    asks the wiki for, so it has to be known before a page can be read.
    """
    return {spaced(key.removeprefix(NPC)): title for key, title in wiki_names().items() if key.startswith(NPC)}


@cache
def _npc_table() -> dict[str, Prose]:
    return {
        str(entry["name"]): Prose(
            title=_titles().get(str(entry["name"]), str(entry["name"])),
            notes=_written(entry),
            quests=_quests(entry),
        )
        for entry in load("wiki_prose").get("npc", [])
    }


def _written(entry: dict[str, Any]) -> str | None:
    """One entry's paragraph, keeping the difference between blank and absent.

    The key is absent only where the page's infobox has no ``notes`` parameter
    at all; a parameter the page carries and nobody has filled in is stored as
    an empty string, and the two render differently.
    """
    return str(entry["notes"]) if "notes" in entry else None


def _quests(entry: dict[str, Any]) -> dict[str, str]:
    return {
        str(one["name"]): str(one.get("notes") or "")
        for one in _rows(entry.get("quests"))
    }


def _rows(value: Any) -> list[dict[str, Any]]:
    return list(value) if value else []


def _notes_by_name(section: str) -> dict[str, str | None]:
    """One section of the live read, by the key that section is keyed by."""
    return {
        str(entry["name"]): _written(entry)
        for entry in load("wiki_prose").get(section, [])
    }


@cache
def _item_table() -> dict[str, str | None]:
    return _notes_by_name("item")


@cache
def _enemy_table() -> dict[str, str | None]:
    return _notes_by_name("enemy")


def for_enemy(internal: str) -> str | None:
    """The paragraph the wiki shows under this monster's infobox.

    Keyed by the game's own name for the same reason an item's is: two monsters
    can reach the wiki under one display name, and the id is what tells them
    apart.

    Returns:
        The paragraph; ``""`` where the page carries the parameter and nobody
        has written in it; None where the page has no such parameter, and where
        the page has not been read at all. The last two are one answer here
        because they are one answer on the page: no line.
    """
    return _enemy_table().get(internal)


def for_item(internal: str) -> str | None:
    """The paragraph the wiki shows under this item's infobox.

    Keyed by the game's own name rather than the display name, because two
    items have shared a display name.

    Returns:
        The paragraph; ``""`` where the page carries the parameter and nobody
        has written in it; None where the page has no such parameter, and where
        the page has not been read at all. **The middle one is most of them** --
        1,674 of the 1,755 item pages read carry an empty ``notes`` -- and a
        reader that cannot say it writes no line where the page has one.
    """
    return _item_table().get(internal)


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
    return Prose(title=_titles().get(name, name), notes=None, quests={})
