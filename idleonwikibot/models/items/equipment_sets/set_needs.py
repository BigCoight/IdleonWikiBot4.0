"""What an equipment set needs worn: its armour piece by piece, then so many of its tools and of its weapons."""

from __future__ import annotations

from pydantic import Field

from idleonwikibot.models._core.base import Model
from idleonwikibot.models._core.types import Count, ItemId, titlecase
from idleonwikibot.models.items.equipment_sets.equipment_set import EquipmentSet


class SetChoice(Model):
    """One item a set's tools or weapons may be."""

    name: ItemId


class SetNeed(Model):
    """One thing a set needs worn: an armour piece (``item``, ``name`` the piece), or ``count`` of its
    ``of`` list, ``tool`` or ``weapon`` (``some``, ``choices`` the list)."""

    kind: str
    name: ItemId | None
    choices: list[SetChoice]
    count: Count = Field(default=0, exclude=True)
    of: str | None = Field(default=None, exclude=True)


class SetNeeds(Model):
    """A set as the game's screen lists it: what it needs worn, and from its set (held, not published) its
    name, its bonus's words and its value."""

    of_set: EquipmentSet = Field(exclude=True)
    needs: list[SetNeed]

    def derived(self) -> dict[str, object]:
        """The set's name as a title (``COPPER_SET`` is ``Copper Set``), its bonus's words and value."""
        return {"name": titlecase(self.of_set.name), "text": self.of_set.description, "bonus": self.of_set.bonus_value}
