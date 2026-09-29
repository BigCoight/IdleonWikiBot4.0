"""The star chart and the constellations, from the game's own pictures.

**The star chart** is a screen of three tabs. Opening a tab, the screen attaches
``SignBG<t>.png`` at (6, 37) and ``StarTitle<t>.png`` at (16, 341), then each
sign's icon at its ``SSignInfoUI`` x and y: ``SignStar<state><a|b|c>.png`` for
the tab's letter, and the larger ``SignStar<A|B|C><state>.png`` for the sign in
row 21, 9 or 15 of the tab, its cosmos. State 2 is an unlocked sign. The tabs
hold ``SSignInfoUI`` rows 0-33, 34-63 and 64-93.

**A constellation** is not on the chart: entering a map, the game creates an
actor with the animation ``StarSign`` at (x - 8, y - 40) of that map's scene,
showing frame 2i, or 2i + 1 once done, i being the constellation's row in
``StarQuests``. The frames are 36 x 36 cells of ``sprite-54-41.png``, twelve to
a row. On the world map, a constellation is drawn at its map's node.

Two forms are built, for the maintainer to choose between:

1. **Generated pictures**, W7's way: the chart with every sign unlocked and
   labelled, and a world's map with each constellation's picture and name at its
   map's node, labels drawn in.
2. **Pictures for a module to draw on**: the chart's background, the sign icons,
   and each constellation's picture, which ``Module:StarSigns`` and
   ``Module:AreaMapDisplay`` place from data.

The placements exist only in the screens' code, so they are constants here, and
a test compares them with the bundle's own text. **The same build always gives
the same bytes.**
"""

from __future__ import annotations

import io
from collections.abc import Sequence
from dataclasses import dataclass

from PIL import Image, ImageDraw, ImageFont

from idleonwikibot.core.wiki import world_maps
from idleonwikibot.core.wiki.files import ImageIndex
from idleonwikibot.core.wiki.world_maps import Picture


@dataclass(frozen=True)
class Chart:
    """One tab of the star chart."""

    #: The wiki's name for the chart.
    name: str
    #: The tab, counted from 1, as the screen's picture names count it.
    tab: int
    #: The tab's letter in its icons' names.
    letter: str
    #: Its first ``SSignInfoUI`` row, and how many rows it holds.
    first: int
    rows: int
    #: The row, within the tab, drawn with the larger cosmos icon, and that
    #: icon's size, which differs from chart to chart.
    cosmos: int
    cosmos_size: tuple[int, int]

    @property
    def background(self) -> str:
        return f"assets/data/SignBG{self.tab}.png"

    @property
    def title(self) -> str:
        return f"assets/data/StarTitle{self.tab}.png"

    def icon(self, row: int, state: int = 2) -> str:
        """The icon the screen draws for the sign in a row, in a state."""
        if row - self.first == self.cosmos:
            return f"assets/data/SignStar{self.letter.upper()}{state}.png"
        return f"assets/data/SignStar{state}{self.letter}.png"

    def holds(self, row: int) -> bool:
        return self.first <= row < self.first + self.rows


CHARTS = (
    Chart("Chronus", 1, "a", 0, 34, 21, (38, 34)),
    Chart("Hydron", 2, "b", 34, 30, 9, (46, 42)),
    Chart("Seraph", 3, "c", 64, 30, 15, (46, 42)),
)

#: Where the screen attaches the chart's background and its title.
BACKGROUND_AT = (6, 37)
TITLE_AT = (16, 341)

#: The sizes of the chart's picture and a sign's icon (a cosmos icon's is its
#: chart's), which the data page publishes for the module; the command refuses a
#: build whose pictures differ.
PICTURE = (948, 397)
ICON = (30, 30)

#: The constellations' frames: the sheet, a cell's size, and cells to a row.
FRAMES = "assets/graphics/1x/sprite-54-41.png"
FRAME = 36
ACROSS = 12

#: The upload summary's source for a chart picture.
CHART_SOURCE = "generated from the star chart screen's pictures"

#: A label's text and outline, and the gap between a picture and its label.
INK, OUTLINE = (255, 255, 255, 255), (0, 0, 0, 255)
GAP = 1


@dataclass(frozen=True)
class Sign:
    """What a chart needs of one sign: its row, where it is drawn, its label."""

    row: int
    x: int
    y: int
    label: str = ""


@dataclass(frozen=True)
class Constellation:
    """What a map needs of one constellation."""

    #: Its row in ``StarQuests``, which picks its frames.
    row: int
    #: The game's name for it, ``A-1``.
    label: str
    #: The centre of its map's node on the world's picture.
    x: int
    y: int


def sign_at(x: int, y: int) -> tuple[int, int]:
    """A sign's icon on the chart's picture, for its ``SSignInfoUI`` x and y."""
    return x - BACKGROUND_AT[0], y - BACKGROUND_AT[1]


def background(chart: Chart, images: ImageIndex) -> Picture:
    """The chart's background with its title: the picture a module draws on."""
    picture = _open(images, chart.background)
    picture.alpha_composite(_open(images, chart.title), sign_at(*TITLE_AT))
    return Picture(
        f"{chart.name} Star Chart Background.png", _png(picture),
        (chart.background, chart.title), "as the star chart screen draws the tab before its signs",
        CHART_SOURCE,
    )


def chart_picture(chart: Chart, signs: Sequence[Sign], images: ImageIndex) -> Picture:
    """The chart with every sign unlocked and labelled: the generated form."""
    picture = _open(images, chart.background)
    picture.alpha_composite(_open(images, chart.title), sign_at(*TITLE_AT))
    used = [chart.background, chart.title]
    for sign in sorted(signs, key=lambda one: one.row):
        if not chart.holds(sign.row):
            continue
        key = chart.icon(sign.row)
        icon = _open(images, key)
        x, y = sign_at(sign.x, sign.y)
        picture.alpha_composite(icon, (x, y))
        if key not in used:
            used.append(key)
        if sign.label:
            _label(picture, sign.label, x + icon.width // 2, y + icon.height + GAP)
    return Picture(
        f"{chart.name} Star Chart.png", _png(picture), tuple(used),
        "as the star chart screen draws the tab with every sign unlocked, each labelled with the wiki's number",
        CHART_SOURCE,
    )


def icons(images: ImageIndex) -> list[Picture]:
    """The unlocked sign icons, as the game's own files."""
    out = []
    for chart in CHARTS:
        for key in (chart.icon(chart.first + 1), chart.icon(chart.first + chart.cosmos)):
            out.append(Picture(key.rsplit("/", 1)[-1], _bytes(images, key), (key,), "the game's own picture",
                               "the star chart screen's own picture"))
    return out


def frame(row: int, images: ImageIndex, done: bool = True) -> Image.Image:
    """A constellation's picture: frame 2i, or 2i + 1 once done."""
    sheet = _open(images, FRAMES)
    index = 2 * row + (1 if done else 0)
    x, y = (index % ACROSS) * FRAME, (index // ACROSS) * FRAME
    return sheet.crop((x, y, x + FRAME, y + FRAME))


def frames(constellations: Sequence[Constellation], images: ImageIndex) -> list[Picture]:
    """Each constellation's own picture, done."""
    return [
        Picture(
            f"Constellation {one.label}.png", _png(frame(one.row, images)), (FRAMES,),
            f"frame {2 * one.row + 1} of the StarSign animation, the constellation once done",
            "cut from the StarSign animation's frames",
        )
        for one in constellations
    ]


def world_picture(
    world: int, constellations: Sequence[Constellation], images: ImageIndex, name: str
) -> Picture:
    """A world's map with each constellation at its map's node: the generated form."""
    background = world_maps.BACKGROUND.format(world)
    picture = _open(images, background)
    for layer, at in world_maps.LAYERS.get(world, ()):
        picture.alpha_composite(_open(images, layer), (at[0] - world_maps.BACKGROUND_AT[0],
                                                       at[1] - world_maps.BACKGROUND_AT[1]))
    for one in constellations:
        picture.alpha_composite(frame(one.row, images), (one.x - FRAME // 2, one.y - FRAME // 2))
        _label(picture, one.label, one.x, one.y + FRAME // 2 + GAP)
    return Picture(
        name, _png(picture), (background, FRAMES),
        "the world map with each constellation's picture at its map's node, named as the game names it",
        "generated from the world map's picture and the StarSign animation's frames",
    )


def _label(picture: Image.Image, text: str, centre_x: int, top: int) -> None:
    """White text outlined in black, centred under a point."""
    draw = ImageDraw.Draw(picture)
    font = ImageFont.load_default(size=11)
    draw.text((centre_x, top), text, font=font, fill=INK, anchor="mt", stroke_width=2, stroke_fill=OUTLINE)


def _bytes(images: ImageIndex, key: str) -> bytes:
    if key not in images.written:
        raise FileNotFoundError(f"{key} is not in the images export {images.root}")
    return (images.root / images.written[key]).read_bytes()


def _open(images: ImageIndex, key: str) -> Image.Image:
    if key not in images.written:
        raise FileNotFoundError(f"{key} is not in the images export {images.root}")
    return Image.open(images.root / images.written[key]).convert("RGBA")


def _png(picture: Image.Image) -> bytes:
    out = io.BytesIO()
    picture.save(out, format="PNG")
    return out.getvalue()
