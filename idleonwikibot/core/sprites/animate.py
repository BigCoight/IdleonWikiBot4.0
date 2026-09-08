"""Cutting one sheet into the three animations a monster actually has.

The game lays every monster's frames out in one strip, in one order, and marks
it in two places:

=========================================  =================================
frames 0 .. ``MovingFrame - 1``            the monster standing still
``MovingFrame`` .. ``DeathFrame - 2``      the monster walking
``DeathFrame`` ..                          the monster dying
=========================================  =================================

**The frame at ``DeathFrame - 1`` belongs to nothing**, and it is the one thing
here that has to be said out loud, because two earlier readings of this strip
each got half of it. It is the walk loop's repeated closing frame: on **170 of
the 219 sheets it is pixel-identical to the frame at ``MovingFrame``**, and
playing it left the same pose on screen twice running at the seam of every walk
GIF. See :func:`split` for the game's own code, which is what settles all three
boundaries.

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

**Every frame is then written at two pixels to one**, nearest-neighbour and
after the fade. See :data:`SCALE` for what the wiki holds and :func:`upscaled`
for why it is last.
"""

from __future__ import annotations

from dataclasses import dataclass
from pathlib import Path

from PIL import Image, ImageChops

from idleonwikibot.core.sprites.grid import Grid
from idleonwikibot.core.sprites.transparent_gif import save_transparent_gif

#: Milliseconds a frame is held. The resource table gives a real duration per
#: frame, but the last one of every animation is 10,000 -- the pause before the
#: sprite loops, which a GIF does not want -- so the durations are used and that
#: final hold is replaced. See :func:`_durations`.
DEFAULT_FRAME_MS = 120

#: How long the last frame of a death animation is held, so the GIF reads as
#: ending rather than as a loop that stutters.
DEATH_HOLD_MS = 1500

#: Dissolve steps a death fades over, each one taking more pixels away than the
#: last. Six, matching the six masks the tool this replaces composites -- and an
#: empty frame is appended after them, as it appends a blank, so a death ends on
#: nothing rather than on the faintest step. Seven frames in all.
FADE_STEPS = 6

#: Frames :func:`_fade` returns: the dissolve, plus the empty frame that ends
#: it. Named because callers count with it.
FADE_FRAMES = FADE_STEPS + 1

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

#: Output pixels per source pixel. **The wiki holds these animations at two and
#: the game ships the art at one**, and that gap was closed by hand between the
#: script and the upload until this did it -- measured against the wiki's own
#: files: `Crystal Candalight Idle.gif` is 84x108 there against 42x54 written,
#: and four more sampled agree at exactly 2.00 on both axes.
#:
#: **The doubling is not undoing a shrink.** No build this project holds ships
#: art at two -- 0 of 18,454 assets on 1.21 and 0 on each of the other 51 -- so
#: there is nothing larger to read and nearest-neighbour is the only route.
SCALE = 2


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

    The game's own actor code is what settles all three boundaries, and it is
    worth quoting whole because this strip has now been read wrong twice, in two
    different ways, and each time by fitting a frame count rather than by
    reading the bundle::

        0 == getXVelocity()
          ? (getCurrentFrame() > _MovingFrame - 1 && 0 != _MovingFrame
               ? setCurrentFrame(0) : ...)
          : (getCurrentFrame() < _MovingFrame
               || getCurrentFrame() > _DeathFrame - 2) && setCurrentFrame(_MovingFrame)

    and, when the monster dies, ``setCurrentFrame(0 | this._DeathFrame)``.

    Standing still it wraps to 0 once the frame reaches ``_MovingFrame``, so the
    idle is ``0 .. _MovingFrame - 1``. Moving, it jumps back to ``_MovingFrame``
    whenever the frame is below it **or above ``_DeathFrame - 2``**, so the walk
    is ``_MovingFrame .. _DeathFrame - 2``. Dying, it is put on ``_DeathFrame``.
    The ``0 != _MovingFrame`` guard says outright that a monster whose
    ``_MovingFrame`` is 0 has no idle loop at all.

    **So the frame at ``_DeathFrame - 1`` is shown in none of the three**, and
    it is not a frame lost: on 170 of the 219 sheets it is pixel-identical to
    the frame at ``_MovingFrame``, the strip's way of closing the walk loop.
    Including it plays the same pose twice running every time the walk repeats.

    **The markers are the same kind of number at both ends**; the asymmetry is
    in the ``- 2`` in the clause beside them, not in the idle boundary.

    The reference tool's counts are not evidence either way. Its walk is
    ``[movingFrame + 1:deathFrame]`` -- the same length as this one and shifted
    by a frame -- and its death GIF carries seven appended fade frames, so
    comparing GIF lengths compares two off-by-ones at once.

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
    # The walk stops one frame short of the death, and that frame goes nowhere.
    stops = max(walking, min(death_frame - 1, total))
    parts = {
        IDLE: frames[:walking],
        WALKING: frames[walking:stops],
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
        images = framed(part)
        if name == DEATH:
            images = images + _fade(images[-1])
        images = upscaled(images)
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


def framed(part: list[Image.Image]) -> list[Image.Image]:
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


def upscaled(images: list[Image.Image]) -> list[Image.Image]:
    """Every frame at :data:`SCALE` pixels to one, nearest-neighbour.

    **Nearest and nothing else.** Any interpolating filter invents colours
    between two pixels, which on art drawn a pixel at a time is a blur, and the
    check that catches it is that every SCALE x SCALE block of every written
    frame is one solid colour.

    **Last, after the fade.** :func:`_fade` takes pixels away on a four-by-four
    grid, so scaling before it would leave that grid four output pixels across
    and scaling after leaves it eight. Eight is the coarser and the wanted one:
    the masks the 2024 files were faded with repeat every ten output pixels, and
    a dissolve finer than the sprite's own pixels reads as noise.

    It costs a difference from those files that is worth stating rather than
    discovering. **Their fade frames are not block-scaled** -- measured, every
    `Idle` and `Walking` frame of the 2024 set is solid in two-by-two blocks and
    every `Death` frame is not -- because the art they were composited over was
    already at two. This project's dissolves in blocks. Nothing shipping today
    can reproduce theirs, for the reason :data:`SCALE` gives.
    """
    return [
        image.resize(
            (image.width * SCALE, image.height * SCALE), Image.Resampling.NEAREST
        )
        for image in images
    ]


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

    **Six dissolve steps and then an empty frame**, which is the shape the tool
    this replaces has: it composites six masks and appends a blank. This wrote
    six frames whose sixth *was* the blank, so it had five dissolve steps and a
    comment claiming it had six. Rat's death reads 693, 564, 470, 349, 218, 125,
    0 now, over seven appended frames.
    """
    alpha = last.getchannel("A")
    pattern = _dither(last.size)
    faded = []
    for step in range(1, FADE_STEPS + 1):
        cut = round(256 * step / (FADE_STEPS + 1))
        keeping = pattern.point(lambda value, c=cut: 255 if value >= c else 0)
        frame = last.copy()
        frame.putalpha(ImageChops.multiply(alpha, keeping))
        faded.append(frame)
    empty = last.copy()
    empty.putalpha(0)
    return [*faded, empty]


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
    says plainly that the timing here is this project's.
    """
    held = [DEFAULT_FRAME_MS] * count
    if name == DEATH and held:
        held[-1] = DEATH_HOLD_MS
    return held
