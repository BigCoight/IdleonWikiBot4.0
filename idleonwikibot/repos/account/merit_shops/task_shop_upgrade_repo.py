"""The task shops."""

from __future__ import annotations

from idleonwikibot.facts.account.merit_shops.merit_recipe_unlocks import (
    MERIT_RECIPE_UNLOCKS,
)
from idleonwikibot.models.account.merit_shops.task_shop_entry import TaskShopEntry
from idleonwikibot.repos._core.base import Repository
from idleonwikibot.repos._core.places import Place
from idleonwikibot.repos.plumbing.game_lists.rando_list_repo import listed
from idleonwikibot.repos.world_1.anvil.anvil_recipe_repo import AnvilRecipeRepo

#: The respawn merits, by shop and position, and the `RANDOlist` entry naming
#: the monsters each covers. `MonsterRespawnTimeReset` divides those monsters'
#: `RespawnTime` by one plus `TaskShopDesc[shop][1][11]` times the merit level.
RESPAWN_MONSTERS = {
    (0, 1): "monsters_in_grasslands",
    (1, 1): "monsters_in_desert",
    (2, 1): "monsters_in_snow",
}


class TaskShopUpgradeRepo(Repository[TaskShopEntry]):
    """`TaskShopDesc`, six shops of eight lines each.

    Keyed by shop and position rather than by column 10, which looks like an id
    and is not: measured on 1.20a its 48 values hold only 42 distinct ones --
    `Blank` six times and `TalentBook1` twice -- because it is what the purchase
    *gives*, not what the purchase is.

    **Keyed by the row, not by the group.** Keying by the group index alone and
    passing all eight of its rows to a twelve-field model loses five of every
    six.
    """

    sections = ("TaskShopDesc",)
    place = Place("Merit Shops")
    facts_optional = True
    anvil: AnvilRecipeRepo | None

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
                listing = RESPAWN_MONSTERS.get((shop, position))
                if listing is not None:
                    entry = entry.model_copy(update={"monsters": listed(self, listing)})
                recipes = self._recipes().get((shop, position))
                if recipes:
                    entry = entry.model_copy(update={"recipes": recipes})
                self.add(f"{shop}:{position}", entry)

    def _recipes(self) -> dict[tuple[int, int], list[str]]:
        """Each row's recipes, in purchase order, by the anvil's tab and place (both from 1 on a `Recipe`)."""
        cached: dict[tuple[int, int], list[str]] | None = getattr(self, "_recipe_cache", None)
        if cached is not None:
            return cached
        found = self.fact(MERIT_RECIPE_UNLOCKS)
        by_place = {} if self.anvil is None else {
            (int(one.tab), int(one.craft_number)): str(one.internal_name) for one in self.anvil.as_list}
        out: dict[tuple[int, int], list[str]] = {}
        for unlock in sorted([] if found is None else found.unlocks, key=lambda one: one["level"]):
            item = by_place.get((unlock["tab"] + 1, unlock["recipe"] + 1))
            if item is None:
                self.version.problem(f"TaskShopUpgradeRepo: anvil tab {unlock['tab']} has no recipe {unlock['recipe']}")
                continue
            out.setdefault((unlock["shop"], unlock["row"]), []).append(item)
        self._recipe_cache = out
        return out

    def is_placeholder(self, key: str, value: TaskShopEntry) -> bool:
        """Rows the game has not written yet.

        Five of the 48 read `IDK_YET` / `Descline2` / `cost` / `Blank` -- the
        developer's own placeholder words, not a bonus anybody can buy. Kept in
        the ordered view because the shop indexes its lines by position, and out
        of the keyed one because they describe nothing.
        """
        return str(value.description_1) == "IDK YET"
