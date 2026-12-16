"""The waves of Worship's tower-defence trials."""

from __future__ import annotations

from idleonwikibot.models.world_3.worship.worship_wave import WorshipWave
from idleonwikibot.repos._core.base import Repository
from idleonwikibot.repos._core.places import Place
from idleonwikibot.repos._core.section import Section


class WorshipWaveRepo(Repository[WorshipWave]):
    """`WorshipInfo`, one row per wave, keyed `trial:wave`.

    The section is a list of trials, each a list of waves. The key carries both
    indices because a wave number alone repeats in every trial.
    """

    trials = Section(WorshipWave, "WorshipInfo", position="wave", group="trial", grouped=True)
    place = Place("Worship", plumbing=True)

    def build(self) -> None:
        for trial in self.trials:
            for wave, entry in trial.rows.items():
                self.add(f"{trial.position}:{wave}", entry)

