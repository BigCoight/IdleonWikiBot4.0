"""A stat a drop rolls, in the page's words."""

from __future__ import annotations

from idleonwikibot.core.wiki.numbers import figure
from idleonwikibot.models.enemies.tempest_gear import Roll


def roll_words(stat: str, base: float, roll: Roll | None) -> str:
    """A stat as it drops, in words: the item's own plus the roll, and the map's part where it adds one.
    No roll is the item's own alone."""
    if roll is None:
        return f"{stat} = {figure(base)}"
    parts = [f"N × r^{figure(roll.power)}"]
    if roll.times:
        parts.append(f"{figure(roll.times)} × floor(map number / {figure(roll.per)})")
    return (f"{stat} = {figure(base)} + the whole number nearest {' + '.join(parts)}, N a whole number from "
            f"{figure(roll.low)} to {figure(roll.high)} and r a number up to {figure(roll.top)}")


def stone_words(slots: int, power: float, misc: float) -> str:
    """Upgrade stones in every slot, in words: what each adds."""
    return f"Stones: each of the {slots} slots +{figure(power)} Weapon Power, +{figure(misc)} misc"
