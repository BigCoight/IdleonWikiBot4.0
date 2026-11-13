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


#: A range's text: its least at ``#``, its most at ``$``.
SPAN = "# – $"
#: The page input a Tempest row's weapon power is worked out at: the map picked above the table.
MAP_INPUT = "tempestMap"


def roll_at_map(base: float, roll: Roll, draw: float, added: float = 0) -> str:
    """A stat as it drops on the map picked above the table (:data:`MAP_INPUT`), for the gadget: the
    item's own plus the roll at the draw ``draw`` (its least or most) and the most ``r``, rounded as the
    game rounds (half up), plus what stones add (``added``)."""
    part = f"{figure(draw)} * pow({figure(roll.top)}, {figure(roll.power)})"
    if roll.times:
        part += f" + {figure(roll.times)} * floor({MAP_INPUT} / {figure(roll.per)})"
    return f"{figure(base + added)} + floor({part} + 0.5)"


def at_map(base: float, roll: Roll | None, added: float = 0) -> tuple[str | None, str | None]:
    """A rolled stat's least and most on the picked map, with what stones add (``added``). None where
    the map adds nothing to the roll."""
    if roll is None or not roll.times:
        return None, None
    return roll_at_map(base, roll, roll.low, added), roll_at_map(base, roll, roll.high, added)


def span_at_map(roll: Roll | None) -> str | None:
    """The range text (:data:`SPAN`) where the picked map changes the stat; None where it does not."""
    return SPAN if roll is not None and roll.times else None
