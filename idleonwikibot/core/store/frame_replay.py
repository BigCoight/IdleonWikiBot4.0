"""An animation's frames as the game shows them, where its code picks frames.

The frame rules (:mod:`facts.misc.frame_rules`) say where the code replaces a
frame. A GIF plays each path the code can take once, and each state in turn:

- **The frames shown** are those the code can reach from frame 0, in the sheet's
  order: by the sheet going on, or by a frame a check sets. A frame the sheet
  only reaches through a frame the code always replaces is never shown.
- **A frame the code always replaces** shows until the check looks: one engine
  draw for a check on every draw (too short for a GIF, so dropped), or the
  check's clock. A frame the check may leave, or holds as a state (it sets the
  frame it is on), keeps its sheet duration.
- **A bob** moves the frames by the code's sine, sampled every :data:`SAMPLE` ms;
  a one-frame animation plays a whole number of sine cycles so the loop is seamless.
- **A stretch** plays each frame for an equal share of one stretch cycle: the
  frames are states of the game (the Jelly cube's follows a research level), so
  each is shown once while the cube stretches and settles.

The longest hold is the export's own cap, applied by the caller.
"""

from __future__ import annotations

import math
from dataclasses import dataclass
from fractions import Fraction

from PIL import Image

from idleonwikibot.models.misc.frame_rules import FrameBob, FrameRule, FrameSquash

#: The shortest frame a GIF plays as written: browsers slow anything shorter.
SAMPLE = 20

#: A check made on every draw.
DRAWN = 0


@dataclass(frozen=True, slots=True)
class Shown:
    """One frame of the sheet and how long it shows, in milliseconds."""

    frame: int
    ms: int


def shown(rule: FrameRule | None, durations: list[int]) -> list[Shown]:
    """The sheet's frames as the code shows them, in the sheet's order.

    Args:
        rule: The code's checks on this animation, or None where it makes none.
        durations: The sheet's duration of each frame, uncapped.
    """
    count = len(durations)
    if rule is None:
        return [Shown(at, ms) for at, ms in enumerate(durations)]
    held = list(durations)
    goes_on = [True] * count
    jumps: list[set[int]] = [set() for _ in range(count)]
    for check in rule.checks:
        for at in check.at:
            if not 0 <= at < count:
                continue
            away = {one for one in check.to if one != at and 0 <= one < count}
            jumps[at] |= away
            if check.keeps or check.every is None:
                continue
            # A clock that may look after the frame has gone leaves it be.
            if check.every != DRAWN and check.every > durations[at]:
                continue
            goes_on[at] = False
            if at not in check.to:
                held[at] = 0 if check.every == DRAWN else min(held[at], check.every)
        if not check.at:
            for at in range(count):
                jumps[at] |= {one for one in check.to if 0 <= one < count}
    reached, waiting = {0}, [0]
    while waiting:
        at = waiting.pop()
        following = set(jumps[at])
        if goes_on[at]:
            following.add((at + 1) % count)
        for one in following - reached:
            reached.add(one)
            waiting.append(one)
    return [Shown(at, held[at]) for at in sorted(reached) if held[at] > 0]


def bob_offsets(bob: FrameBob) -> list[tuple[int, int]]:
    """The bob's ``(y offset, ms)`` over a whole number of sine cycles, equal offsets joined.

    The code's sine: ``s = round(100 * sin(t)) / 100``, ``y = round(amplitude * s)``,
    ``t`` gaining ``step`` degrees every ``update_ms``.
    """
    per_sample = Fraction(bob.step * SAMPLE, bob.update_ms)
    # The fewest samples that end on a whole cycle: n * per_sample a multiple of 360.
    samples = (Fraction(360) / per_sample).numerator
    offsets: list[tuple[int, int]] = []
    for index in range(samples):
        sine = round(100 * math.sin(math.radians(float(index * per_sample)))) / 100
        y = round(bob.amplitude * sine)
        if offsets and offsets[-1][0] == y:
            offsets[-1] = (y, offsets[-1][1] + SAMPLE)
        else:
            offsets.append((y, SAMPLE))
    if len(offsets) > 1 and offsets[0][0] == offsets[-1][0]:
        offsets[0] = (offsets[0][0], offsets[0][1] + offsets.pop()[1])
    return offsets


def bobbed(frame: Image.Image, offsets: list[tuple[int, int]]) -> tuple[list[Image.Image], list[int]]:
    """One frame moved by each offset, on a canvas tall enough for all of them."""
    reach = max(abs(y) for y, _ in offsets)
    images = []
    for y, _ in offsets:
        canvas = Image.new("RGBA", (frame.width, frame.height + 2 * reach), (0, 0, 0, 0))
        canvas.paste(frame, (0, reach - y))
        images.append(canvas)
    return images, [ms for _, ms in offsets]


def squashed(frames: list[Image.Image], squash: FrameSquash, step: int = 2 * SAMPLE) -> tuple[list[Image.Image], list[int]]:
    """Every frame for an equal share of one stretch cycle, scaled about its centre.

    ``frames`` are the sheet's, at the sheet's own size: the scales are the
    code's, which draw the sheet at that many times its size.
    """
    samples = squash.every_ms // step
    share = max(1, samples // len(frames))
    width = max(one.width for one in frames)
    height = max(one.height for one in frames)
    most_x = max(squash.out[0], squash.back[0])
    most_y = max(squash.out[1], squash.back[1])
    size = (math.ceil(width * most_x) + 2, math.ceil(height * most_y) + 2)
    images, durations = [], []
    for index in range(samples):
        at = index * step
        if at < squash.out_ms:
            done = 1 - (1 - at / squash.out_ms) ** 2
            start, end = squash.back, squash.out
        else:
            done = min(1.0, ((at - squash.out_ms) / squash.back_ms) ** 2)
            start, end = squash.out, squash.back
        x = start[0] + (end[0] - start[0]) * done
        y = start[1] + (end[1] - start[1]) * done
        frame = frames[min(index // share, len(frames) - 1)]
        drawn = frame.resize((max(1, round(frame.width * x)), max(1, round(frame.height * y))), Image.Resampling.NEAREST)
        canvas = Image.new("RGBA", size, (0, 0, 0, 0))
        canvas.paste(drawn, ((size[0] - drawn.width) // 2, (size[1] - drawn.height) // 2))
        images.append(canvas)
        durations.append(step)
    return images, durations
