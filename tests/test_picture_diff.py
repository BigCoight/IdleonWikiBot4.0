"""What actually changed inside a picture the game redrew."""

from __future__ import annotations

import io

import pytest
from PIL import Image

from idleonwikibot.core.diff import pictures


def _png(size: tuple[int, int], colour: tuple[int, int, int, int]) -> bytes:
    out = io.BytesIO()
    Image.new("RGBA", size, colour).save(out, format="PNG")
    return out.getvalue()


def _with_dot(
    size: tuple[int, int], colour: tuple[int, int, int, int], at: tuple[int, int]
) -> bytes:
    picture = Image.new("RGBA", size, colour)
    picture.putpixel(at, (255, 0, 0, 255))
    out = io.BytesIO()
    picture.save(out, format="PNG")
    return out.getvalue()


def test_one_changed_pixel_is_counted_and_no_others_are() -> None:
    # The case the pane exists for. `sprite-32-0.png` moved 134 pixels in a
    # 390x650 sheet on one patch, and nobody finds that by looking at two
    # copies of the sheet.
    was = _png((10, 10), (0, 128, 255, 255))
    now = _with_dot((10, 10), (0, 128, 255, 255), (4, 4))
    found = pictures.compare(was, now)
    assert (found.width, found.height) == (10, 10)
    assert found.changed == 1
    assert found.total == 100
    assert "1 of 100 pixels differ (1.0%) across 10x10" in found.describe()


def test_two_pictures_of_different_sizes_are_refused() -> None:
    """The picture does not lie.

    Stretching one side to match fabricates a difference across the whole
    picture -- every edge lands a pixel off -- and a diff that is wrong
    everywhere is worse than none, because it looks like an answer. One case
    in nineteen on 1.20b -> 1.20d and it must not be the one that lies.
    """
    was = _png((10, 10), (0, 0, 0, 255))
    now = _png((12, 12), (0, 0, 0, 255))
    with pytest.raises(pictures.Unalignable) as raised:
        pictures.compare(was, now)
    # Both sizes, because what a reader can act on is knowing what they are.
    assert "10x10" in str(raised.value) and "12x12" in str(raised.value)
    with pytest.raises(pictures.Unalignable):
        pictures.render(was, now)


def test_a_transparent_pixels_hidden_colour_is_not_a_change() -> None:
    """Both sides go on the same plate before anything is compared.

    The game's art is RGBA cut against nothing, and a PNG encoder may put
    whatever it likes in the colour channels under a fully transparent pixel.
    Comparing those raw reports thousands of differences nobody can see.
    """
    was = _png((8, 8), (255, 0, 0, 0))
    now = _png((8, 8), (0, 255, 0, 0))
    assert pictures.compare(was, now).changed == 0


def test_a_pixel_that_stopped_being_transparent_is_a_change() -> None:
    # The other half of the same rule: alpha is not ignored, it is resolved.
    # A pixel that became opaque lets a different amount of plate through and
    # comes out as a difference like any other.
    was = _png((8, 8), (0, 0, 0, 0))
    now = _png((8, 8), (0, 0, 0, 255))
    assert pictures.compare(was, now).changed == 64


def test_the_pane_paints_every_changed_pixel_the_same() -> None:
    """Flat, not shaded by how far the pixel moved.

    Shading is what a reader reaches for and it is backwards here: it draws a
    one-shade change faintly, and a one-shade change is exactly what nobody
    can see any other way. How much moved is said in words underneath.
    """
    was = Image.new("RGBA", (4, 1), (100, 100, 100, 255))
    now = was.copy()
    now.putpixel((0, 0), (101, 100, 100, 255))  # barely moved
    now.putpixel((1, 0), (255, 255, 255, 255))  # moved as far as it can
    buffers = []
    for picture in (was, now):
        out = io.BytesIO()
        picture.save(out, format="PNG")
        buffers.append(out.getvalue())
    drawn = Image.open(io.BytesIO(pictures.render(*buffers))).convert("RGB")
    assert drawn.getpixel((0, 0)) == pictures.MARK
    assert drawn.getpixel((1, 0)) == pictures.MARK
    assert drawn.getpixel((2, 0)) != pictures.MARK


def test_an_identical_pair_says_nothing_moved_rather_than_refusing() -> None:
    # Three of one patch's fonts were respaced and their glyph sheets are
    # byte-identical. The pane agreeing with the note beside it -- "its
    # glyphs did not move" -- is the note checked a second way.
    same = _png((6, 6), (10, 20, 30, 255))
    found = pictures.compare(same, same)
    assert found.changed == 0
    assert "0 of 36" in found.describe()
    assert pictures.render(same, same)


def test_a_picture_that_will_not_open_raises_rather_than_reporting_no_change() -> None:
    # Never a plausible-looking value in place of a real one: "0 pixels
    # differ" for a file nothing can read is the worst answer available.
    with pytest.raises(OSError):
        pictures.compare(b"not a picture", b"not a picture")
