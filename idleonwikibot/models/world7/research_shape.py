"""One shape of the Research grid."""

from __future__ import annotations

from idleonwikibot.models._core.base import Model
from idleonwikibot.models._core.types import Count, DisplayText, Numeric


class ResearchShape(Model):
    """A Research grid shape: its name, its effect, and its outline.

    Five entries of the composite ``Research`` list, in step: the outline in
    ``[0]`` and ``[1]``, the name in ``[3]``, the effect in ``[4]`` and the
    number the effect uses in ``[5]``.

    **Not every shape multiplies.** Most say ``Multiplies highlighted bonuses by
    }x``, which the game's ``Grid_Bonus`` rule fills with ``1 + bonus / 100``;
    two say ``+{% Research EXP per highlighted bonus`` and grant experience
    instead. The effect text says which, and :attr:`bonus` means what that text
    says.
    """

    #: The position in ``Research[3]``, from 0. The shape's picture is
    #: ``ResShape<index>``.
    index: Count
    name: DisplayText
    description: DisplayText
    bonus: Numeric
    #: The line the screen writes under the shape when it is picked
    #: (``research_shape_text``): ``Multiplies Grid Bonuses by 1.25x``. ``None``
    #: where the build's code was not read.
    screen_text: DisplayText | None = None
    #: The outline, as ``x,y`` points separated by ``;``.
    vertices: str
    #: The outline's width and height, as ``w,h``; half of each is the centre
    #: the shape rotates about.
    size: str

    class Meta:
        match_on = "name"
        hide = ("index",)

    def render(self) -> str:
        return str(self.name)
