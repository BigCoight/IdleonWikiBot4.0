"""The companions the Gem Shop sells."""

from __future__ import annotations

from idleonwikibot.models.account.pets.companion_bundle import CompanionBundle
from idleonwikibot.repos._core.base import Repository
from idleonwikibot.repos._core.places import Place


class CompanionBundleRepo(Repository[CompanionBundle]):
    """`PetIDtoBundle`, keyed by the row of `CompanionDB` it names.

    Nineteen companions of the game's 175, and the only place the game says how
    a companion outside the pulled pools is come by. The rest are in a list
    `CompanionSetsInfo` draws as its own section, and the game gives those no
    source at all in any shipped table.
    """

    sections = ("PetIDtoBundle",)
    place = Place("Pets")

    def build(self) -> None:
        # A build from before this screen existed ships neither section, and a
        # companion with no way to be come by is the truthful answer for it.
        if not self.sections_present():
            return
        for member, bundle in self.section().items():
            self.add(
                str(member),
                CompanionBundle(member=int(member), bundle=str(bundle)),
            )
