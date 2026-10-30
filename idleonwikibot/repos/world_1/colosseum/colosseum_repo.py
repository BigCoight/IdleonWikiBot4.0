"""The colosseums."""

from __future__ import annotations

from idleonwikibot.models._core.group import Group
from idleonwikibot.models._core.plain_values import Figures, TextRows
from idleonwikibot.models.world_1.colosseum.colosseum import Colosseum, ColosseumEnemy
from idleonwikibot.repos._core.base import Repository
from idleonwikibot.repos._core.declared_sections import GroupedSection, Section
from idleonwikibot.repos._core.overrides import load
from idleonwikibot.repos._core.places import Place


class ColosseumRepo(Repository[Colosseum]):
    """`ColosseumInfo` and `ColosseumWaves`, keyed by the colosseum's name.

    The two sections are joined by position and neither names a colosseum, so
    the names come from `overrides/tables/colosseums.toml`. Only the six real ones are
    written down -- no trailing `NYI` entries for slots the game does not ship --
    and a count that stops matching is reported.
    """

    info = Section(Figures, "ColosseumInfo")
    waves = GroupedSection(TextRows, "ColosseumWaves")
    columns_from = "ColosseumInfo"
    place = Place("Colosseum")

    def build(self) -> None:
        info = self.info
        waves = self.waves
        names = [str(name) for name in load("colosseums")["names"]]

        if not len(info) == len(waves) == len(names):
            self.version.problem(
                f"The colosseums do not line up: ColosseumInfo has {len(info)} "
                f"row(s), ColosseumWaves {len(waves)}, and "
                f"overrides/tables/colosseums.toml names {len(names)}"
            )

        for index, name in enumerate(names):
            if index not in info:
                continue
            try:
                arena = Colosseum.from_row(
                    info[index].values,
                    name=name,
                    waves=self._waves(name, waves[index] if index < len(waves) else None),
                )
            except ValueError as error:
                self.version.problem(f"ColosseumInfo row {index}: {error}")
                continue
            self.add(name, arena)

    def _waves(self, name: str, groups: Group[TextRows] | None) -> list[list[ColosseumEnemy]]:
        """Each wave's monsters, kept nested because a wave is a position."""
        built = []
        for number, wave in (groups.rows if groups is not None else {}).items():
            enemies = []
            for entry in wave.values:
                try:
                    enemies.append(ColosseumEnemy.from_row(entry))
                except ValueError as error:
                    self.version.problem(
                        f"ColosseumWaves[{name}] wave {number}: {error}"
                    )
            built.append(enemies)
        return built
