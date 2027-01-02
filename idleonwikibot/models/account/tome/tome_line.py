"""One line of the Tome."""

from __future__ import annotations

from idleonwikibot.models._core.base import Model
from idleonwikibot.models._core.types import Count, DisplayText, MaybeNumeric


class TomeLine(Model):
    """A tome line: what it counts, and how that becomes a score.

    ``ui_position`` comes from `NinjaInfo[32]`, which the game annotates as
    `isTomeUnlocked` and which holds the order the interface lists these in. A
    line the game does not list keeps a position past the end of that list
    rather than colliding at zero.
    """

    name: DisplayText
    #: The line's place in `Tome`, from 0: the rules' argument.
    index: Count = 0
    key_quantity: Count
    #: The shape's name, or empty where the game's number names none this
    #: knows. **A line is published either way**: the name, the quantity and
    #: the total are still the game's, and dropping the line would take a new
    #: metric off the page entirely rather than showing it without its shape.
    scaling: DisplayText = ""
    #: The game's own number for the shape, kept whether or not it is named.
    scaling_id: Count = 0
    total_value: Count
    #: `filler` on most rows, a number on the rest.
    decimal_display: MaybeNumeric = None
    description: DisplayText = ""
    #: What the screen says about the line when it is tapped; empty where it
    #: says nothing.
    explanation: DisplayText = ""
    ui_position: Count = 0

    class Meta:
        match_on = "name"
        #: Where the line sits in the tome's own interface.
        hide = ("ui_position", "scaling_id", "index")
        show = ("key_quantity",)
        follows = {"description": ("explanation",)}

    def render(self) -> str:
        return str(self.name)
