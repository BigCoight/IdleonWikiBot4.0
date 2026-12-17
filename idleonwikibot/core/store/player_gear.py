"""Which frames of a gear sheet show which item: the plan a gear animation is cut by.

A gear actor (weapon, helmet, cape, shirt) follows the player and draws the
frame its code computes from the equipped item's ``ID``
(:class:`~idleonwikibot.models.items.gear_frames.GearFrames`). Planning runs that
computation backwards: for each item that can be worn, the frames of one
animation it is drawn with. Items drawn with the same frames share one set,
named after the first of them in the item table's order; frames no item reaches
are a set of their own under their number, so every frame of a sheet lands in
exactly one set.
"""

from __future__ import annotations

from dataclasses import dataclass, field

from idleonwikibot.models._core.types import titlecase
from idleonwikibot.models.items.gear_frames import GearFrames


@dataclass(frozen=True, slots=True)
class Worn:
    """One item that can be worn in a gear slot, as the item table holds it."""

    key: str
    name: str
    item_id: int
    #: The item's ``Type``, as the export spells it (``Spear``).
    kind: str


@dataclass(frozen=True, slots=True)
class FrameSet:
    """Frames of one animation written as one picture."""

    #: The file stem: the first item's name, or the frame numbers where no item reaches them.
    name: str
    frames: tuple[int, ...]
    #: Every item drawn with these frames, first first; empty for unclaimed frames.
    items: tuple[str, ...] = ()
    #: The player animation these frames play along with, where they follow one.
    follows: str = ""


@dataclass
class Plan:
    """One animation's frame sets, and the items it has no frame for."""

    sets: list[FrameSet] = field(default_factory=list)
    #: ``item key -> why it has no frame here``.
    missing: dict[str, str] = field(default_factory=dict)


class PlanRefused(ValueError):
    """The sheet does not divide the way the code reads it."""


def _grouped(claims: dict[str, tuple[int, ...]], worn: dict[str, Worn], total: int, follows: str = "") -> Plan:
    """Frame sets from each item's frames, items sharing frames as one set; frames past
    the sheet are missing, frames no item reaches are sets under their numbers."""
    plan = Plan()
    shared: dict[tuple[int, ...], list[str]] = {}
    for key, frames in claims.items():
        if not frames or max(frames) >= total or min(frames) < 0:
            plan.missing[key] = f"frames {list(frames)} are past the sheet's {total}"
            continue
        shared.setdefault(frames, []).append(key)
    taken = {frame for frames in shared for frame in frames}
    for frames, keys in shared.items():
        plan.sets.append(FrameSet(worn[keys[0]].name, frames, tuple(keys), follows))
    for frame in range(total):
        if frame not in taken:
            plan.sets.append(FrameSet(str(frame), (frame,), (), follows))
    plan.sets.sort(key=_first_frame)
    return plan


def _first_frame(one: FrameSet) -> int:
    return one.frames[0]


def _block(start: int, size: int) -> tuple[int, ...]:
    return tuple(range(start, start + size))


def weapon_plan(
    animation: str,
    total: int,
    gear: GearFrames,
    weapons: dict[str, Worn],
    tools: dict[int, dict[str, Worn]],
    type_offsets: dict[str, int],
    attack_blocks: dict[str, int],
) -> Plan:
    """The frame sets of the weapon sheet ``animation``, ``total`` frames.

    Args:
        weapons: The items worn in the weapon slot, by key.
        tools: The items worn in each ``EquipmentOrder[tool_row]`` slot, by slot.
        type_offsets: ``NumberOfWeaponsMAP``, by the game's spelling of each type.
        attack_blocks: ``TotalFramesPerSpriteForAnimationABC``.
    """
    if animation in attack_blocks:
        size, less = attack_blocks[animation], gear.shift_less if gear.shifted(animation) else 0
        drawn = {key: one for key, one in weapons.items() if titlecase(_attack_type(gear, one, animation)) == one.kind}
        claims = {key: _block((one.item_id - less) * size, size) for key, one in drawn.items()}
        return _grouped(claims, drawn, total, animation)
    if animation in gear.typed:
        offsets = {titlecase(kind): offset for kind, offset in type_offsets.items()}
        plan = _grouped({key: (offsets[one.kind] + one.item_id,) for key, one in weapons.items() if one.kind in offsets},
                        weapons, total)
        plan.missing.update({key: f"no frame offset for the type {one.kind}" for key, one in weapons.items() if one.kind not in offsets})
        return plan
    tool = gear.tool_of(animation)
    if tool is not None:
        slot, size = tool
        held = tools.get(slot, {})
        return _grouped({key: _block(one.item_id * size, size) for key, one in held.items()}, held, total, animation)
    return Plan(sets=[FrameSet(animation, tuple(range(total)))])


def _attack_type(gear: GearFrames, weapon: Worn, animation: str) -> str:
    """The game's spelling of ``weapon``'s type if it plays ``animation``, else an empty string."""
    for kind, attack in gear.attacks.items():
        if titlecase(kind) == weapon.kind:
            return kind if attack == animation else ""
    return weapon.kind if gear.attack_otherwise == animation else ""


def helmet_plan(total: int, gear: GearFrames, helmets: dict[str, Worn]) -> Plan:
    """The frame sets of a helmet sheet: frame ``ID + helmet_shift`` per helmet."""
    return _grouped({key: (one.item_id + gear.helmet_shift,) for key, one in helmets.items()}, helmets, total)


def animation_items(animation: str, items: dict[str, Worn]) -> tuple[str, ...]:
    """The items whose ``ID`` names ``animation``: a cape's or a shirt's whole animation."""
    return tuple(key for key, one in items.items() if animation.isdigit() and one.item_id == int(animation))


def shirt_plan(total: int, gear: GearFrames, player_frames: dict[str, int], items: tuple[str, ...]) -> Plan:
    """A shirt animation's frames, one set per player animation, starting where the code's offsets say.

    Raises:
        PlanRefused: If the player animations do not tile the sheet: more than one
            animation the code gives no offset (both would start at 0), an offset
            for an animation the player does not have, or a gap or overlap.
    """
    unlisted = [one for one in player_frames if one not in gear.shirt_offsets]
    strange = sorted(set(gear.shirt_offsets) - set(player_frames))
    if len(unlisted) != 1 or strange:
        raise PlanRefused(f"player animations without an offset {unlisted}, offsets for no animation {strange}")
    starts = {**gear.shirt_offsets, unlisted[0]: 0}
    plan, at = Plan(), 0
    for start, animation in sorted((start, animation) for animation, start in starts.items()):
        if start != at:
            raise PlanRefused(f"{animation} starts at frame {start}, where the last animation ended at {at}")
        plan.sets.append(FrameSet(animation, _block(start, player_frames[animation]), items, animation))
        at = start + player_frames[animation]
    if at != total:
        raise PlanRefused(f"the player's animations hold {at} frames, the sheet {total}")
    return plan
