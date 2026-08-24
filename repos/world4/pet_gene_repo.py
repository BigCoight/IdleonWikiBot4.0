"""Pet genes."""

from __future__ import annotations

from models.world4.pet_gene import PetGene
from repos.base import Repository


class PetGeneRepo(Repository[PetGene]):
    sections = ("PetGenes",)
    category = "Worlds/4"

    def build(self) -> None:
        for index, raw in enumerate(self.section()):
            try:
                gene = PetGene.from_row(raw)
            except ValueError as error:
                self.version.problem(f"PetGenes row {index}: {error}")
                continue
            self.add(gene.name, gene)
