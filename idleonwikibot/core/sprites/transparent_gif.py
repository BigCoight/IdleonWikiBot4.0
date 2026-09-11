"""Writing a GIF whose transparency survives the save.

Vendored, not written here. Pillow replaces transparent pixels with black when
it saves an animated GIF -- python-pillow/Pillow#4640 -- and this is the
workaround from python-pillow/Pillow#4644, adapted from the version in
``IdleonSprite/PillowButBetter.py``. Vendoring 150 lines is the smaller of two
costs: the alternative is either a second dependency for one function or every
monster's animation on a black rectangle.

Changed from the original in what this project's tooling requires -- modern type
annotations, this docstring, and ``Sequence`` where a list was only read -- and
in one step of the algorithm, which is :meth:`_get_unused_color`. Everything
else is untouched deliberately: a palette remap is exactly the kind of code that
is easy to "tidy" into a subtle colour shift.

## Why the transparency colour is chosen rather than drawn

The original invents it with unseeded ``randrange``, and ``_adjust_palette``
fills every unused slot of the 256-entry table with it. Two runs of identical
code over identical frames therefore produce **different bytes** -- measured at
590 GIFs of which 0 were byte-identical, same sizes, first difference inside the
global colour table. An export that differs from itself cannot be compared
across builds, because this project's own noise and the game's redrawing look
the same.

The colour is now found by walking a fixed lattice of RGB values and taking the
first that no palette entry already uses. Three constraints decide the search,
and a change here has to keep all three:

1. **It must collide with nothing else in the palette.** That is what makes
   index 0 unambiguously the transparent one. The original's only requirement.
2. **It must be a pure function of the frame.** Otherwise the export is not
   reproducible, which is the defect above. ``random.seed()`` at module scope
   would do it and is not acceptable -- it reaches every other caller in the
   process, and this module is imported by a pipeline that has its own seeded
   generators.
3. **It must differ between two frames that are otherwise identical.** This is
   the constraint that is easy to miss and expensive to get wrong. Pillow's GIF
   writer drops a frame whose bytes match its predecessor and does *not* add its
   duration to the frame it kept, so an animation of repeated stills silently
   loses frames and gets shorter. The unseeded draw satisfied this by accident.
   Measured: a per-palette deterministic colour collapsed 16 of 590 animations,
   one from 24 frames to 17. Hence the per-frame offset -- ``_ordinal`` is the
   frame's position in the sequence, and it exists for this and nothing else.

The picture itself does not move, and that is the check that matters rather than
byte-stability: slot 0 is indexed only by pixels that are fully transparent, so
the colour is never drawn. Verified frame by frame over all 590 GIFs -- every
visible pixel and every alpha value identical to the output from before this
change, and no animation's frame count altered.

Partial alpha does not survive. That is the original's own caveat and it holds:
a half-transparent pixel becomes solid. The game's sprites are cut against a
fully transparent background, so nothing here is lost by it.
"""

from __future__ import annotations

from collections import defaultdict
from collections.abc import Sequence
from itertools import chain
from pathlib import Path
from typing import Any

from PIL.Image import Image

#: Steps per channel in the lattice the transparency colour is drawn from.
#: 16 gives 4,096 candidates against a palette that can hold at most 256, so the
#: search always finds one -- and the values it produces are spread across the
#: whole range rather than clustered, which keeps the colour clear of the
#: sprites' own palettes.
_LATTICE = 16

#: The gap between two lattice values, so the 16 steps span 0..255.
_STEP = 17


class TransparentAnimatedGifConverter:
    _PALETTE_SLOTSET = set(range(256))

    def __init__(
        self, img_rgba: Image, alpha_threshold: int = 0, ordinal: int = 0
    ) -> None:
        self._img_rgba = img_rgba
        self._alpha_threshold = alpha_threshold
        #: This frame's position in the animation. Only ever used to start the
        #: transparency colour's search somewhere different for each frame, so
        #: two identical frames do not get identical bytes and lose one of
        #: themselves to Pillow's duplicate-frame elision. See the module
        #: docstring's third constraint.
        self._ordinal = ordinal
        self._img_p: Image
        self._img_p_data: bytearray
        self._transparent_pixels: set[int] = set()
        self._img_p_used_palette_idxs: set[int] = set()
        self._img_p_parsedpalette: dict[int, tuple[int, ...]] = {}
        self._palette_replaces: dict[str, list[int]] = {}

    def _process_pixels(self) -> None:
        """Set the transparent pixels to the color 0."""
        # `tobytes()` rather than the original's `getdata()`, which Pillow has
        # deprecated for removal in 14. Same bytes in the same order for a mode
        # `L` channel, and it does not build 40,000 Python ints to throw away.
        self._transparent_pixels = {
            idx for idx, alpha in enumerate(
                self._img_rgba.getchannel(channel='A').tobytes())
            if alpha <= self._alpha_threshold}

    def _set_parsed_palette(self) -> None:
        """Parse the RGB palette color `tuple`s from the palette."""
        # `getpalette()` is None for an image with no palette. It cannot be
        # here -- `process()` has just converted to mode P -- but mypy cannot
        # know that and a silent `None` here would index into nothing.
        palette = self._img_p.getpalette() or []
        self._img_p_used_palette_idxs = {
            idx for pal_idx, idx in enumerate(self._img_p_data)
            if pal_idx not in self._transparent_pixels}
        self._img_p_parsedpalette = {
            idx: tuple(palette[idx * 3:idx * 3 + 3])
            for idx in self._img_p_used_palette_idxs}

    def _get_similar_color_idx(self) -> int:
        """Return a palette index with the closest similar color."""
        old_color = self._img_p_parsedpalette[0]
        dict_distance = defaultdict(list)
        for idx in range(1, 256):
            color_item = self._img_p_parsedpalette[idx]
            if color_item == old_color:
                return idx
            distance = sum((
                abs(old_color[0] - color_item[0]),  # Red
                abs(old_color[1] - color_item[1]),  # Green
                abs(old_color[2] - color_item[2])))  # Blue
            dict_distance[distance].append(idx)
        return dict_distance[sorted(dict_distance)[0]][0]

    def _remap_palette_idx_zero(self) -> None:
        """Since the first color is used in the palette, remap it."""
        free_slots = self._PALETTE_SLOTSET - self._img_p_used_palette_idxs
        new_idx = free_slots.pop() if free_slots else \
            self._get_similar_color_idx()
        self._img_p_used_palette_idxs.add(new_idx)
        self._palette_replaces['idx_from'].append(0)
        self._palette_replaces['idx_to'].append(new_idx)
        self._img_p_parsedpalette[new_idx] = self._img_p_parsedpalette[0]
        del(self._img_p_parsedpalette[0])

    def _get_unused_color(self) -> tuple[int, int, int]:
        """A colour no other entry of this palette uses.

        Walks the lattice from a point decided by the frame's ordinal and takes
        the first free candidate. Deterministic for a given frame, and different
        for two frames that hold the same picture -- both of which matter, for
        the reasons the module docstring sets out.

        Raises:
            ValueError: If every lattice colour is taken. A 256-entry palette
                cannot exhaust 4,096 candidates, so this says the palette is not
                the shape the rest of this class assumes rather than looping.
        """
        used_colors = set(self._img_p_parsedpalette.values())
        start = self._ordinal * _LATTICE
        for step in range(_LATTICE**3):
            packed = (start + step) % _LATTICE**3
            candidate = (
                packed // _LATTICE**2 * _STEP,
                packed // _LATTICE % _LATTICE * _STEP,
                packed % _LATTICE * _STEP,
            )
            if candidate not in used_colors:
                return candidate
        raise ValueError(
            f"all {_LATTICE**3} lattice colours are in use by a palette that "
            f"holds at most 256 entries"
        )

    def _process_palette(self) -> None:
        """Adjust palette to have the zeroth color set as transparent. Basically, get another palette
        index for the zeroth color."""
        self._set_parsed_palette()
        if 0 in self._img_p_used_palette_idxs:
            self._remap_palette_idx_zero()
        self._img_p_parsedpalette[0] = self._get_unused_color()

    def _adjust_pixels(self) -> None:
        """Convert the pixels into their new values."""
        if self._palette_replaces['idx_from']:
            trans_table = bytearray.maketrans(
                bytes(self._palette_replaces['idx_from']),
                bytes(self._palette_replaces['idx_to']))
            self._img_p_data = self._img_p_data.translate(trans_table)
        for idx_pixel in self._transparent_pixels:
            self._img_p_data[idx_pixel] = 0
        self._img_p.frombytes(data=bytes(self._img_p_data))

    def _adjust_palette(self) -> None:
        """Modify the palette in the new `Image`."""
        unused_color = self._get_unused_color()
        final_palette = list(chain.from_iterable(
            self._img_p_parsedpalette.get(x, unused_color) for x in range(256)))
        self._img_p.putpalette(data=final_palette)

    def process(self) -> Image:
        """Return the processed mode `P` `Image`."""
        self._img_p = self._img_rgba.convert(mode='P')
        self._img_p_data = bytearray(self._img_p.tobytes())
        self._palette_replaces = {"idx_from": [], "idx_to": []}
        self._process_pixels()
        self._process_palette()
        self._adjust_pixels()
        self._adjust_palette()
        self._img_p.info['transparency'] = 0
        self._img_p.info['background'] = 0
        return self._img_p


def _create_animated_gif(
    images: Sequence[Image], durations: int | Sequence[int]
) -> tuple[Image, dict[str, Any]]:
    """If the image is a GIF, create an its thumbnail here."""
    save_kwargs: dict[str, Any] = {}
    new_images: list[Image] = []

    for ordinal, frame in enumerate(images):
        thumbnail = frame.copy()
        thumbnail_rgba = thumbnail.convert(mode='RGBA')
        thumbnail_rgba.thumbnail(size=frame.size, reducing_gap=3.0)
        converter = TransparentAnimatedGifConverter(
            img_rgba=thumbnail_rgba, ordinal=ordinal
        )
        new_images.append(converter.process())

    output_image = new_images[0]
    save_kwargs.update(
        format='GIF',
        save_all=True,
        optimize=False,
        append_images=new_images[1:],
        duration=durations,
        disposal=2,  # Other disposals don't work
        loop=0)
    return output_image, save_kwargs


def save_transparent_gif(images: Sequence[Image], durations: int | Sequence[int], save_file: Path) -> None:
    """Creates a transparent GIF, adjusting to avoid transparency issues that are present in the PIL library

    Note that this does NOT work for partial alpha. The partial alpha gets discarded and replaced by solid colors.

    Parameters:
        images: a list of PIL Image objects that compose the GIF frames
        durations: an int or List[int] that describes the animation durations for the frames of this GIF
        save_file: A filename (string), pathlib.Path object or file object. (This parameter corresponds
                   and is passed to the PIL.Image.save() method.)
    Returns:
        Image - The PIL Image object (after first saving the image to the specified target)
    """
    root_frame, save_args = _create_animated_gif(images, durations)
    root_frame.save(save_file, **save_args)