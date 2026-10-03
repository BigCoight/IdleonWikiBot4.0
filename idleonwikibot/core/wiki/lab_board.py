"""The Laboratory's mainframe board, from the game's own pictures.

Drawn the way the star charts are (decision 423 of the area maps): the board's
background is one picture and ``Module:Laboratory``'s ``p.board`` places every
node and jewel on it from data. The pictures here are the game's:

- **The background**: the screen's two parallax layers, ``LabBGa0`` with
  ``LabBGa1`` over it, each 1000 px wide. The screen scrolls them slower than the
  board, so it never shows the whole board at once; the picture repeats them
  across the board's width.
- **A node**: its frame ``LabBonusB0`` with its icon ``LabBonus<i>`` inset, as
  the screen attaches them.
- **A jewel**: ``ConsoleJwl<i>``, as it is.
- **The Prism**, where every connection starts: ``Prism``.

**The same build always gives the same bytes.**
"""

from __future__ import annotations

import io

from PIL import Image

from idleonwikibot.core.wiki.files import ImageIndex
from idleonwikibot.core.wiki.world_maps import Picture

LAYERS = ("assets/data/LabBGa0.png", "assets/data/LabBGa1.png")
FRAME = "assets/data/LabBonusB0.png"
PRISM = "assets/data/Prism.png"

#: The background layers' height, which ``Module:Laboratory`` sizes the board by:
#: ``wiki-lab-board`` refuses a build whose layers are another.
HEIGHT = 416

#: The wiki's names for the board's pictures.
BACKGROUND_FILE = "Laboratory Mainframe Background.png"
PRISM_FILE = "Laboratory Mainframe Prism.png"
SOURCE = "generated from the Laboratory mainframe screen's pictures"


def node_icon(number: int) -> str:
    return f"assets/data/LabBonus{number}.png"


def jewel_icon(number: int) -> str:
    return f"assets/data/ConsoleJwl{number}.png"


def node_file(name: str) -> str:
    """A node's picture on the wiki."""
    return f"Laboratory Mainframe {name}.png"


def jewel_file(name: str) -> str:
    """A jewel's picture on the wiki."""
    return f"Laboratory Mainframe {name}.png"


def _open(images: ImageIndex, key: str) -> Image.Image:
    found = images.asset(key)
    if found.path is None:
        raise FileNotFoundError(found.problem)
    return Image.open(found.path).convert("RGBA")


def _png(picture: Image.Image) -> bytes:
    out = io.BytesIO()
    picture.save(out, format="PNG", optimize=True)
    return out.getvalue()


def size(images: ImageIndex, key: str) -> tuple[int, int]:
    """A picture's width and height."""
    width, height = _open(images, key).size
    return width, height


def background(images: ImageIndex, width: int) -> Picture:
    """The two layers composed, then repeated to ``width``."""
    layer = _open(images, LAYERS[0])
    layer.alpha_composite(_open(images, LAYERS[1]))
    out = Image.new("RGBA", (width, layer.height))
    for x in range(0, width, layer.width):
        out.alpha_composite(layer, (x, 0))
    how = f"the mainframe screen's two background layers, the second over the first, repeated across {width} px"
    return Picture(BACKGROUND_FILE, _png(out), LAYERS, how, SOURCE)


def node(images: ImageIndex, number: int, name: str, inset: int) -> Picture:
    """A node: its frame with its icon ``inset`` in from the frame's corner."""
    framed = _open(images, FRAME)
    framed.alpha_composite(_open(images, node_icon(number)), (inset, inset))
    how = f"the node's icon inside its frame, {inset} px in, as the mainframe screen attaches them"
    return Picture(node_file(name), _png(framed), (FRAME, node_icon(number)), how, SOURCE)


def jewel(images: ImageIndex, number: int, name: str) -> Picture:
    """A jewel's own picture."""
    key = jewel_icon(number)
    return Picture(jewel_file(name), _png(_open(images, key)), (key,), "the game's own picture", SOURCE)


def prism(images: ImageIndex) -> Picture:
    """The Prism's own picture."""
    return Picture(PRISM_FILE, _png(_open(images, PRISM)), (PRISM,), "the game's own picture", SOURCE)
