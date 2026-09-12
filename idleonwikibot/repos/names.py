"""Which of the game's id namespaces a repository's keys live in.

Two namespaces, and keeping them apart is the whole design
----------------------------------------------------------

Names come from two shapes: ``scripts.MonsterDefinitions`` at ``.Name`` and the
six ``scripts.ItemDefinitions*`` at ``.common.displayName``. A single flat
``id -> name`` map over both would be simpler and would be wrong, because
**52 ids exist in both and mean different things**:

===============  ==========================  ========================
Internal id      As a monster                As an item
===============  ==========================  ========================
``Copper``       ``Copper`` (the ore node)   ``Copper Ore``
``Crystal1``     ``Crystal Crabal``          ``Desert Topaz``
``OakTree``      ``Oak Tree``                ``Oak Logs``
===============  ==========================  ========================

That is not hypothetical. Six of the 52 are live in ``CompanionRepo`` today, so
a flat map built items-first names six companions after gemstones --
confidently, on data that looks perfectly well behaved. **Say which namespace
you are asking about.**

A repository declares that with :attr:`Repository.names_from`, and there is no
"try one, fall back to the other" mode. A fallback is exactly how the wrong
answer would get in, and a repository whose keys are monsters has no business
finding an item.

The names themselves are :class:`~repos.misc.display_name_repo.DisplayNameRepo`'s,
which is the only thing that resolves one. This module is the vocabulary it and
its callers share.
"""

from __future__ import annotations

from enum import StrEnum
from typing import TYPE_CHECKING

if TYPE_CHECKING:
    pass


class NameSource(StrEnum):
    """Which of the game's two id namespaces a repository's keys live in.

    Written out rather than inferred from the repository's category: 52 ids are
    in both namespaces, so guessing wrong is silent and produces a real-looking
    name from the wrong table.
    """

    #: Keyed by an item's internal name -- ``Copper``, ``TrapBoxSet1``.
    ITEM = "item"

    #: Keyed by a monster's registration key -- ``babaMummy``, ``fm_frog``.
    MONSTER = "monster"

    #: Keyed by an NPC's own id -- ``Dog_Bone``.
    NPC = "npc"

    #: Keyed by a card's own id -- ``A0``, ``Z27``. The same card is also in the
    #: item namespace as ``CardsA0``, because the game mentions it both ways.
    CARD = "card"
