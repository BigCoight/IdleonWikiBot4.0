"""Which folder a monster's sprite sheet and its animations share.

One rule in one place, because two things need the same answer and they sit on
opposite sides of a stage boundary: the **image export** files the sheet, and the
**sprite export** files the GIFs cut out of it. A sheet in ``_other/`` whose
animations are in ``Companion/`` is the reading nobody wants, and it is the sort
of thing that happens when one rule is written twice.

Three sources, in this order:

1. a hand-written group in ``overrides/sprite_groups.toml`` -- ``Companion``,
   ``Miniboss``. First for decision 124's reason: the entries worth writing down
   are the ones the automatic answer gets wrong.
2. the **world** ``MapDataRepo`` places the monster in, which covers 112 of 219
   sheets and is the game saying so outright.
3. :data:`NO_WORLD` for the rest -- 91 crystals, bosses, rift monsters and
   spawned-only enemies that appear in no map table at all. Naming a folder for
   them out of the shape of their ids would be decision 22 in a new place.

Nothing on 1.20a is in both a group and a world, since a companion is in no map
table either -- but the order is stated rather than left to luck.
"""

from __future__ import annotations

from idleonwikibot.repos.overrides import sprite_groups

#: The folder for a monster with neither a group nor a world. Underscored like
#: ``_other/`` and ``_loose/``: not one of the game's own names.
NO_WORLD = "_other"


def sprite_folder(monster: str, world: str) -> str:
    """The folder name for one monster's sheet and animations.

    Args:
        monster: The registration key -- ``Pet0``, ``w6a1``.
        world: What ``MapDataRepo`` says, or ``""`` where it says nothing.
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
    return world or NO_WORLD
