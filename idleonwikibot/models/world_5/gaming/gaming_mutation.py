"""One gaming plant mutation."""

from __future__ import annotations

from idleonwikibot.models._core.base import Model
from idleonwikibot.models._core.types import Count, DisplayText, Numeric


class GamingMutation(Model):
    """What one of the nine gaming plant mutations does.

    ``RandoListo2[0]`` holds one description per mutation, in the order the
    gaming screen numbers them. The game splits each on ``|`` into the lines it
    draws, and ``₣`` in the text is its glyph for Bits.

    **The mutation's name is not in the game's data.** Mutations are drawn as
    pictures; no list holds `Fungi` or `Bonsai`. A name comes from an override,
    never from this row.
    """

    #: The mutation's number, which the gaming screen's selection holds.
    index: Count
    description: DisplayText
    #: `RandoListo2[3][2 * index]`: the x at which the gaming screen draws its
    #: selection mark on this mutation.
    mark_x: Numeric
    #: `RandoListo2[3][2 * index + 1]`: the y of the same mark.
    mark_y: Numeric

    class Meta:
        match_on = "index"
        hide = ("index",)

    def render(self) -> str:
        return str(self.description)
