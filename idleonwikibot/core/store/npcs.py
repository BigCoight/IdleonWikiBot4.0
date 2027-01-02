"""Giving the NPCs their art, which nothing in this project had done.

The game ships 121 pictures of NPCs and the export had no folder for them: the
image tree has ``Cards``, ``Enemies``, ``Item`` and five others, and
:mod:`sprites` cuts monsters and nothing else. They were not missing because
they were hard. They were missing because the sheets are numbered --
``sprite-84-37.png`` -- and nothing joined the number to a name.

**The resource table joins it, and says so in words.** It calls actor type 83
``NPCs``, that type's sprite ``NPCs``, and each of that sprite's animations by
the NPC it is: ``TP_Pete``, ``Secretkeeper``, ``Town_Marble``. 120 of the 121
are exactly an ``NpcRepo`` internal name. The count matching the row count is a
coincidence worth nothing on its own -- the claim is the table's own word, which
owes nothing to how many there are.

**The number in the filename is the animation's id, not its position.** Seven
ids are missing -- 14, 24, 31, 37, 38, 72 and 125 -- and the shipped files are
missing exactly the same seven, because an animation deleted in the editor takes
its id out of use and the files keep theirs. Numbering by position would name
every NPC after the first gap as the one before it.

Nothing here searches for a grid. An animation states its own ``across`` and
``down``, so the cut is the file's rather than the best fit found in the pixels,
and neither :mod:`sprites.audit` nor an override has anything to add.

**Written at the same scale the monsters are**, through the same
:func:`~idleonwikibot.core.sprites.animate.upscaled`. One command writes both
trees and a reader opening ``images/`` should not have to know which folder is
the exception -- and 100 of these 122 names already have a file on the wiki.
"""

from __future__ import annotations

import io
from collections.abc import Sequence
from dataclasses import dataclass, field
from pathlib import Path

from PIL import Image

from idleonwikibot.core.export.images import IMAGES_DIR, Progress, Source
from idleonwikibot.core.extract.images import NotAnImage
from idleonwikibot.core.extract.mbs_resources import Animation, Sprite
from idleonwikibot.core.extract.pak import Pak
from idleonwikibot.core.sprites.animate import framed, upscaled
from idleonwikibot.core.sprites.grid import Grid
from idleonwikibot.core.sprites.kept_gifs import save_transparent_gif
from idleonwikibot.core.store.archived_version import SPRITES, ArchivedVersion
from idleonwikibot.core.store.bundle_reading import catalogue_of, fact_of, layout
from idleonwikibot.core.store.clip_names import clip_entries, contradicted
from idleonwikibot.core.store.frame_replay import bob_offsets, bobbed, shown, squashed
from idleonwikibot.core.store.images import Pictures, picture_source
from idleonwikibot.facts._core.registry import fact_named
from idleonwikibot.facts.npcs.frame_rules import FRAME_RULES
from idleonwikibot.models.npcs.frame_rules import FrameRules
from idleonwikibot.overrides.constants import bot_parameter

#: What the resource table calls the actor type every NPC is drawn as. Looked up
#: by name rather than by its id: the name is the game's own word for what these
#: are, and an id is a number that a rebuild can move.
NPC_ACTOR = "NPCs"

#: The folder NPC animations go in, matching ``NpcRepo``'s own category and the
#: ``<category>/Sprites/`` shape the monster sheets already use.
NPC_CATEGORY = "Npc"

#: How long a frame lasts where the animation states nothing. Only reached by an
#: animation whose duration list is short, which none on 1.20d is.
DEFAULT_DURATION = 100


class NoNpcs(Exception):
    """The resource table does not name an actor type for the NPCs."""


@dataclass
class NpcExport:
    """What one run wrote, and what it could not."""

    root: Path
    written: int = 0
    #: How many of the written animations are one picture rather than several.
    single: int = 0
    #: ``animation name -> why nothing was written``. Never silent: an NPC
    #: absent from the output with no reason beside it reads as one the game
    #: ships no art for.
    unresolved: dict[str, str] = field(default_factory=dict)
    #: Animation ids the sprite does not have, below the highest it does. These
    #: are the editor's deletions, and they are what say the filename carries an
    #: id and not a position.
    absent: tuple[int, ...] = ()
    #: The sprite the pictures came from, for the report.
    sprite: str = ""
    #: The animations written in the order the code shows them, not the sheet's.
    replayed: list[str] = field(default_factory=list)
    #: The files written for the single clips of animations that hold several (:func:`clips_of`).
    clips: list[str] = field(default_factory=list)
    #: ``animation name -> the names of its clips``, where a person has named them and the build agrees.
    clip_names: dict[str, list[str]] = field(default_factory=dict)
    #: Why an animation's clips are numbered though a person has named them.
    clips_refused: list[str] = field(default_factory=list)
    #: Why the frame rules could not be read from this build, where they could not:
    #: every animation is then its sheet's order.
    rules_refused: str = ""

    def render(self) -> str:
        gaps = ", ".join(str(one) for one in self.absent) or "none"
        return (
            f"{self.written} NPC animations written to {self.root}, "
            f"{self.single} of them a single picture, with {len(self.clips)} clips beside them; "
            f"{len(self.unresolved)} could not be cut. "
            f"Ids the sprite does not have: {gaps}."
            + "".join(f" Clips left numbered: {one}." for one in self.clips_refused)
        )


#: The actor types the world's scenery is drawn as (a forge, a chest, a shop, the reef's fish, a map's portal),
#: each cut like the NPCs into ``Scenery/Sprites/<actor type>/``.
SCENERY_ACTORS = ("Scenery", "Scenery2", "Scenery3", "Portal")

#: The folder the scenery animations go in.
SCENERY_CATEGORY = "Scenery"

#: The actor types drawn for a moment rather than placed on a map (a monster's attack, a tower's
#: shot, a trapped critter, a popup, a spinning coin), each cut into ``Effects/Sprites/<actor type>/``.
EFFECT_ACTORS = ("BulletM", "BulletTD", "TrapMob", "Popups", "Popups Copy", "ItemDrop")

#: The folder those go in.
EFFECT_CATEGORY = "Effects"


def npc_sprite(source: bytes, pak: Pak) -> Sprite:
    """The sprite the resource table says the NPCs are drawn with."""
    return actor_sprite(source, pak, NPC_ACTOR)


def actor_sprite(source: bytes, pak: Pak, actor: str) -> Sprite:
    """The sprite the resource table says the actor type ``actor`` is drawn with.

    Args:
        source: The bundle, for the format's type declarations.
        pak: The packed blob holding ``resources.mbs``.

    Raises:
        NoNpcs: If no actor type is called ``actor``, or its sprite is
            not in the table. Raised rather than falling back to a sprite id:
            the name is the whole claim, and a build that renamed the actor type
            should stop this rather than have it export whatever sprite 84 has
            become.
    """
    for asset in layout(source):
        if asset.id != "assets/data/resources.mbs":
            continue
        catalogue = catalogue_of(source, pak.read(asset))
        for one in catalogue.actor_types.values():
            if one.name == actor:
                sprite = catalogue.sprites.get(one.sprite_id)
                if sprite is None:
                    raise NoNpcs(
                        f"Actor type {one.id} is called {actor} and names "
                        f"sprite {one.sprite_id}, which the table does not hold."
                    )
                return sprite
        raise NoNpcs(f"No actor type in the resource table is called {actor}.")
    raise NoNpcs("The asset manifest does not list the resource table.")


def export_version_npcs(
    pictures: Pictures,
    version: ArchivedVersion,
    destination: Path,
    progress: Progress | None = None,
) -> NpcExport:
    """Write every NPC's animation as a GIF: :func:`export_version_actor` for the NPCs."""
    return export_version_actor(pictures, version, destination, NPC_ACTOR, NPC_CATEGORY, progress=progress)


def export_version_scenery(
    pictures: Pictures,
    version: ArchivedVersion,
    destination: Path,
    progress: Progress | None = None,
) -> list[NpcExport]:
    """Write every scenery and effect animation as a GIF, each actor type into its own folder."""
    return [export_version_actor(pictures, version, destination, actor, category, actor, progress)
            for category, actors in ((SCENERY_CATEGORY, SCENERY_ACTORS), (EFFECT_CATEGORY, EFFECT_ACTORS))
            for actor in actors]


def export_version_actor(
    pictures: Pictures,
    version: ArchivedVersion,
    destination: Path,
    actor: str,
    category: str,
    subfolder: str | None = None,
    progress: Progress | None = None,
    as_npcs: bool = True,
) -> NpcExport:
    """Write every animation of the actor type ``actor`` as a GIF, into
    ``images/<category>/Sprites/[<subfolder>/]``.

    Args:
        pictures: Where art can be found on this machine.
        version: The capture to cut.
        destination: The version's ``exported/<v>/`` root.
        progress: Called with ``(done, total, name)`` per NPC.
        as_npcs: Cut as the NPCs are: played in the order the NPC frame rules
            give, named with underscores spaced, one frame as a GIF. Otherwise each
            animation in its sheet's order under the game's own name, one frame as a PNG.

    Raises:
        NoNpcs: If the resource table does not name the NPC actor type.
        NoPictures: If nothing on this machine holds this version's art.
    """
    source, pak, read = actor_inputs(pictures, version)
    sprite = actor_sprite(source, pak, actor)
    root = destination / IMAGES_DIR / category / SPRITES / (subfolder or "")
    result = NpcExport(root=root, sprite=sprite.name, absent=_absent(sprite))
    rules, result.rules_refused = frame_rules(source) if as_npcs else (None, "")
    name_clips(sprite, actor, source, result)
    root.mkdir(parents=True, exist_ok=True)

    total = len(sprite.animations)
    for index, animation in enumerate(sprite.animations, start=1):
        if progress is not None:
            progress(index, total, animation.name)
        _write_one(sprite, animation, read, result, rules, as_npcs)
    return result


def actor_inputs(pictures: Pictures, version: ArchivedVersion) -> tuple[bytes, Pak, Source]:
    """A capture's bundle, its packed blob and where its pictures are read from."""
    entry, archive = version.entry, pictures.archive
    source = archive.read_bundle(entry.sha256)
    pak = pictures.pak or Pak(data=archive.pak_path(entry.sha256).read_bytes(), origin=entry.label)
    return source, pak, picture_source(pictures, entry, version.assets()).read


def frame_rules(source: bytes) -> tuple[FrameRules | None, str]:
    """The build's frame rules, or None and why the code refused them."""
    record, refused = fact_of(source, fact_named(FRAME_RULES.name))
    return (None, refused) if record is None else (FRAME_RULES.validate(record), "")


def _write_one(
    sprite: Sprite, animation: Animation, read: Source, result: NpcExport, rules: FrameRules | None = None,
    as_npcs: bool = True,
) -> None:
    """Cut one animation off its sheet and write it, or say why not."""
    identifier = f"assets/graphics/1x/sprite-{sprite.id}-{animation.id}.png"
    try:
        sheet = Image.open(io.BytesIO(read(identifier))).convert("RGBA")
    except (OSError, KeyError, FileNotFoundError, NotAnImage) as error:
        result.unresolved[animation.name] = f"{type(error).__name__}: {error}"
        return
    if animation.across < 1 or animation.down < 1 or animation.frames < 1:
        result.unresolved[animation.name] = (
            f"the record states {animation.across} by {animation.down} and "
            f"{animation.frames} frames, which is not a sheet"
        )
        return
    grid = Grid(animation.across, animation.down)
    cut = [sheet.crop(box) for box in grid.boxes(sheet.size, animation.frames)]
    rule = next((one for one in rules.rules if one.animation == animation.name), None) if rules else None
    bob = next((one for one in rules.bobs if one.animation == animation.name), None) if rules else None
    squash = next((one for one in rules.squashes if one.animation == animation.name), None) if rules else None
    order = shown(rule, stated_durations(animation))
    # Trimmed to what the frames draw, one box for them all so nothing jumps.
    frames = framed([cut[one.frame] for one in order])
    durations = [min(one.ms, LONGEST_HOLD) for one in order]
    if squash is not None:
        images, durations = squashed(frames, squash)
        frames = framed(images)
    else:
        frames = upscaled(frames)
        if bob is not None and len(frames) == 1:
            frames, durations = bobbed(frames[0], bob_offsets(bob))
    stem = _name(animation) if as_npcs else animation.name
    if not as_npcs and len(frames) == 1:
        frames[0].save(result.root / f"{stem}.png")
    else:
        save_transparent_gif(frames, durations, result.root / f"{stem}.gif")
    if rule is not None or bob is not None or squash is not None:
        result.replayed.append(animation.name)
    if as_npcs:
        write_clips(animation, cut, result)
    result.written += 1
    result.single += 1 if animation.single else 0


def clips_of(durations: Sequence[int]) -> list[range]:
    """The frames of each clip of an animation that holds several, or nothing where it is one.

    Some animations are a set of clips end to end (every Royal Guardian unit standing, then
    walking), each ending on a frame held so long that the code always moves on first. An
    animation is read that way only where at least two such holds divide it and every part is
    long enough to be a clip: a single pause, or a run of held frames (a sheet of stills), is not.
    """
    ends = [at + 1 for at, one in enumerate(durations[:-1]) if one >= CLIP_END]
    clips = [range(start, end) for start, end in zip([0, *ends], [*ends, len(durations)], strict=True)]
    return clips if len(ends) >= CLIP_HOLDS and min(map(len, clips)) >= CLIP_FRAMES else []


def clip_timing(durations: Sequence[int], clip: range) -> list[int]:
    """How long each frame of a clip lasts. Its closing hold is never played out, so that frame
    lasts as long as the one before it."""
    played = [min(durations[at], LONGEST_HOLD) for at in clip[:-1]]
    return [*played, played[-1]]


def name_clips(sprite: Sprite, actor: str, source: bytes, result: NpcExport) -> None:
    """Take the names a person gave the clips of ``sprite``'s animations, where the build agrees with them."""
    entries = clip_entries(actor)
    for animation in sprite.animations:
        entry = entries.get(animation.name)
        if entry is None:
            continue
        refused = contradicted(entry, len(clips_of(stated_durations(animation))), source)
        if refused:
            result.clips_refused.append(refused)
        else:
            result.clip_names[animation.name] = entry.names


def write_clips(animation: Animation, cut: list[Image.Image], result: NpcExport) -> None:
    """Write each clip of an animation that holds several under its own name, or as
    ``<animation> <number>.gif``, numbered from 0, where it has none."""
    durations = stated_durations(animation)
    clips = clips_of(durations)
    names = result.clip_names.get(animation.name) or [f"{_name(animation)} {at}" for at in range(len(clips))]
    for stem, clip in zip(names, clips, strict=True):
        name = f"{stem}.gif"
        save_transparent_gif(upscaled(framed([cut[at] for at in clip])), clip_timing(durations, clip),
                             result.root / name)
        result.clips.append(name)


def _name(animation: Animation) -> str:
    """The filename an NPC's animation is written under.

    The animation's own name with its underscores opened out, which is the form
    ``NpcRepo`` keys its rows by -- ``TP_Pete`` is the row ``TP Pete``. Written
    that way so the picture and the row it belongs to can be joined by a reader
    rather than only by this code.
    """
    return animation.name.replace("_", " ")


#: The longest a GIF holds one frame. The game holds some for seconds (Bandit Bob's
#: 10 s idle wait, the Auto Arm's 4 s pause); on a page such a hold reads as a
#: frozen picture, so it plays for this long and every other frame keeps its time.
LONGEST_HOLD = 1000

#: A hold this many milliseconds long inside an animation marks the end of a clip: :func:`clips_of`.
CLIP_END = bot_parameter(5000, why="longer than any pause a clip plays, shorter than the holds that close one")

#: The fewest frames a clip has.
CLIP_FRAMES = bot_parameter(4, why="a shorter run between two holds is a still or a pose, not a clip")

#: The fewest holds that make an animation a set of clips: one alone is a pause.
CLIP_HOLDS = bot_parameter(2, why="one hold is a pause inside a single animation")


def stated_durations(animation: Animation) -> list[int]:
    """One duration per frame as the record states it, filled out where the record is short."""
    stated = list(animation.durations)
    return stated[: animation.frames] if len(stated) >= animation.frames else (
        stated + [DEFAULT_DURATION] * (animation.frames - len(stated)))


def _durations(animation: Animation) -> list[int]:
    """One duration per frame, none past :data:`LONGEST_HOLD`."""
    return [min(one, LONGEST_HOLD) for one in stated_durations(animation)]


def _absent(sprite: Sprite) -> tuple[int, ...]:
    """The animation ids missing below the highest the sprite has.

    Not a fault and not a gap in the export: an animation deleted in the editor
    leaves its id unused, and the shipped files skip exactly the same numbers.
    Recorded because it is the evidence that the filename carries an id.
    """
    ids = {one.id for one in sprite.animations}
    if not ids:
        return ()
    return tuple(sorted(set(range(min(ids), max(ids) + 1)) - ids))
