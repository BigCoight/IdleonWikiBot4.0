"""The post office boxes."""

from __future__ import annotations

from typing import Any

from idleonwikibot.models.world2.post_office import (
    PostOffice,
    PostOfficeExtra,
    PostOfficePart,
)
from idleonwikibot.repos.base import Repository
from idleonwikibot.repos.overrides import load

#: Each box's group holds its orders first, then its rewards.
ORDERS, REWARDS = range(2)

#: An order or reward line. The one row per box that is wider than this is not a
#: line at all -- see `PostOfficeExtra`.
PART_WIDTH = 3


class PostOfficeRepo(Repository[PostOffice]):
    r"""`PostOfficePossibleOrders`, keyed by the box's name.

    A part keeps the item's internal name and nothing else: `ItemDetailRepo`
    already resolves display names, and a second copy of a name is a second copy
    to drift.

    Six boxes, each a pair of lists. 3.0 reached this by splitting the section's
    *text* on `],?],?],\[\[\[` and then on `,?],?],\[\[`, and dropped any
    row that was not three wide with the comment "Lava needs to fix this". The
    extractor hands the same data over already nested, so the shape is read
    rather than guessed: the one wider row in each rewards group is kept on the
    box instead of being thrown away.
    """

    sections = ("PostOfficePossibleOrders",)
    category = "Worlds/2"

    def build(self) -> None:
        groups = self.section()
        names = [str(name) for name in load("post_offices")["names"]]

        if len(names) != len(groups):
            self.version.problem(
                f"PostOfficePossibleOrders holds {len(groups)} box(es) but "
                f"overrides/post_offices.toml names {len(names)}"
            )

        for index, group in enumerate(groups):
            if index >= len(names):
                continue
            orders, _ = self._parts(names[index], "orders", group[ORDERS])
            rewards, wide = self._parts(names[index], "rewards", group[REWARDS])
            self.add(
                names[index],
                PostOffice(
                    index=index,
                    name=names[index],
                    orders=orders,
                    rewards=rewards,
                    extra=wide,
                ),
            )

    def _parts(
        self, box: str, which: str, rows: Any
    ) -> tuple[list[PostOfficePart], PostOfficeExtra | None]:
        """Split a group into its three-wide lines and the one that is not.

        Returns:
            The lines, and the single wider row if the group has one. 3.0 discarded anything that was not three wide; measured on
            1.20a that is exactly one five-wide row per rewards group, and losing
            six real rows to a shape nobody had looked at is the silent kind of
            loss decision 6 exists to prevent.
        """
        parts: list[PostOfficePart] = []
        wide: PostOfficeExtra | None = None
        for position, row in enumerate(rows):
            if len(row) != PART_WIDTH:
                if wide is not None:
                    self.version.problem(
                        f"PostOffice {box!r} {which} has more than one row that "
                        f"is not {PART_WIDTH} wide; keeping the first"
                    )
                    continue
                try:
                    wide = PostOfficeExtra.from_row(row)
                except ValueError as error:
                    self.version.problem(
                        f"PostOffice {box!r} {which} wide row: {error}"
                    )
                continue
            try:
                part = PostOfficePart.from_row(row)
            except ValueError as error:
                self.version.problem(f"PostOffice {box!r} {which} {position}: {error}")
                continue
            parts.append(part)
        return parts, wide
