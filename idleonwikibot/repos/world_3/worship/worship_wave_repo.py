"""The waves of Worship's tower-defence trials."""

from __future__ import annotations

from idleonwikibot.models.world_3.worship.worship_wave import WorshipWave
from idleonwikibot.repos._core.base import Repository
from idleonwikibot.repos._core.places import Place


class WorshipWaveRepo(Repository[WorshipWave]):
    """`WorshipInfo`, one row per wave, keyed `trial:wave`.

    The section is a list of trials, each a list of waves. The key carries both
    indices because a wave number alone repeats in every trial.
    """

    sections = ("WorshipInfo",)
    place = Place("Worship")

    def build(self) -> None:
        for trial, waves in enumerate(self.section()):
            for wave, row in enumerate(waves):
                try:
                    entry = WorshipWave.from_row(row, trial=trial, wave=wave)
                except ValueError as error:
                    self.version.problem(f"WorshipInfo[{trial}][{wave}]: {error}")
                    continue
                self.add(f"{trial}:{wave}", entry)
