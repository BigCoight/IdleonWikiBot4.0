"""Pet genes."""

from __future__ import annotations

from idleonwikibot.models.world_4.breeding.breeding_gene import BreedingGene
from idleonwikibot.repos._core.base import Repository
from idleonwikibot.repos._core.places import Place


class BreedingGeneRepo(Repository[BreedingGene]):
    sections = ("PetGenes",)
    place = Place("Breeding")

    def build(self) -> None:
        for index, raw in enumerate(self.section()):
            try:
                gene = BreedingGene.from_row(raw)
            except ValueError as error:
                self.version.problem(f"PetGenes row {index}: {error}")
                continue
            self.add(gene.name, gene)
