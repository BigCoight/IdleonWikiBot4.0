"""One equipment set and what wearing it gives."""

from __future__ import annotations

from idleonwikibot.models._core.base import Model
from idleonwikibot.models._core.bonus_face import GivesItsValue
from idleonwikibot.models._core.term_row import WordsInDescription
from idleonwikibot.models._core.types import Count, DisplayText, Numeric


class EquipmentSet(GivesItsValue, Model, WordsInDescription):
    """A set: its three item lists, how much of it is needed, and the bonus.

    The section holds a set as four lists -- armour, tools, weapons, and a
    metadata row -- so this is assembled by the repository rather than declared
    as columns. A list holding the game's `none` is empty here.
    """

    name: str
    display_order: Count = 0

    armour: list[str] = []
    tools: list[str] = []
    weapons: list[str] = []

    #: How many of the tools and weapons must be worn for the bonus.
    tools_required: Count = 0
    weapons_required: Count = 0
    bonus_value: Numeric = 0
    #: The game writes the bonus twice, wrapped for two different widths.
    description: DisplayText = ""
    description_wide: DisplayText = ""

    class Meta:
        match_on = "name"
        hide = ("display_order",)

    def render(self) -> str:
        return f"{self.name}: {self.description}"

