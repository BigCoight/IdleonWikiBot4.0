"""AtomCollider."""

from __future__ import annotations

from idleonwikibot.models.world_3.atom_collider.atom_collider import AtomCollider
from idleonwikibot.repos._core.base import Repository
from idleonwikibot.repos._core.places import Place


class AtomColliderRepo(Repository[AtomCollider]):
    sections = ("AtomInfo",)
    place = Place("Atom Collider")

    def build(self) -> None:
        for index, raw in enumerate(self.section()):
            try:
                row = AtomCollider.from_row(raw)
            except ValueError as error:
                self.version.problem(f"AtomInfo row {index}: {error}")
                continue
            self.add(str(row.name), row)
