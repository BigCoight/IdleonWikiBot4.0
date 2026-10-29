"""Items the bundle's code hands out, joined to the item list that names them.

The section this reads records what each call *says*. Turning that into items is
this repository's job, and the whole of the job is one question: what does
``"Bone" + <tier>`` mean?

**It means the Bone items, and only where the item list says the family is
whole.** The suffixes of ``Bone0`` to ``Bone3`` are a contiguous run, so the
family is exactly those four and the call reaches every one of them. Where the
run has a hole the numbered items are not the index the game is counting
through, and the whole prefix is refused rather than partly believed --
``EquipmentNametag`` skips 6, 38, 39 and 40, and the sixth exists only as
``EquipmentNametag6b``. A refused family is counted and reported rather than
filled in.

Where the expression states its own bounds those win, because the code is a
better witness than the item list about what the code can reach:
``Math.min(4, ...)`` after ``"TalentPoint"`` means four talent points and not the
six that exist.
"""

from __future__ import annotations

import re
from collections import defaultdict
from typing import Any

from idleonwikibot.models._core.plain_values import Record
from idleonwikibot.models.items.item_code_grant import ItemCodeGrant, ItemCodeGrants
from idleonwikibot.repos._core.base import Repository
from idleonwikibot.repos._core.declared_sections import Section
from idleonwikibot.repos._core.names import NameSource
from idleonwikibot.repos._core.places import Place
from idleonwikibot.repos.items.item_detail_repo import ItemDetailRepo

#: A family member: the prefix followed by nothing but digits. A suffix carrying
#: anything else belongs to a different family -- every `EquipmentNametag` also
#: has an `EquipmentNametagReplica`, and both start with the same eighteen
#: characters.
SUFFIX = re.compile(r"(\d+)$")


class ItemCodeGrantRepo(Repository[ItemCodeGrants]):
    """Every item the game's code hands over, keyed by internal name.

    The routes no table describes: the purchasable bundles, the pachinko
    machine, the event boxes, the dungeon's own drops. `ItemSourceRepo` reads this
    and is the only thing that should -- what is here is a route, not yet a
    source, and the two differ in whether anything has decided the route is real.

    **A call whose item is computed contributes nothing.** Three quarters of them
    name an item outright; the rest decide when the game runs, and the only ones
    recovered are families whose whole membership the item list settles.
    """

    grant_rows = Section(Record, "_grants")
    place = Place("Items")
    ts_keyed = True
    names_from = NameSource.ITEM

    details: ItemDetailRepo

    def build(self) -> None:
        if not self.version.has_section("_grants"):
            self.version.problem(
                "No _grants section, so nothing the game's code hands out is "
                "recorded -- the purchasable bundles, the pachinko machine and "
                "the event boxes all go missing. Re-extract this build."
            )
            return

        known = frozenset(self.details.by_key)
        found: dict[str, list[ItemCodeGrant]] = defaultdict(list)
        self._refused: set[str] = set()
        for held in self.grant_rows.values():
            row = held.values
            for item, runtime in self._items_of(row, known):
                found[item].append(_grant(row, runtime))

        for item in sorted(found):
            self.add(item, ItemCodeGrants(item=item, grants=found[item]))

        if self._refused:
            self.version.problem(
                f"{len(self._refused)} item famil(ies) named by a code grant are "
                f"not a contiguous run in the item list, so nothing was sourced "
                f"from them: {', '.join(sorted(self._refused))}"
            )

    def _items_of(self, row: dict[str, Any], known: frozenset[str]) -> list[tuple[str, bool]]:
        """The items one call reaches, and whether the game picks between them."""
        item = str(row.get("item") or "")
        if item:
            return [(item, False)] if item in known else []
        prefix = str(row.get("prefix") or "")
        if not prefix:
            return []
        family = self._family(prefix, known)
        if family is None:
            self._refused.add(prefix)
            return []
        low, high = row.get("low"), row.get("high")
        return [
            (name, True)
            for suffix, name in family
            if (low is None or suffix >= int(low)) and (high is None or suffix <= int(high))
        ]

    @staticmethod
    def _family(prefix: str, known: frozenset[str]) -> list[tuple[int, str]] | None:
        """The numbered members of a family, or ``None`` where it has a hole.

        A hole means the numbers are not the family's index -- the game is
        counting something the item list spells differently -- so the safe answer
        is no items at all rather than the ones that happen to exist.
        """
        members: list[tuple[int, str]] = []
        for name in known:
            if not name.startswith(prefix):
                continue
            match = SUFFIX.fullmatch(name[len(prefix) :])
            if match is not None:
                members.append((int(match.group(1)), name))
        if not members:
            return None
        members.sort()
        first = members[0][0]
        if [suffix for suffix, _ in members] != list(range(first, first + len(members))):
            return None
        return members


def _grant(row: dict[str, Any], runtime: bool) -> ItemCodeGrant:
    bundle = str(row.get("bundle") or "")
    module = str(row.get("module") or "")
    route = str(row.get("route") or "")
    return ItemCodeGrant(
        reference=bundle or f"{module}.{route}".strip("."),
        call=str(row.get("call") or ""),
        bundle=bundle,
        quantity=row.get("quantity"),
        runtime=runtime,
    )
