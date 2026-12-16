"""The Pet Mart's evolving bundles, in the order the server offers them."""

from __future__ import annotations

from idleonwikibot.core.text import nth
from idleonwikibot.models.account.gem_shop.pet_mart_bundle import PetMartBundle
from idleonwikibot.repos._core.base import Repository
from idleonwikibot.repos._core.places import Place
from idleonwikibot.repos.account.gem_shop.gem_shop_evolving_bundle_repo import (
    GemShopEvolvingBundleRepo,
)
from idleonwikibot.repos.account.pets.companion_repo import CompanionRepo
from idleonwikibot.repos.plumbing.server.server_var_repo import ServerVarRepo

#: The server variable listing the bundles the panel offers, by row of `EvolvingBundles`, in the order
#: it offers them.
BUNDLE_ORDER = "GemEvoOrder"


def order(value: object) -> list[int]:
    """The rows a server list (``"3,0,7"``) names, in its order."""
    return [int(part) for part in str(value).split(",") if part and not part.isspace()]


class PetMartBundleRepo(Repository[PetMartBundle]):
    """Each evolving bundle whose pet the game has released (`CompanionRepo`'s row at the bundle's
    companion), keyed by its row of
    `EvolvingBundles`: the bundles the server's ``GemEvoOrder`` offers first, in its order, then the rest
    in the table's."""

    place = Place("Pet Mart")

    bundles: GemShopEvolvingBundleRepo
    companions: CompanionRepo
    server: ServerVarRepo

    def build(self) -> None:
        held = self.server.get(BUNDLE_ORDER)
        offered = order(held.value) if held is not None else []
        pets = self.companions.as_list
        rows: list[tuple[int, PetMartBundle]] = []
        for position, bundle in enumerate(self.bundles.as_list):
            pet = nth(pets, bundle.companion)
            if pet is not None and not pet.released:
                continue
            rows.append((position, PetMartBundle.from_record(
                bundle, crystals=bundle.pet_crystals, pet=pet.shown_name if pet is not None else "",
                offered=offered.index(position) + 1 if position in offered else None)))
        for position, row in sorted(rows, key=offer_order):
            self.add(str(position), row)


def offer_order(row: tuple[int, PetMartBundle]) -> tuple[bool, int]:
    """Offered bundles first, in the server's order."""
    return row[1].offered is None, row[1].offered or 0
