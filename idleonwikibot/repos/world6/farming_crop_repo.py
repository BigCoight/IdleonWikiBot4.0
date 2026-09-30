"""Farming crops, from the seeds and the game's code."""

from __future__ import annotations

from idleonwikibot.models.world6.farming_crop import FarmingCrop
from idleonwikibot.models.world6.farming_seed import FarmingSeed
from idleonwikibot.repos.base import Repository
from idleonwikibot.repos.code_facts import FACTS, code_fact

#: What the record is filed under inside the section.
FACT = "crop_rules"


class FarmingCropRepo(Repository[FarmingCrop]):
    """Every crop, keyed by its id, from ``SeedInfo`` and the ``crop_rules`` code fact.

    A seed grows the crops from its first id to its last. For each, the fact
    says how the game computes its chance to evolve, its growing time and its
    EXP (see :mod:`core.extract.crop_rules`); **the base chance is one value for
    every seed**, read where the fact says the game reads it
    (``SeedInfo[0][5]`` on 1.22), not the seed's own column 5.

    A build extracted before the fact existed holds nothing here.
    """

    sections = ("SeedInfo", FACTS)
    columns_from = "SeedInfo"
    category = "Worlds/6"

    def build(self) -> None:
        rules = code_fact(self, FACT)
        if rules is None:
            return
        raw = self.section("SeedInfo")
        base = rules["base"]
        chance = float(raw[base["seed"]][base["column"]])
        for index, row in enumerate(raw):
            try:
                seed = FarmingSeed.from_row(row)
            except ValueError as error:
                self.version.problem(f"SeedInfo row {index}: {error}")
                continue
            decay = float(row[rules["decay_column"]])
            number = int(seed.seed_id)
            first, last = int(seed.crop_id_min), int(seed.crop_id_max)
            seconds = (
                rules["medal_seconds"] if number == rules["medal_seed"]
                else rules["seconds"] * rules["growth"] ** number
            )
            exp = rules["exp"]
            for crop in range(first, last + 1):
                place = crop - first
                self.add(str(crop), FarmingCrop(
                    crop_id=crop, seed=str(seed.name), seed_id=number, place=place,
                    last=crop == last,
                    evolve_chance=0 if crop == last else chance * decay**place,
                    grow_seconds=seconds,
                    base_exp=exp["base"] + exp["scale"] * number * exp["seed"] ** number
                    * exp["crop"] ** place,
                ))
