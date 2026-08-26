"""The task shops."""

from __future__ import annotations

from idleonwikibot.models.misc.task_shop_entry import TaskShopEntry
from idleonwikibot.repos.base import Repository


class TaskShopDescRepo(Repository[TaskShopEntry]):
    """`TaskShopDesc`, six shops of eight lines each.

    Keyed by shop and position rather than by column 10, which looks like an id
    and is not: measured on 1.20a its 48 values hold only 42 distinct ones --
    `Blank` six times and `TalentBook1` twice -- because it is what the purchase
    *gives*, not what the purchase is.

    3.0 keyed by the group index alone and passed the whole group of eight rows
    to a twelve-field model, so five of every six rows never reached the export.
    """

    sections = ("TaskShopDesc",)
    category = "Misc"

    def build(self) -> None:
        for shop, rows in enumerate(self.section()):
            for position, row in enumerate(rows):
                try:
                    entry = TaskShopEntry.from_row(row, shop=shop)
                except ValueError as error:
                    self.version.problem(
                        f"TaskShopDesc[{shop}] row {position}: {error}"
                    )
                    continue
                self.add(f"{shop}:{position}", entry)

    def is_placeholder(self, key: str, value: TaskShopEntry) -> bool:
        """Rows the game has not written yet.

        Five of the 48 read `IDK_YET` / `Descline2` / `cost` / `Blank` -- the
        developer's own placeholder words, not a bonus anybody can buy. Kept in
        the ordered view because the shop indexes its lines by position, and out
        of the keyed one because they describe nothing (decision 9).
        """
        return str(value.description_1) == "IDK YET"
