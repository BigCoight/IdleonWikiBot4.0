"""Which pool or list each companion is come by."""

from __future__ import annotations

from idleonwikibot.models._core.plain_values import Texts
from idleonwikibot.models.account.pets.companion_pool import BANDS, CompanionPool
from idleonwikibot.repos._core.base import Repository
from idleonwikibot.repos._core.declared_sections import Section
from idleonwikibot.repos._core.overrides import load
from idleonwikibot.repos._core.places import Place

#: What separates one pulled pool from the next inside the single string the
#: game writes them all into.
POOL = "|"

#: How many numbers a pulled pool is written as: its first row, its last row,
#: five rarity cut points, and how many rows it holds.
WIDTH = 2 + BANDS + 1


class CompanionPoolRepo(Repository[CompanionPool]):
    """`CompanionSetsInfo`, which nothing read until it was decoded.

    The section holds three groups and two of them carry data. The first is one
    string of pulled pools separated by ``|``, each of eight numbers: first row,
    last row, five rarity cut points, and the count. The second is a list of
    strings, each a run of companion ids that the game draws as a section of its
    own.

    **The count is checked rather than trusted.** It is the eighth number and it
    should equal the run's own length; a pool where the two disagree is recorded
    as a problem, because the game draws the count and walks the range, so a
    mismatch is a row drawn from nothing or a row never drawn.

    The third group is empty in every build seen so far and is read anyway: a
    group that gains entries should appear rather than be skipped.
    """

    groups = Section(Texts, "CompanionSetsInfo", optional=True)
    place = Place("Pets")

    def build(self) -> None:
        declared = load("companion_groups").get("group", [])
        named = {int(one["order"]): str(one["name"]) for one in declared}
        # Absent means the shared threshold table prices it, which is every
        # banner but Legacy.
        weighted = {int(one["order"]) for one in declared if one.get("weighted", False)}
        # A build from before this screen existed ships neither section, and a
        # companion with no way to be come by is the truthful answer for it.
        groups = {at: one.values for at, one in self.groups.items()}
        order = 0
        pulled = groups.get(0, [])
        for run in pulled[0].split(POOL) if pulled else []:
            numbers = [int(one) for one in run.split(",")]
            if len(numbers) != WIDTH:
                self.version.problem(
                    f"CompanionSetsInfo pool {order} has {len(numbers)} numbers, "
                    f"not the {WIDTH} a pulled pool is written as"
                )
                continue
            first, last, bands, count = numbers[0], numbers[1], numbers[2:-1], numbers[-1]
            members = list(range(first, last + 1))
            if len(members) != count:
                self.version.problem(
                    f"CompanionSetsInfo pool {order} spans {len(members)} rows "
                    f"and says it holds {count}"
                )
            self.add(
                str(order),
                CompanionPool(
                    order=order,
                    name=named.get(order, ""),
                    weighted=order in weighted,
                    members=members,
                    bands=bands,
                ),
            )
            order += 1

        for run in groups.get(1, []):
            members = [int(one) for one in run.split(",") if one != ""]
            self.add(
                str(order),
                CompanionPool(order=order, name=named.get(order, ""), members=members),
            )
            order += 1

    def of(self, member: int) -> CompanionPool | None:
        """The pool or list holding this row of `CompanionDB`, if any holds it.

        Returns:
            None for a companion in no group at all. That is an ordinary
            answer: the game defines rows it has not given a way to come by.
        """
        for _key, pool in self.items():
            if member in pool.members:
                return pool
        return None
