"""Where the game's code hands an item over, with no table saying so."""

from __future__ import annotations

from idleonwikibot.models._core.base import Model
from idleonwikibot.models._core.types import Numeric, ShippedName


class ItemCodeGrant(Model):
    """One call in the bundle that gives this item to a player.

    ``reference`` is what a reader follows the claim back to: the id of a
    purchasable bundle where the call sits inside one, and otherwise the script
    and handler it is compiled into --
    ``scripts.ActorEvents_510._customEvent_PachiStuff2``. It is deliberately the
    machine's own name for the route rather than a friendly one: a friendly name
    would be a second thing to keep right, and this one can be searched for in
    the bundle and found.
    """

    reference: str
    #: ``_customBlock_GiveItem`` puts the item in the inventory;
    #: ``_customBlock_DropSomething`` drops it on the ground.
    call: str
    #: The purchasable bundle the call sits in, where it sits in one.
    bundle: str = ""
    #: How many the call gives. Absent where the argument is computed, and
    #: absent for the items whose second argument the game packs a code into.
    quantity: Numeric | None = None
    #: True where the call names a family rather than this item -- ``"Bone" +
    #: <tier>`` reaches four items and says which only when the game runs. The
    #: route is real; **which member of the family it gives is not decided here**,
    #: and a reader showing this to a player should say so.
    runtime: bool = False

    class Meta:
        match_on = "reference"
        #: The Stencyl handler this grant is compiled into, and the block that does
        #: the giving. A symbol is not a name: a reader told
        #: `scripts.ActorEvents_1._event_KILL` has been handed the compiler's output.
        #: Both stay in the export, which is the record a claim is checked against.
        hide = ("reference", "call")

    def render(self) -> str:
        return f"{self.reference} ({self.call})"


class ItemCodeGrants(Model):
    """Every place in the code that hands one item over."""

    item: str
    display_name: ShippedName = None
    grants: list[ItemCodeGrant] = []

    class Meta:
        match_on = "item"

    def render(self) -> str:
        return f"{self.item}: {len(self.grants)} grants"
