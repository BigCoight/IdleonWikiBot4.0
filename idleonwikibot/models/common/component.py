"""A quantity of something, as used in recipes and upgrade costs."""

from __future__ import annotations

from typing import Any

from idleonwikibot.models.base import Model
from idleonwikibot.models.enums.component_kind import ComponentKind
from idleonwikibot.models.types import Count

#: Components the game refers to by a name that says nothing on its own. Taken
#: from the game's own `_customBlock_removeitems`, via 3.0's ComponentFactory.
HARDCODED: dict[str, tuple[ComponentKind, str]] = {
    "W6item0": (ComponentKind.Jade, ""),
    "W6item1": (ComponentKind.Crop, "4"),
    "W6item2": (ComponentKind.Crop, "30"),
    "W6item3": (ComponentKind.Crop, "46"),
    "W6item4": (ComponentKind.Crop, "72"),
    "W6item5": (ComponentKind.Crop, "99"),
    "W6item6": (ComponentKind.Summon, "0"),
    "W6item7": (ComponentKind.Summon, "1"),
    "W6item8": (ComponentKind.Summon, "2"),
    "W6item9": (ComponentKind.Summon, "3"),
    "W6item10": (ComponentKind.Summon, "4"),
}

#: Name prefixes that mean "index into this table" rather than "item".
PREFIXES: tuple[tuple[str, ComponentKind], ...] = (
    ("Liquid", ComponentKind.Liquid),
    ("Spice", ComponentKind.Spice),
    ("Meal", ComponentKind.Meal),
    ("SailTr", ComponentKind.SailTreasure),
)


class Component(Model):
    """One ingredient: a reference to something, and how many of it.

    This is the model the ``leaf`` and ``match_on`` settings were designed for.
    ``leaf`` keeps a change reading as one line -- `5x Copper Ore` -- rather than
    an ``{item, quantity}`` tree; ``match_on`` matches components between versions
    by reference rather than by position, so inserting one at the front does not
    report every later slot as changed.

    3.0 modelled each kind as its own class -- seven near-identical models that
    differed only in what their id pointed at. One model with a ``kind`` says the
    same thing, and gives the site a real enum instead of seven interfaces.
    """

    item: str
    quantity: Count
    kind: ComponentKind = ComponentKind.Item

    class Meta:
        leaf = True
        match_on = "item"

    def render(self) -> str:
        reference = self.item if self.kind is ComponentKind.Item else (
            self.kind.value if not self.item else f"{self.kind.value} {self.item}"
        )
        return reference if self.quantity < 0 else f"{self.quantity}x {reference}"


def component_for(part: str, quantity: Any) -> Component:
    """Build a component from the game's name for it.

    Args:
        part: The name as the game writes it, e.g. ``Copper``, ``Liquid3``.
        quantity: How many, as the game writes it -- usually a string, since it
            comes straight out of a row.
    """
    if part in HARDCODED:
        kind, reference = HARDCODED[part]
        return Component.model_validate(
            {"item": reference, "quantity": quantity, "kind": kind}
        )
    for prefix, kind in PREFIXES:
        if part.startswith(prefix):
            return Component.model_validate(
                {"item": part[len(prefix):], "quantity": quantity, "kind": kind}
            )
    return Component.model_validate({"item": part, "quantity": quantity})


#: How a quest reward names the thing it gives. `Experience<n>` is the skill's
#: index; `SmithingRecipes<tab>` carries the recipe's position in `quantity`;
#: `TalentBook<n>` packs a talent index and an amount into one number.
REWARD_PREFIXES: tuple[tuple[str, ComponentKind], ...] = (
    ("Experience", ComponentKind.Experience),
    ("SmithingRecipes", ComponentKind.Recipe),
    ("TalentBook", ComponentKind.Talent),
)


def reward_kind(part: str) -> ComponentKind:
    """Which kind of thing a quest reward names.

    Separate from :func:`component_for` on purpose: a recipe's ingredient list
    never holds coins or experience, and teaching the crafting builder about
    them would let a mis-parsed ingredient come out as a reward.
    """
    if "COIN" in part:
        return ComponentKind.Coin
    for prefix, kind in REWARD_PREFIXES:
        if part.startswith(prefix) and part[len(prefix) :].isdigit():
            return kind
    return ComponentKind.Item
