"""Cutting one sheet into the three animations a monster actually has.

The game lays every monster's frames out in one strip, in one order, and says
where the parts of it begin:

===============  ===========================================================
frames 0 ..      ``MovingFrame``      the monster standing still
``MovingFrame``  .. ``DeathFrame``    the monster walking
``DeathFrame``   ..                   the monster dying
===============  ===========================================================

``MovingFrame`` is 0 for a monster that does not stand still -- 4 of 5 in the
data -- and then there is no idle animation and the walk is the whole first
stretch. That is why the walk is written as ``Idle`` in that case rather than
being written twice under two names or, worse, left out.

**Every frame is cropped to one box, not to its own.** A per-frame crop makes
the monster jump around inside the GIF, because the tight bounding box moves
with the animation. The box is the union over the frames of *that* animation,
so the walk cycle can use a wider box than the idle without either of them
wobbling. Height is shared and width is trimmed to the union as well, which is
what stops a wide death animation padding out a narrow idle.

The death animation fades out at the end. That is done by scaling the alpha
channel, not by compositing the six mask images the tool this replaces carried
around: a linear fade needs no files, and files that have to travel with the
code are files that go missing.
"""

from __future__ import annotations

from dataclasses import dataclass
from pathlib import Path

from PIL import Image

from idleonwikibot.sprites.grid import Grid
from idleonwikibot.sprites.transparent_gif import save_transparent_gif

#: Milliseconds a frame is held. The resource table gives a real duration per
#: frame, but the last one of every animation is 10,000 -- the pause before the
#: sprite loops, which a GIF does not want -- so the durations are used and that
#: final hold is replaced. See :func:`_durations`.
DEFAULT_FRAME_MS = 120

#: How long the last frame of a death animation is held, so the GIF reads as
#: ending rather than as a loop that stutters.
DEATH_HOLD_MS = 1500

#: Frames the fade-out is spread over. Six, matching the six masks the tool this
#: replaces composited, so the timing of a death is unchanged.
FADE_FRAMES = 6

#: The names the three animations are written under. Kept as the tool that
#: produced these before used them -- files already exist under these names.
IDLE, WALKING, DEATH = "Idle", "Walking", "Death"


@dataclass(frozen=True, slots=True)
class Animations:
    """What was written for one monster."""

    monster: str
    written: list[Path]
    #: Frame counts, for the report: idle, walking, death.
    counts: tuple[int, int, int]


def cut(sheet: Image.Image, grid: Grid, frames: int) -> list[Image.Image]:
    """The sheet's frames, in order, uncropped."""
    return [sheet.crop(box) for box in grid.boxes(sheet.size, frames)]


def split(
    frames: list[Image.Image], moving_frame: int, death_frame: int
) -> dict[str, list[Image.Image]]:
    """The three stretches the game's own two markers divide the strip into.

    A marker past the end of the strip is clamped rather than raising: the
    resource table and ``MonsterDefinitions`` are two different files and a
    patch can move one before the other. Clamping loses the tail of an
    animation; raising would lose the monster.

    Returns:
        Only the animations that have frames in them. An empty stretch is
        absent rather than present and empty, so a caller cannot write a
        one-frame GIF of nothing.
    """
    total = len(frames)
    moving = max(0, min(moving_frame, total))
    dying = max(moving, min(death_frame, total))
    parts = {
        IDLE: frames[:moving],
        WALKING if moving else IDLE: frames[moving:dying],
        DEATH: frames[dying:],
    }
    return {name: part for name, part in parts.items() if part}


def write(
    parts: dict[str, list[Image.Image]], destination: Path, monster: str
) -> Animations:
    """Write one monster's animations as GIFs, and say what was written."""
    destination.mkdir(parents=True, exist_ok=True)
    written: list[Path] = []
    for name, part in parts.items():
        images = _framed(part)
        if name == DEATH:
            images = images + _fade(images[-1])
        target = destination / f"{monster} {name}.gif"
        save_transparent_gif(images, _durations(len(images), name), target)
        written.append(target)
    return Animations(
        monster=monster,
        written=written,
        counts=(
            len(parts.get(IDLE, [])),
            len(parts.get(WALKING, [])),
            len(parts.get(DEATH, [])),
        ),
    )


def _framed(part: list[Image.Image]) -> list[Image.Image]:
    """Crop every frame of one animation to the same box.

    The union of the frames' own bounding boxes, widened by a pixel so an
    outline is not shaved. A frame that is entirely empty contributes nothing
    and does not collapse the box.
    """
    boxes = [image.getchannel("A").getbbox() for image in part]
    real = [box for box in boxes if box is not None]
    if not real:
        return list(part)
    left = max(0, min(box[0] for box in real) - 1)
    top = max(0, min(box[1] for box in real) - 1)
    right = max(box[2] for box in real) + 1
    bottom = max(box[3] for box in real) + 1
    return [image.crop((left, top, right, bottom)) for image in part]


def _fade(last: Image.Image) -> list[Image.Image]:
    """A linear fade to nothing, from the animation's final frame."""
    alpha = last.getchannel("A")
    faded = []
    for step in range(1, FADE_FRAMES + 1):
        share = 1.0 - step / FADE_FRAMES
        frame = last.copy()
        frame.putalpha(alpha.point(lambda value, s=share: int(value * s)))
        faded.append(frame)
    return faded


def _durations(count: int, name: str) -> list[int]:
    """How long each frame is held.

    A flat rate rather than the resource table's own durations, and that is a
    deliberate loss. The table's figures are almost all 100 with a 10,000 on the
    last frame of each animation -- the pause before the sprite restarts, which
    reads as a freeze in a looping GIF. Carrying them through would mean
    stripping that one value out, which is guessing at the format; a flat rate
    says plainly that the timing here is ours.
    """
    held = [DEFAULT_FRAME_MS] * count
    if name == DEATH and held:
        held[-1] = DEATH_HOLD_MS
    return held
