"""The display names the game already ships, resolved from an internal id.

Most of this project's naming work is inference: a family of assets matches a
table's row count, a logic index is used the way a known list would be used, and
a human confirms or refuses it. **This is not that.** The game ships the name --
``babaMummy`` is ``King Doot``, ``slimeB`` is ``Glunko The Massive`` -- in seven
tables it already extracts, and most repositories simply never read them. So this
half is applied directly rather than proposed, and the firewall between the two
halves is deliberate.

Two namespaces, and keeping them apart is the whole design
------------------------------------------------------------------

The names come from two shapes: ``scripts.MonsterDefinitions`` at ``.Name`` and
the six ``scripts.ItemDefinitions*`` at ``.common.displayName``. A single flat
``id -> name`` map over both would be simpler and would be wrong, because
**52 ids exist in both and mean different things**:

===============  ==========================  ========================
Internal id      As a monster                As an item
===============  ==========================  ========================
``Copper``       ``Copper`` (the ore node)   ``Copper Ore``
``Crystal1``     ``Crystal Crabal``          ``Desert Topaz``
``OakTree``      ``Oak Tree``                ``Oak Logs``
===============  ==========================  ========================

That is not hypothetical. Six of the 52 are live in ``CompanionRepo`` today, so a
flat map built items-first names six companions after gemstones -- confidently,
on data that looks perfectly well behaved. **Say which namespace you are asking
about.**

A repository declares that with :attr:`Repository.names_from`, and there is no
"try one, fall back to the other" mode. A fallback is exactly how the wrong
answer would get in, and a repository whose keys are monsters has no business
finding an item.

Read through the repositories, not the sections
-----------------------------------------------

``ItemDetailRepo`` and ``MonsterRepo`` already parse these tables and already
resolve their own names, so this asks them rather than re-reading the JSON. That
costs two entries -- the raw tables hold 2,460 item names and the repository
keeps 2,458, the difference being padding rows it drops -- and it buys the
guarantee that a name resolved here is a name some repository agrees exists. A
second parse could disagree with the first, and a naming layer that disagrees
with the data layer about what the game contains is worse than no naming layer.
"""

from __future__ import annotations

from enum import StrEnum
from typing import TYPE_CHECKING, Any

if TYPE_CHECKING:
    from idleonwikibot.repos.version import Version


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

    #: Keyed by an NPC's own id -- ``Dog_Bone``. Resolved by `DisplayNameRepo`
    #: only: `ShippedNames` is the two tables the game ships names in, and the
    #: dialogue files are not one of them.
    NPC = "npc"


class ShippedNames:
    """Internal id to shipped display name, in each namespace separately.

    Built once per version and cached on it, the same way :class:`Loader` is, so
    the fifteen repositories that opt in share one copy rather than each holding
    a snapshot of 2,867 names -- 2,458 items and 409 monsters, on 1.20a.
    """

    def __init__(self, version: Version) -> None:
        # Imported here rather than at module scope: both of these import the
        # repository base class, which is what reaches for this module.
        from idleonwikibot.repos.base import Loader
        from idleonwikibot.repos.enemy.monster_repo import MonsterRepo
        from idleonwikibot.repos.item.item_detail_repo import ItemDetailRepo

        loader = Loader.for_version(version)
        self._by_source: dict[NameSource, dict[str, str]] = {
            NameSource.ITEM: {
                key: detail.display_name
                for key, detail in self._source(loader, version, ItemDetailRepo)
            },
            NameSource.MONSTER: {
                key: monster.name
                for key, monster in self._source(loader, version, MonsterRepo)
            },
        }

    @staticmethod
    def _source(loader: Any, version: Version, repo_cls: Any) -> list[tuple[str, Any]]:
        """One namespace's rows, or nothing if this version does not ship it.

        A build with no ``scripts.ItemDefinitions`` names no items, and that is
        not a fault in whatever repository happened to ask. It is the rule
        :meth:`Repository.sections_present` already states for content a patch
        added later, applied one level along: the absence belongs to the version,
        not to the caller, so it must not make an unrelated repository fail to
        build.

        Deliberately *not* routed through ``version.problem()``. That is for a
        bad value and it raises under ``strict``, which would make a whole
        namespace missing fatal -- and its own docstring says a missing section
        is structural and does not come through it. What a missing table means
        here is that every id resolves to ``None``, which is exactly true, and
        the generated report is where the size of that shows up.
        """
        if not repo_cls(version).sections_present():
            return []
        return list(loader.get(repo_cls).items())

    @classmethod
    def for_version(cls, version: Version) -> ShippedNames:
        """Reuse one table per version."""
        existing = getattr(version, "_shipped_names", None)
        if isinstance(existing, cls):
            return existing
        names = cls(version)
        version._shipped_names = names  # type: ignore[attr-defined]
        return names

    def get(self, source: NameSource, key: str) -> str | None:
        """The shipped name for one id, or ``None`` if the game ships none.

        ``None`` rather than the id, or the empty string: a row the game never
        named is a fact worth seeing, and repeating the id back would hide it
        behind something that reads like an answer.
        """
        return self._by_source[source].get(key)

    def count(self, source: NameSource) -> int:
        """How many ids that namespace can name. For reports."""
        return len(self._by_source[source])
