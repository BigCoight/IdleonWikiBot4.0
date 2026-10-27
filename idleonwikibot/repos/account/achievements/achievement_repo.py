"""Achievements."""

from __future__ import annotations

from idleonwikibot.models.account.achievements.achievement import Achievement
from idleonwikibot.overrides.constants.account.achievements import PER_WORLD
from idleonwikibot.repos._core.base import Repository
from idleonwikibot.repos._core.places import Place, world_names

#: Achievements come in fixed blocks, one per world, in world order.


class AchievementRepo(Repository[Achievement]):
    """`RegAchieves`, keyed by name, with the three tables keyed by achievement.

    `AchSteam2Reg[n]` is the achievement behind Steam achievement `n`;
    `AchBallzBonuses` pairs an achievement with the arcade balls completing it
    adds (`AchieveStatus(pair[0])` adds `pair[1]`); `AchieveOrderingz[w]` lists
    world `w`'s achievements, by their position within the world, in the order
    the screen draws them. Each is joined onto the achievement it names.
    `SteamAchievementRepo` keeps its own rows from `AchSteam2Reg`.
    """

    sections = ("RegAchieves", "AchSteam2Reg", "AchBallzBonuses", "AchieveOrderingz")
    columns_from = "RegAchieves"
    place = Place("Achievements")

    def build(self) -> None:
        worlds = list(world_names())
        rows = self.section("RegAchieves")
        steam = self._steam()
        balls = self._balls()
        order = self._order()

        expected = len(worlds) * PER_WORLD
        if len(rows) > expected:
            self.version.problem(
                f"RegAchieves has {len(rows)} rows, more than the "
                f"{len(worlds)} known worlds account for ({expected}). A world "
                f"may need adding to overrides/layout/places.toml."
            )

        for index, row in enumerate(rows):
            block = index // PER_WORLD
            if block >= len(worlds):
                continue
            try:
                achievement = Achievement(
                    index=index,
                    name=row[0],
                    quantity=row[1],
                    description=row[2],
                    rewards=row[3],
                    world=worlds[block],
                    steam_index=steam.get(index),
                    arcade_ball_bonus=balls.get(index),
                    display_order=order.get(index),
                )
            except (ValueError, IndexError) as error:
                self.version.problem(f"RegAchieves row {index}: {error}")
                continue
            self.add(achievement.name, achievement)

    def _steam(self) -> dict[int, int]:
        """Achievement index to its Steam number.

        An achievement named by more than one Steam number gets none: the table
        pads its unregistered Steam slots with 0 -- 71 of 130 on 1.22 -- and a
        value the padding shares cannot be told from it.
        """
        found: dict[int, list[int]] = {}
        for number, raw in enumerate(self.section("AchSteam2Reg")):
            try:
                found.setdefault(int(str(raw)), []).append(number)
            except ValueError:
                self.version.problem(f"AchSteam2Reg[{number}] is {raw!r}, not an index")
        return {index: numbers[0] for index, numbers in found.items() if len(numbers) == 1}

    def _balls(self) -> dict[int, float]:
        """Achievement index to the arcade balls it adds."""
        found: dict[int, float] = {}
        for spot, pair in enumerate(self.section("AchBallzBonuses")):
            try:
                found[int(str(pair[0]))] = float(str(pair[1]))
            except (IndexError, TypeError, ValueError):
                self.version.problem(f"AchBallzBonuses[{spot}] is {pair!r}, not a pair")
        return found

    def _order(self) -> dict[int, int]:
        """Achievement index to its place on its world's tab."""
        found: dict[int, int] = {}
        for world, listed in enumerate(self.section("AchieveOrderingz")):
            for place, raw in enumerate(listed):
                try:
                    index = world * PER_WORLD + int(str(raw))
                except ValueError:
                    self.version.problem(
                        f"AchieveOrderingz[{world}][{place}] is {raw!r}, not a position"
                    )
                    continue
                found.setdefault(index, place)
        return found
