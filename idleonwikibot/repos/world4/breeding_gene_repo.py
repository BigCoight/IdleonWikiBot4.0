"""Pet genes."""

from __future__ import annotations

from idleonwikibot.models.world4.breeding_gene import BreedingGene
from idleonwikibot.repos.base import Repository


class BreedingGeneRepo(Repository[BreedingGene]):
    sections = ("PetGenes",)
    category = "Worlds/4"

    def build(self) -> None:
        for index, raw in enumerate(self.section()):
            try:
                gene = BreedingGene.from_row(raw)
            except ValueError as error:
                self.version.problem(f"PetGenes row {index}: {error}")
                continue
            self.add(gene.name, gene)
