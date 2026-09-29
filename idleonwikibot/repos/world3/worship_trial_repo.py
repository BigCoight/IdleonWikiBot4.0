"""Worship's tower-defence trials: each totem with its waves and its path."""

from __future__ import annotations

from typing import Any

from idleonwikibot.models.world3.worship_trial import WorshipTrial
from idleonwikibot.models.world3.worship_wave import WorshipWave
from idleonwikibot.repos.base import Repository
from idleonwikibot.repos.misc.rando_list_repo import RandoListRepo
from idleonwikibot.repos.world3.worship_totem_repo import WorshipTotemRepo
from idleonwikibot.repos.world3.worship_wave_repo import WorshipWaveRepo

#: The `RANDOlist` entry naming the totems, by its name in
#: `overrides/tables/randolist.toml`.
TOTEM_NAMES = "td_areas"

#: The two lists of a `WorshipNODESnETC` entry.
NODES, FLAGS = 0, 1


class WorshipTrialRepo(Repository[WorshipTrial]):
    """One row per trial, keyed by its index, beside the repositories it joins.

    `WorshipTotemRepo` and `WorshipWaveRepo` keep their own rows; this nests
    them per trial and adds what neither reads: the path from
    `WorshipNODESnETC` and the name from `RANDOlist`. A trial whose totem or
    path is missing is reported and left out rather than published half-built.
    """

    sections = ("WorshipNODESnETC",)
    category = "Worlds/3"

    totems: WorshipTotemRepo
    waves: WorshipWaveRepo
    rando: RandoListRepo

    def build(self) -> None:
        paths: list[Any] = self.section()
        totems = self.totems.as_list
        if len(paths) != len(totems):
            self.version.problem(
                f"WorshipNODESnETC holds {len(paths)} trials and WorshipBASEinfos "
                f"{len(totems)}; they are read at the same index"
            )
        names = self._names()
        by_trial: dict[int, list[WorshipWave]] = {}
        for wave in self.waves.as_list:
            by_trial.setdefault(int(wave.trial), []).append(wave)

        for index, (totem, path) in enumerate(zip(totems, paths, strict=False)):
            try:
                nodes, flags = path[NODES], path[FLAGS]
                trial = WorshipTrial(
                    index=index,
                    name=names[index] if index < len(names) else None,
                    totem=totem,
                    waves=by_trial.get(index, []),
                    path_nodes=[int(node) for node in nodes],
                    path_node_flags=[int(flag) for flag in flags],
                )
            except (IndexError, TypeError, ValueError) as error:
                self.version.problem(f"WorshipNODESnETC[{index}]: {error}")
                continue
            if len(trial.path_nodes) != len(trial.path_node_flags):
                self.version.problem(
                    f"WorshipNODESnETC[{index}] has {len(trial.path_nodes)} nodes "
                    f"and {len(trial.path_node_flags)} flags"
                )
            if not trial.waves:
                self.version.problem(f"WorshipInfo holds no waves for trial {index}")
            self.add(str(index), trial)

    def _names(self) -> list[str]:
        """The totems' names, or none where the build has no such entry."""
        entry = self.rando.get(TOTEM_NAMES)
        if entry is None:
            self.version.problem(
                f"RANDOlist has no entry named {TOTEM_NAMES!r}; the trials are unnamed"
            )
            return []
        return list(entry.elements)
