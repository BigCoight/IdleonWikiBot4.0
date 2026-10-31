"""AtomCollider."""

from __future__ import annotations

from idleonwikibot.models.world_3.atom_collider.atom_collider import AtomCollider
from idleonwikibot.repos._core.base import Repository
from idleonwikibot.repos._core.places import Place
from idleonwikibot.repos._core.section import Section


class AtomColliderRepo(Repository[AtomCollider]):
    rows = Section(AtomCollider, "AtomInfo")
    place = Place("Atom Collider")
    row_key = "name"
