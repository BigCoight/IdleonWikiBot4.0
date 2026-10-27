"""Which folder a monster's sprite sheet and its animations share.

One rule in one place, because two things need the same answer and they sit on
opposite sides of a stage boundary: the **image export** files the sheet, and the
**sprite export** files the GIFs cut out of it. A sheet in ``_other/`` whose
animations are in ``Companion/`` is the reading nobody wants, and it is the sort
of thing that happens when one rule is written twice.

**A monster is usually several things at once**, so the order is the design.
94 of 219 sheets are both a world monster and a companion -- Green Mushroom is a
Blunder Hills monster you can also own -- and all five Rift monsters are
companions too. Each sheet is written once, so:

1. a group in ``overrides/sprites/sprite_groups.toml`` -- ``Rift``, ``Miniboss``. First
   because these are the cases where the derived answer is true and unhelpful:
   every Rift monster is in the companion table, and the Rift is still where you
   would look for one.
2. the **world** ``MonsterMapRepo`` places the monster in, which covers 112 sheets
   and is the game saying so outright. Before the companion table on the
   maintainer's call: a Blunder Hills monster belongs under Blunder Hills, even
   though you can also own it.
3. ``Companion`` where ``CompanionRepo`` has the monster -- 68 sheets once the
   first two have taken theirs. **That table is the roster**: checked against
   the wiki's list of 65 companions, every one of them is in it. The 104 it
   holds beyond the wiki are ones the wiki, last updated four months ago, has
   not caught up on -- and one is an unreleased row.
4. :data:`NO_WORLD` for the 30 that are none of those: healing runes, ore nodes,
   event drops and the spawned-only enemies. Naming a folder for them out of the
   shape of their ids would be a folder name nobody can look up.
"""

from __future__ import annotations

from idleonwikibot.repos._core.overrides import sprite_groups

#: The folder for a monster with no group, no world and no companion entry.
#: Underscored like ``_other/`` and ``_loose/``: not one of the game's own names.
NO_WORLD = "_other"

#: What the companion folder is called. Not read from the override file -- it is
#: derived from `CompanionRepo` rather than written down, so it has no entry
#: there to take its name from.
COMPANION = "Companion"


def sprite_folder(monster: str, world: str, companion: bool = False) -> str:
    """The folder name for one monster's sheet and animations.

    Args:
        monster: The registration key -- ``rift1``, ``w6a1``. Keys rather than
            display names throughout: a key survives the renames a display name
            goes through.
        world: What ``MonsterMapRepo`` says, or ``""`` where it says nothing.
        companion: Whether ``CompanionRepo`` holds this monster.
    """
    groups = sprite_groups()
    if monster in groups:
        return groups[monster]
    # Longest wildcard wins, so a general rule and a specific exception can sit
    # side by side without the order in the file mattering. The shipped file
    # uses none, and says at length why exact keys are safer.
    matches = [
        (len(pattern), groups[pattern])
        for pattern in groups
        if pattern.endswith("*") and monster.startswith(pattern[:-1])
    ]
    if matches:
        return max(matches)[1]
    if world:
        return world
    return COMPANION if companion else NO_WORLD
