"""The state a rule function reads, gathered from what this project already has.

A rule asks the engine for two kinds of thing and nothing else: the shipped
tables, through ``getGameAttribute("CustomLists")``, and the player's own state,
through every other name. Both are already here -- the first as extracted
sections, the second as a real cloud save -- so the "engine" the harness needs
is a dictionary and a rule about what to do when it has no answer.

**What to do when it has no answer is the interesting half.** Three cases, and
they are deliberately not one:

- The developer's cache (``DNSM``). Empty is *correct*: the game tests it with
  ``hasOwnProperty`` before reading, which is the engine saying so itself, and
  every memoising rule starts by filling it in.
- An attribute the save does not carry, such as the engine's own scratch --
  ``DummyList``, ``MonsterHP``, ``Player``. Nothing can supply these, an empty
  map is a guess, and an answer resting on one is **not a check**. The harness
  records the name and the caller throws the answer away.
- An attribute the save carries in pieces. ``Cards`` is four keys, two of them
  per character; the loader already reassembles it and this hands over what it
  reassembled.

**One character.** A rule taking a character index reads that character's
attributes, and the harness supplies character 0 -- the account's first, which
is its main. A rule asked about anybody else reads the main's numbers, so the
character index is fixed rather than free, and callers are told which.
"""

from __future__ import annotations

from dataclasses import dataclass, field
from typing import Any

from idleonwikibot.core.save.state import Fragment, SaveState
from idleonwikibot.models._core.plain_values import Shipped
from idleonwikibot.repos._core.declared_sections import value_of
from idleonwikibot.repos._core.version import Version

#: Attributes the game holds as a cache rather than as data. Empty is the right
#: answer for these and is not an invented one.
CACHES = ("DNSM", "DummyNumbersStatManager")

#: Which character the harness answers for. The account's first, which is the
#: one the player's own numbers belong to.
MAIN = 0

#: Attributes the game builds at run time from something the save spells
#: differently. `GetPlayersUsernames` is the list of characters, and 25 rules
#: read it -- to index `PlayerDATABASE`, and to tell "this character" from the
#: others. The save has it under the server's own key.
DERIVED = {"GetPlayersUsernames": "playerNames"}


@dataclass
class Environment:
    """Everything the runner needs to answer a rule's reads."""

    #: Engine attribute -> the value the save holds for it.
    attributes: dict[str, Any] = field(default_factory=dict)
    #: Section name -> the rows the game ships, as `CustomLists` holds them.
    sections: dict[str, Any] = field(default_factory=dict)

    def as_job(self) -> dict[str, Any]:
        """The half of the runner's job file this module is responsible for."""
        return {
            "attributes": self.attributes,
            "sections": self.sections,
            "maps": {},
            "emptyCaches": list(CACHES),
        }


def build(save: SaveState, version: Version, who: int = MAIN) -> Environment:
    """One character's world: the shipped tables, and their own saved state.

    Args:
        save: A loaded cloud save.
        version: The build whose tables the rules will index into. **The same
            build the rules came from** -- a rule reading row 57 of a table that
            gained a row last patch reads a different row, and the answer would
            be wrong in a way nothing downstream could see.
        who: Which character's per-character attributes to supply.
    """
    found = Environment()
    for name in sorted(_section_names(version)):
        found.sections[name] = value_of(version, Shipped, name).values
    for attribute, fragments in save.account.items():
        found.attributes[attribute] = _assemble(fragments)
    for attribute, per_character in save.characters.items():
        pieces = per_character.get(who, [])
        if pieces:
            found.attributes.setdefault(attribute, _assemble(pieces))
    names = save.raw.get(DERIVED["GetPlayersUsernames"])
    if isinstance(names, list) and names:
        found.attributes.setdefault("GetPlayersUsernames", names)
        # `UserInfo[0]` is the character the client is *playing*, which every
        # rule that distinguishes "you" from "your alts" compares against. The
        # harness plays the main, so it is the main's name.
        found.attributes.setdefault("UserInfo", [names[who]])
        found.attributes.setdefault("PlayerDATABASE", _database(save, names))
    return found


def _assemble(fragments: list[Fragment]) -> Any:
    """One attribute out of the pieces the save file holds it in.

    Most attributes are one key. `Cards` is four -- two account-wide, two per
    character -- and `EquipmentMap` is two plus their lengths. Taking only the
    fragment that *is* the whole attribute drops those entirely, and the rules
    that read them then compute from an empty map and quietly disagree, which
    reads as the game disagreeing with this project's rules.
    """
    whole = [one for one in fragments if not one.steps]
    if whole:
        return whole[0].value
    keyed = [one for one in fragments if len(one.steps) == 1]
    if keyed and all(isinstance(one.steps[0], int) for one in keyed):
        width = max(int(one.steps[0]) for one in keyed) + 1
        built: list[Any] = [{"h": {}} for _ in range(width)]
        for one in keyed:
            built[int(one.steps[0])] = one.value
        return built
    return {"h": {str(one.steps[0]): one.value for one in keyed}}


def _database(save: SaveState, names: list[str]) -> dict[str, Any]:
    """`PlayerDATABASE`, which the game builds at load and the save does not hold.

    Keyed by character name, each holding that character's own attributes. 25
    rules read it -- every one that asks about a character other than the one
    being played -- and without it they all answer from an empty map.

    A Haxe `StringMap` is `{h: {...}}`, which is the shape the game indexes.
    """
    people: dict[str, Any] = {}
    for who, name in enumerate(names):
        attributes = {
            attribute: _assemble(per_character[who])
            for attribute, per_character in save.characters.items()
            if who in per_character
        }
        people[str(name)] = {"h": attributes}
    return {"h": people}


def _section_names(version: Version) -> list[str]:
    """Every shipped table, leaving out this project's own inventories.

    ``_assets`` and ``_savekeys`` are things this codebase wrote down, not
    things the game ships, and no rule of the game's has ever heard of them.
    """
    return [
        path.stem
        for path in version.directory.glob("*.json")
        if not path.name.startswith("_")
    ]
