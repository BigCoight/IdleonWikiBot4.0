"""The player character's sheets, cut into named animations under ``images/Player/Sprites/``.

The player's body and its skill effects are actor types whose animations are
whole, so they are cut as the NPCs are (:func:`store.npcs.export_version_actor`):
``Player/``, and ``Skills/<actor>/`` for each effect the player's abilities spawn.
The game names the body's animations only by codes (``2a``, ``Za``); a code is
the name.

The gear is not whole. One weapon sheet holds every weapon's frames for one
player animation, a helmet sheet every helmet, a shirt animation every player
frame of one shirt; which frame is which item is the gear actors' code
(:data:`facts.items.gear_frames.GEAR_FRAMES`), joined to the item table by each
item's ``ID`` (:mod:`store.player_gear`). ``Weapons/<animation>/``,
``Helmets/<animation>/``, ``Capes/`` and ``Shirts/<shirt>/`` hold one picture per
frame set, named after its item; ``_index.json`` beside them lists every frame
of every sheet against the file it went to.
"""

from __future__ import annotations

import io
from dataclasses import dataclass, field
from pathlib import Path

from PIL import Image
from pydantic import BaseModel

from idleonwikibot.core.export.images import IMAGES_DIR, INDEX, Progress, Source
from idleonwikibot.core.extract.facts import read_facts
from idleonwikibot.core.extract.images import NotAnImage
from idleonwikibot.core.extract.locate import parse
from idleonwikibot.core.extract.mbs_resources import Animation
from idleonwikibot.core.extract.pak import Pak
from idleonwikibot.core.sprites.animate import framed, upscaled
from idleonwikibot.core.sprites.grid import Grid
from idleonwikibot.core.sprites.transparent_gif import save_transparent_gif
from idleonwikibot.core.store.archived_version import SPRITES, ArchivedVersion
from idleonwikibot.core.store.images import Pictures
from idleonwikibot.core.store.npcs import (
    LONGEST_HOLD,
    NpcExport,
    actor_inputs,
    actor_sprite,
    export_version_actor,
    stated_durations,
)
from idleonwikibot.core.store.player_gear import (
    FrameSet,
    Plan,
    PlanRefused,
    animation_items,
    helmet_plan,
    shirt_plan,
    weapon_plan,
)
from idleonwikibot.core.store.player_items import GearItems, gear_items
from idleonwikibot.core.text import file_named
from idleonwikibot.facts.items.gear_frames import GEAR_FRAMES
from idleonwikibot.models.items.gear_frames import GearFrames

#: The folder the player's pictures go in.
PLAYER_CATEGORY = "Player"

#: Actor types cut whole, and the folder under ``Player/Sprites/`` each goes in. The
#: effects are the ones the player's abilities (``StatManagerAbilities``) spawn.
WHOLE_ACTORS = (("Player", "Player"), ("Bullet", "Skills/Bullet"), ("Bullet2", "Skills/Bullet2"), ("Buff", "Skills/Buff"))

#: Effect actors not cut, and why.
LEFT_OUT = {"BulletM": "spawned by the monsters' helper actors and scenes, never by the player or its abilities"}

#: The gear actor types, and the folder each goes in.
GEAR_ACTORS = (("Weapon", "Weapons"), ("Helmet", "Helmets"), ("WeaponCape", "Capes"), ("WeaponShirt", "Shirts"))


class SheetFrames(BaseModel):
    """One sheet in the frame index: its frame count, each written file's frames and the items it shows."""

    frames: int
    written: dict[str, list[int]] = {}
    items: dict[str, list[str]] = {}


class FrameIndex(BaseModel):
    """``Player/Sprites/_index.json``: every frame of every gear sheet against the file it went to."""

    version: str
    sheets: dict[str, SheetFrames] = {}
    #: ``sheet asset or "gear" -> why it was not cut``.
    refused: dict[str, str] = {}
    #: ``"<sheet asset> <item key>" -> why the item has no frame on that sheet``.
    missing: dict[str, str] = {}
    left_out: dict[str, str] = {}


@dataclass
class PlayerExport:
    """What one run wrote, and what it could not."""

    root: Path
    actors: list[NpcExport] = field(default_factory=list)
    written: int = 0
    sheets: dict[str, SheetFrames] = field(default_factory=dict)
    refused: dict[str, str] = field(default_factory=dict)
    missing: dict[str, str] = field(default_factory=dict)

    def render(self) -> str:
        whole = sum(one.written for one in self.actors)
        return (f"{whole} player and skill animations and {self.written} gear pictures written to {self.root}; "
                f"{len(self.refused)} sheets refused, {len(self.missing)} items with no frame on a sheet; "
                f"left out: {', '.join(LEFT_OUT)}.")

    def index(self, version: str) -> FrameIndex:
        return FrameIndex(version=version, sheets=self.sheets, refused=self.refused, missing=self.missing,
                          left_out=LEFT_OUT)


def export_version_player(
    pictures: Pictures,
    version: ArchivedVersion,
    destination: Path,
    progress: Progress | None = None,
) -> PlayerExport:
    """Write every player, skill and gear animation, and the frame index.

    Raises:
        NoNpcs: If the resource table does not name one of the actor types.
        NoPictures: If nothing on this machine holds this version's art.
    """
    root = destination / IMAGES_DIR / PLAYER_CATEGORY / SPRITES
    result = PlayerExport(root=root)
    for actor, folder in WHOLE_ACTORS:
        result.actors.append(export_version_actor(
            pictures, version, destination, actor, PLAYER_CATEGORY, folder, progress, as_npcs=False))
    source, pak, read = actor_inputs(pictures, version)
    records, refused = read_facts(parse(source), source, (GEAR_FRAMES,))
    if GEAR_FRAMES.name not in records:
        result.refused["gear"] = refused.get(GEAR_FRAMES.name, "not read")
    else:
        gear = GEAR_FRAMES.validate(records[GEAR_FRAMES.name])
        cutter = _Cutter(read, result, gear, gear_items(version, pictures.archive), source, pak)
        for actor, folder in GEAR_ACTORS:
            cutter.cut(actor, root / folder)
    root.mkdir(parents=True, exist_ok=True)
    (root / INDEX).write_text(result.index(version.label).model_dump_json(indent=1), encoding="utf-8")
    return result


@dataclass
class _Cutter:
    """Plans and writes every animation of the gear actors."""

    read: Source
    result: PlayerExport
    gear: GearFrames
    items: GearItems
    source: bytes
    pak: Pak

    def cut(self, actor: str, root: Path) -> None:
        sprite = actor_sprite(self.source, self.pak, actor)
        player = actor_sprite(self.source, self.pak, "Player")
        timing = {one.name: one for one in player.animations}
        for animation in sprite.animations:
            asset = f"assets/graphics/1x/sprite-{sprite.id}-{animation.id}.png"
            try:
                plan, folder = self._plan(actor, animation, root, {name: one.frames for name, one in timing.items()})
                frames = self._frames(asset, animation)
            except (PlanRefused, OSError, KeyError, NotAnImage) as error:
                self.result.refused[asset] = f"{type(error).__name__}: {error}"
                continue
            self.result.missing.update({f"{asset} {key}": why for key, why in plan.missing.items()})
            self._write(asset, plan, frames, folder, animation, timing)

    def _plan(self, actor: str, animation: Animation, root: Path, player_frames: dict[str, int]) -> tuple[Plan, Path]:
        """The frame sets of one gear animation, and the folder they go in."""
        name, total, items, gear = animation.name, animation.frames, self.items, self.gear
        if actor == "Weapon":
            tools = {slot: items.at(gear.tool_row, slot) for row, slot in items.worn if row == gear.tool_row}
            return weapon_plan(name, total, gear, items.at(0, gear.weapon_slot), tools, items.type_offsets,
                               items.attack_blocks), root / file_named(name)
        if actor == "Helmet":
            return helmet_plan(total, gear, items.at(0, *gear.helmet_slots)), root / file_named(name)
        held = items.at(0, gear.cape_slot if actor == "WeaponCape" else gear.shirt_slot)
        owners = animation_items(name, held)
        label = held[owners[0]].name if owners else name
        if actor == "WeaponShirt" and total > 1:
            return shirt_plan(total, gear, player_frames, owners), root / file_named(label)
        return Plan(sets=[FrameSet(label, tuple(range(total)), owners)]), root

    def _frames(self, asset: str, animation: Animation) -> list[Image.Image]:
        sheet = Image.open(io.BytesIO(self.read(asset))).convert("RGBA")
        grid = Grid(animation.across, animation.down)
        return [sheet.crop(box) for box in grid.boxes(sheet.size, animation.frames)]

    def _write(self, asset: str, plan: Plan, frames: list[Image.Image], folder: Path, animation: Animation,
               timing: dict[str, Animation]) -> None:
        folder.mkdir(parents=True, exist_ok=True)
        written: dict[str, list[int]] = {}
        owners: dict[str, list[str]] = {}
        stems: set[str] = set()
        for one in plan.sets:
            images = framed([frames[at] for at in one.frames])
            stem = file_named(one.name)
            # Two items of one name drawn differently: the second takes its internal name after it.
            stem = f"{stem} ({one.items[0]})" if stem in stems and one.items else stem
            stems.add(stem)
            target = folder / f"{stem}.{'png' if len(images) == 1 else 'gif'}"
            if len(images) == 1:
                upscaled(images)[0].save(target)
            else:
                save_transparent_gif(upscaled(images), _timing(one, animation, timing), target)
            relative = target.relative_to(self.result.root).as_posix()
            written[relative], owners[relative] = list(one.frames), list(one.items)
            self.result.written += 1
        self.result.sheets[asset] = SheetFrames(frames=animation.frames, written=written, items=owners)


def _timing(one: FrameSet, animation: Animation, timing: dict[str, Animation]) -> list[int]:
    """Each frame's milliseconds: the player animation's the set plays along with, else its own sheet's."""
    followed = timing.get(one.follows)
    stated = stated_durations(followed) if followed is not None else [stated_durations(animation)[at] for at in one.frames]
    return [min(ms, LONGEST_HOLD) for ms in stated[: len(one.frames)]]

