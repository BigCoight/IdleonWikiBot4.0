"""How the Caverns page writes the game's values.

Every value is read through a repository. Text is published as the game writes
it, with the underscore made a space; every other mark (``{`` ``}`` ``@`` ``|``
``$``) is left for the module to draw.
"""

from __future__ import annotations

from idleonwikibot.models.types import GameText

#: A name the game gives a cavern it has not made yet.
UNMADE = "BRUH"


def game(text: object) -> str:
    """A text field as the game ships it: `GameText.raw`, underscores and all.

    The readable form (``str(field)``) also drops ``|`` and trims, which the
    tables read through this do not.
    """
    return text.raw if isinstance(text, GameText) else str(text)


def said(text: object) -> str:
    """The game's text with the underscore made a space, and nothing else."""
    return str(text).replace("_", " ")


def number(text: object) -> float | int:
    """A number the game stores as a string: whole where it is whole."""
    value = float(str(text))
    return int(value) if value.is_integer() else value
