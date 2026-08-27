"""Cutting one sheet into the three animations a monster actually has.

The game lays every monster's frames out in one strip, in one order, and says
how many frames each of the first two parts has:

=====================================  =====================================
frames 0 .. ``MovingFrame``            the monster standing still
``MovingFrame`` .. ``DeathFrame``      the monster walking
``DeathFrame`` ..                      the monster dying
=====================================  =====================================

**Both markers are counts of the frames before them**, so each stretch begins
where the last one ended and no frame belongs to nothing. See :func:`split` for
the game's own code, which is what settles it.

``MovingFrame`` is 0 for a monster that does not stand still -- 43 of the 219
sheets on 1.20a -- and then there is no idle animation and the walk is the whole
first stretch. Such a monster gets no ``Idle`` file. Writing the walk out under
the idle's name was what this did before, and it left those monsters with no
walking animation and an idle that was a walk.

**Every frame is cropped to one box, not to its own.** A per-frame crop makes
the monster jump around inside the GIF, because the tight bounding box moves
with the animation. The box is the union over the frames of *that* animation,
so the walk cycle can use a wider box than the idle without either of them
wobbling. Height is shared and width is trimmed to the union as well, which is
what stops a wide death animation padding out a narrow idle.

The death animation fades out at the end, by an ordered dither that takes
pixels away -- see :func:`_fade`. Scaling the alpha channel is what this did
first and it faded nothing, because a GIF has one bit of transparency.
"""

from __future__ import annotations

from dataclasses import dataclass
from pathlib import Path

from PIL import Image, ImageChops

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

#: The 4x4 ordered dither matrix, 0..15. Multiplied up to 0..255 in
#: :func:`_dither`. Its whole job is to spread the pixels a dissolve takes away
#: evenly instead of in clumps.
BAYER = (
    (0, 8, 2, 10),
    (12, 4, 14, 6),
    (3, 11, 1, 9),
    (15, 7, 13, 5),
)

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

    **Both markers are the same kind of number: a count of the frames before
    them.** The idle is ``frames[:movingFrame]`` and the walk starts *at*
    ``movingFrame``, not one past it. This module read ``movingFrame`` as the
    last frame of the idle for a while, which put the first walking frame at the
    end of every idle loop -- a running monster spliced onto a standing one, on
    all 219 sheets.

    The game's own actor code is what settles it, and it is worth quoting
    because two frame counts agreeing is not proof and this boundary has now
    been moved twice::

        0 == getXVelocity()
          ? (getCurrentFrame() > _MovingFrame - 1 && 0 != _MovingFrame
               ? setCurrentFrame(0) : ...)
          : (getCurrentFrame() < _MovingFrame
               || getCurrentFrame() > _DeathFrame - 2) && setCurrentFrame(_MovingFrame)

    Standing still it wraps to 0 once the frame reaches ``_MovingFrame``, so the
    idle is ``0 .. _MovingFrame - 1``. Moving, it jumps to ``_MovingFrame``
    whenever the frame is below it, so the walk begins there. The
    ``0 != _MovingFrame`` guard says outright that a monster whose
    ``_MovingFrame`` is 0 has no idle loop at all.

    The resource table corroborates it independently: it gives a duration per
    frame, and ``ratB`` holds 85ms across frames 9 to 17 where its
    ``movingFrame`` is 9 and its ``deathFrame`` 18. Over the corpus a duration
    run starts at ``movingFrame`` six times and at ``movingFrame + 1`` never --
    the same score, in the same direction, as the ``deathFrame`` nobody
    disputes.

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
    walking = max(0, min(moving_frame, total))
    dying = max(walking, min(death_frame, total))
    parts = {
        IDLE: frames[:walking],
        WALKING: frames[walking:dying],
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
    """A dissolve to nothing, from the animation's final frame.

    **A GIF has one bit of transparency**, and this file's own writer keeps a
    pixel unless its alpha is exactly zero. So lowering the alpha does nothing:
    the first version of this ramped it linearly and produced five frames
    identical to the one before them followed by a hard cut -- measured on
    `Rat Death.gif`, 693 opaque pixels in every frame of the "fade".

    What works in one bit is taking pixels away, which is what the tool this
    replaces did by compositing six masks. The pixels to drop are chosen by an
    **ordered dither**: a threshold that repeats every four pixels, so what goes
    is spread evenly over the sprite rather than clumped, and is the same every
    run. No mask files, and nothing random to reproduce.
    """
    alpha = last.getchannel("A")
    pattern = _dither(last.size)
    faded = []
    for step in range(1, FADE_FRAMES + 1):
        # 256 rather than 255 on the last step, so the threshold clears the
        # top of the pattern and the final frame is empty rather than
        # keeping the one pixel in sixteen that sits exactly at 255.
        cut = round(256 * step / FADE_FRAMES)
        keeping = pattern.point(lambda value, c=cut: 255 if value >= c else 0)
        frame = last.copy()
        frame.putalpha(ImageChops.multiply(alpha, keeping))
        faded.append(frame)
    return faded


def _dither(size: tuple[int, int]) -> Image.Image:
    """A repeating threshold, one value per pixel, spread over 0..255.

    The 4x4 ordered dither matrix, scaled up. Built a row at a time rather than
    a pixel at a time: a per-pixel loop over 219 monsters' death frames is
    seconds of work for a picture that repeats every four columns.
    """
    width, height = size
    rows = [
        bytes(BAYER[y][x % 4] * 17 for x in range(width)) for y in range(4)
    ]
    return Image.frombytes(
        "L", size, b"".join(rows[y % 4] for y in range(height))
    )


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
