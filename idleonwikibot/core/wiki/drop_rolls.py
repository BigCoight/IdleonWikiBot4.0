"""A stat a drop rolls, in the page's words."""

from __future__ import annotations

from idleonwikibot.core.extract.game_values import Json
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


def roll_at_map(base: float, roll: Roll, draw: float, added: float = 0) -> str:
    """A stat as it drops on map number ``L``, for a gadget box: the item's own plus the roll at the
    draw ``draw`` (its least or most) and the most ``r``, rounded as the game rounds (half up), plus what stones
    add (``added``)."""
    part = f"{figure(draw)} * pow({figure(roll.top)}, {figure(roll.power)})"
    if roll.times:
        part += f" + {figure(roll.times)} * floor(L / {figure(roll.per)})"
    return f"{figure(base + added)} + floor({part} + 0.5)"


def map_box(item: str, base: float, roll: Roll | None, least: float, added: float) -> dict[str, Json] | None:
    """A row's box over the map number (``KINDS.at_level``): the stat's least and most as it drops on
    that map, and with every slot filled (``added``); the box is named by the item. None where the map adds nothing to the roll."""
    if roll is None or not roll.times:
        return None
    outputs: list[Json] = [["Least", roll_at_map(base, roll, roll.low), "game"],
                           ["Most", roll_at_map(base, roll, roll.high), "game"],
                           ["Least, all slots", roll_at_map(base, roll, roll.low, added), "game"],
                           ["Most, all slots", roll_at_map(base, roll, roll.high, added), "game"]]
    return {"name": "tempest" + item, "label": "Map number", "least": least, "outputs": outputs}
