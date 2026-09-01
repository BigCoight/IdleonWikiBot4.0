"""What kind of thing a row of ``NjEQ`` is."""

from __future__ import annotations

from enum import StrEnum


class NinjaItemKind(StrEnum):
    """The six kinds of ninja gear, from ``NjEQ``'s first column.

    The game tests this column directly -- ``NjEQ[id][0] == 1`` selects the
    hand-slot kinds and ``== 2`` the charms -- and it partitions the table
    exactly along the six filename prefixes, so a kind is both what the game
    branches on and what the picture is called.

    **The kind decides what the other columns mean**, which is why the rows are
    six models rather than one: column 3 is a hat's description and every other
    kind's bonus value, and no single field can be true of both.
    """

    #: ``NjItem`` -- a hat.
    Hat = "hat"
    #: ``NjGl`` and ``NjWep`` -- the two hand slots, told apart by column 1.
    Hand = "hand"
    #: ``NjTr`` -- a charm.
    Charm = "charm"
    #: ``NjTrP`` -- a pristine charm, collected in the lobby.
    PristineCharm = "pristineCharm"
    #: ``NjGem`` -- a gemstone.
    Gemstone = "gemstone"
    #: ``NjSym`` -- a symbol, which upgrades a charm slot.
    Symbol = "symbol"
