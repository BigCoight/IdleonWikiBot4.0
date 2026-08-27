"""The colosseums."""

from __future__ import annotations

from idleonwikibot.models.misc.colosseum import Colosseum, ColosseumEnemy
from idleonwikibot.repos.base import Repository
from idleonwikibot.repos.overrides import load


class ColosseumRepo(Repository[Colosseum]):
    """`ColosseumInfo` and `ColosseumWaves`, keyed by the colosseum's name.

    The two sections are joined by position and neither names a colosseum, so
    the names come from `overrides/colosseums.toml`. 3.0 carried three trailing
    `NYI` entries in its name list for slots the game does not ship; only the
    six real ones are written down, and a count that stops matching is reported.
    """

    sections = ("ColosseumInfo", "ColosseumWaves")
    columns_from = "ColosseumInfo"
    category = "Misc"

    def build(self) -> None:
        info = self.section("ColosseumInfo")
        waves = self.section("ColosseumWaves")
        names = [str(name) for name in load("colosseums")["names"]]

        if not len(info) == len(waves) == len(names):
            self.version.problem(
                f"The colosseums do not line up: ColosseumInfo has {len(info)} "
                f"row(s), ColosseumWaves {len(waves)}, and "
                f"overrides/colosseums.toml names {len(names)}"
            )

        for index, name in enumerate(names):
            if index >= len(info):
                continue
            try:
                arena = Colosseum.from_row(
                    info[index],
                    name=name,
                    waves=self._waves(name, waves[index] if index < len(waves) else []),
                )
            except ValueError as error:
                self.version.problem(f"ColosseumInfo row {index}: {error}")
                continue
            self.add(name, arena)

    def _waves(self, name: str, groups: object) -> list[list[ColosseumEnemy]]:
        """Each wave's monsters, kept nested because a wave is a position."""
        built = []
        for number, wave in enumerate(groups if isinstance(groups, list) else []):
            enemies = []
            for entry in wave:
                try:
                    enemies.append(ColosseumEnemy.from_row(entry))
                except ValueError as error:
                    self.version.problem(
                        f"ColosseumWaves[{name}] wave {number}: {error}"
                    )
            built.append(enemies)
        return built
