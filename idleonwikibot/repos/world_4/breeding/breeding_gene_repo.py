"""Pet genes."""

from __future__ import annotations

from idleonwikibot.models.world_4.breeding.breeding_gene import BreedingGene
from idleonwikibot.repos._core.base import Repository
from idleonwikibot.repos._core.declared_sections import Section
from idleonwikibot.repos._core.places import Place


class BreedingGeneRepo(Repository[BreedingGene]):
    rows = Section(BreedingGene, "PetGenes")
    place = Place("Breeding")

    def build(self) -> None:
        for gene in self.rows.values():
            self.add(gene.name, gene)
