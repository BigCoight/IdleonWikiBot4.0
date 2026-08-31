"""What actually changed inside a picture the game redrew.

:mod:`diff.assets` answers *which files moved*, by hash. That is enough to say
a picture was redrawn and nothing at all about what the artist did to it -- and
on a 960x540 background where four buttons gained a highlight, a reader looking
at two pictures side by side cannot find them.

So this compares the two pictures pixel for pixel and draws a third one saying
where they differ.

**Both sides are drawn onto the same plate before anything is compared**, and
that is not a detail. The game's art is RGBA cut against nothing, and a PNG
encoder is free to put anything it likes in the colour channels of a fully
transparent pixel -- two encodings of one picture routinely disagree over
thousands of pixels that nobody can see. Compositing first asks the question a
reader is actually asking: **does this look different**. It keeps every real
alpha change, because a pixel that stopped being transparent lets a different
amount of plate through and comes out as a difference like any other.

**A pair that is not the same size is refused rather than stretched.** Scaling
one side to match fabricates a difference across the whole picture -- every
edge lands a pixel off -- and a diff that is wrong everywhere is worse than no
diff, because it looks like an answer. Measured on 1.20b -> 1.20d: **18 of 19
redrawn pictures share their dimensions**, and the nineteenth is
``assets/graphics/1x/font-734.png``, 970x1274 -> 1024x1348. One case in
nineteen, and it must not be the one that lies.
"""

from __future__ import annotations

import io
from dataclasses import dataclass

from PIL import Image, ImageChops

#: The ground both sides are drawn onto before they are compared, and the same
#: light plate the side-by-side above already stands them on (decision 186).
#: **Not the page's background**: a plate that followed the theme would make
#: the same two pictures differ in light mode and agree in dark, which is a
#: comparison that answers a question about the reader.
PLATE = (244, 246, 248)

#: What a changed pixel is painted. One colour, and it belongs to none of the
#: kinds a rule is drawn in and to none of the three diff marks -- what moved
#: in a picture is a third system on this page, and it is said on the picture
#: rather than in a hue borrowed from the other two.
MARK = (255, 0, 128)

#: How far apart two channels must be before the pixel counts as changed.
#: Zero: the pictures are the game's own PNGs, not photographs or anything
#: resampled, so there is no encoder noise to filter and a threshold would only
#: decide for the reader which changes are worth seeing.
TOLERANCE = 0


class Unalignable(ValueError):
    """The two pictures are different sizes, so nothing can be laid over them."""


#: How far the new picture is faded before the changed pixels are painted
#: over it, so the change is read against the thing it happened to rather
#: than against nothing.
FADE = 0.35


@dataclass(frozen=True, slots=True)
class PixelDiff:
    """How much of one picture the artist touched."""

    width: int
    height: int
    #: Pixels that differ once both sides are on the plate.
    changed: int

    @property
    def total(self) -> int:
        return self.width * self.height

    @property
    def share(self) -> float:
        """Changed pixels as a fraction of the picture. 0.0 for an empty one."""
        return self.changed / self.total if self.total else 0.0

    def describe(self) -> str:
        """One sentence: how much moved, out of how much there is.

        The share as well as the count, because 12,000 pixels is most of a
        40x40 sprite and a corner of a 960x540 background, and the number
        alone cannot say which.
        """
        return (
            f"{self.changed:,} of {self.total:,} pixels differ "
            f"({self.share:.1%}) across {self.width}x{self.height}."
        )


def _plated(data: bytes) -> Image.Image:
    """One picture drawn onto the plate, as RGB.

    Raises:
        OSError: If the bytes are not a picture Pillow can open.
    """
    picture = Image.open(io.BytesIO(data))
    ground = Image.new("RGB", picture.size, PLATE)
    converted = picture.convert("RGBA")
    ground.paste(converted, mask=converted)
    return ground


def _pair(old: bytes, new: bytes) -> tuple[Image.Image, Image.Image]:
    """Both sides on the plate, refusing a pair that cannot be laid over.

    Raises:
        Unalignable: If the two are different sizes. It carries both, because
            the honest thing to show a reader is what the two sizes are.
    """
    was, now = _plated(old), _plated(new)
    if was.size != now.size:
        raise Unalignable(
            f"{was.width}x{was.height} against {now.width}x{now.height}: the "
            f"picture was resized, so there is no pixel on one side to put "
            f"against a pixel on the other. Stretching one to fit would draw a "
            f"difference across the whole of it."
        )
    return was, now


def _mask(was: Image.Image, now: Image.Image) -> Image.Image:
    """A greyscale image: how far each pixel moved, 0 where it did not.

    **The largest of the three channels, never their luminance.**
    ``convert("L")`` weights red at 0.299, green at 0.587 and blue at 0.114, so
    a pixel whose red moved by one and nothing else comes out as 0.299 and
    rounds to nothing -- the change is dropped, silently, and the pane says the
    picture is untouched. Which channel moved is not a question a diff has any
    business answering; whether one did is the only question here.
    """
    difference = ImageChops.difference(was, now)
    red, green, blue = difference.split()
    return ImageChops.lighter(ImageChops.lighter(red, green), blue)


def compare(old: bytes, new: bytes) -> PixelDiff:
    """How many pixels of one redrawn picture actually differ.

    Raises:
        Unalignable: If the two are different sizes.
        OSError: If either side is not a picture.
    """
    was, now = _pair(old, new)
    moved = _mask(was, now)
    changed = sum(count for value, count in enumerate(moved.histogram()) if value > TOLERANCE)
    return PixelDiff(width=was.width, height=was.height, changed=changed)


def render(old: bytes, new: bytes) -> bytes:
    """The third pane, as PNG bytes: every changed pixel painted, flat.

    **Flat and not shaded by how far the pixel moved.** A pixel is painted or
    it is not, so the 134 pixels of ``sprite-32-0.png`` are exactly as
    findable as the 417,313 of ``PlatE13.png`` -- and the small case is the
    one this pane exists for, because a side-by-side already shows the large
    one. Shading by distance is what a reader reaches for and it is backwards
    here: it draws a one-shade change faintly, which is the change nobody can
    see any other way. How much moved is said in words beneath, where a number
    belongs.

    Raises:
        Unalignable: If the two are different sizes.
        OSError: If either side is not a picture.
    """
    was, now = _pair(old, new)
    moved = _mask(was, now)
    faded = Image.blend(Image.new("RGB", now.size, PLATE), now, FADE)
    drawn = Image.composite(
        Image.new("RGB", now.size, MARK),
        faded,
        moved.point(lambda v: 255 if v > TOLERANCE else 0),
    )
    out = io.BytesIO()
    drawn.save(out, format="PNG", optimize=True)
    return out.getvalue()
