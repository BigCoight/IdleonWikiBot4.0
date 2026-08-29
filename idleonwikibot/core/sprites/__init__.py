"""Cutting the game's sprite sheets into the animations they hold.

A monster is one picture in the export -- a sheet of 30-odd frames laid out in a
grid -- and what a reader wants is the monster walking. This package cuts the
grid and writes three GIFs per monster: idle, walking, dead.

**Almost all of it is derived rather than told.** The tool that did this before
hardcoded three tables; the game turns out to ship two of them:

===========================  ==================================================
which sheet is which monster ``resources.mbs``: sprite 2's animation names are
                             the monsters' own registration keys
how many frames, how long    the same record, per animation
where walking and dying start ``MonsterDefinitions``: ``MovingFrame``,
                             ``DeathFrame``
**the frame grid**           **nowhere.** :mod:`sprites.grid` works it out from
                             the picture, and a human can override it
===========================  ==================================================

The grid is the one inference here, and it is kept in its own module behind the
same firewall every other inference in this project sits behind: it proposes,
an override file beats it, and a sheet it cannot resolve produces **no GIF** and
a line in a report rather than a plausible-looking animation of a monster
sliced down the middle.
"""
