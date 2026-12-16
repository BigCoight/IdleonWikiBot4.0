"""The companions the Gem Shop sells."""

from __future__ import annotations

from idleonwikibot.models._core.plain_values import TextsByKey, whole_of
from idleonwikibot.models.account.pets.companion_bundle import CompanionBundle
from idleonwikibot.repos._core.base import Repository
from idleonwikibot.repos._core.places import Place
from idleonwikibot.repos._core.section import Section


class CompanionBundleRepo(Repository[CompanionBundle]):
    """`PetIDtoBundle`, keyed by the row of `CompanionDB` it names.

    Nineteen companions of the game's 175, and the only place the game says how
    a companion outside the pulled pools is come by. The rest are in a list
    `CompanionSetsInfo` draws as its own section, and the game gives those no
    source at all in any shipped table.
    """

    # A build from before this screen existed ships neither section, and a companion with no way to be
    # come by is the truthful answer for it.
    bundles = Section(TextsByKey, "PetIDtoBundle", one=True, optional=True)
    place = Place("Pets", plumbing=True)

    def build(self) -> None:
        held = self.bundles
        if held is None:
            return
        for member, bundle in held.values.items():
            self.add(member, CompanionBundle(member=whole_of(member), bundle=bundle))
