"""The post office boxes."""

from __future__ import annotations

from idleonwikibot.models._core.plain_values import TextRows
from idleonwikibot.models.world_2.post_office.post_office_order import (
    PostOfficeExtra,
    PostOfficeOrder,
    PostOfficePart,
)
from idleonwikibot.overrides.constants import section_column
from idleonwikibot.overrides.constants.world_2.post_office import PART_WIDTH
from idleonwikibot.repos._core.base import Repository
from idleonwikibot.repos._core.declared_sections import GroupedSection
from idleonwikibot.repos._core.overrides import load
from idleonwikibot.repos._core.places import Place

#: Each box's group holds its orders first, then its rewards.
ORDERS = section_column(0)
REWARDS = section_column(1)

#: An order or reward line. The one row per box that is wider than this is not a
#: line at all -- see `PostOfficeExtra`.


class PostOfficeOrderRepo(Repository[PostOfficeOrder]):
    r"""`PostOfficePossibleOrders`, keyed by the box's name.

    A part keeps the item's internal name and nothing else: `ItemDetailRepo`
    already resolves display names, and a second copy of a name is a second copy
    to drift.

    Six boxes, each a pair of lists. The extractor hands them over already
    nested, so the shape is read rather than guessed -- and the one wider row in
    each rewards group is kept on the box instead of being thrown away as a row
    that is not three wide.
    """

    boxes = GroupedSection(TextRows, "PostOfficePossibleOrders")
    place = Place("Post Office", plumbing=True)

    def build(self) -> None:
        groups = self.boxes
        names = [str(name) for name in load("post_offices")["names"]]

        if len(names) != len(groups):
            self.version.problem(
                f"PostOfficePossibleOrders holds {len(groups)} box(es) but "
                f"overrides/tables/post_offices.toml names {len(names)}"
            )

        for group in groups:
            index = group.position
            if index >= len(names):
                continue
            orders, _ = self._parts(names[index], "orders", group.rows[ORDERS].values)
            rewards, wide = self._parts(names[index], "rewards", group.rows[REWARDS].values)
            self.add(
                names[index],
                PostOfficeOrder(
                    index=index,
                    name=names[index],
                    orders=orders,
                    rewards=rewards,
                    extra=wide,
                ),
            )

    def _parts(
        self, box: str, which: str, rows: list[list[str]]
    ) -> tuple[list[PostOfficePart], PostOfficeExtra | None]:
        """Split a group into its three-wide lines and the one that is not.

        Returns:
            The lines, and the single wider row if the group has one.
            Discarding anything that is not three wide loses one five-wide row
            per rewards group, measured on 1.20a -- six real rows lost to a
            shape nobody has looked at, and lost silently.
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
