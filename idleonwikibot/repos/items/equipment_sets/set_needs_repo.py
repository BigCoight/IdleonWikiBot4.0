"""What each equipment set needs worn, in the game's display order."""

from __future__ import annotations

from idleonwikibot.models._core.types import ItemId
from idleonwikibot.models.items.equipment_sets.equipment_set import EquipmentSet
from idleonwikibot.models.items.equipment_sets.set_needs import (
    SetChoice,
    SetNeed,
    SetNeeds,
)
from idleonwikibot.repos._core.base import Repository
from idleonwikibot.repos._core.places import Place
from idleonwikibot.repos.items.equipment_sets.equipment_set_repo import EquipmentSetRepo


def some(count: int, choices: list[str], of: str) -> list[SetNeed]:
    """``count`` of a set's tools (or weapons), the choices with it; none where it needs none."""
    if not count or not choices:
        return []
    return [SetNeed(kind="some", name=None, choices=[SetChoice(name=ItemId(one)) for one in choices], count=count, of=of)]


def shown_at(one: EquipmentSet) -> int:
    """Where the game's screen lists a set."""
    return one.display_order


class SetNeedsRepo(Repository[SetNeeds]):
    """Each set of `EquipmentSetRepo` in the order the game's screen lists them, keyed by its name: every
    armour piece worn, then its ``tools_required`` of its tools and ``weapons_required`` of its weapons."""

    place = Place("Equipment Sets", plumbing=True)

    sets: EquipmentSetRepo

    def build(self) -> None:
        for one in sorted(self.sets.as_list, key=shown_at):
            needs = [SetNeed(kind="item", name=ItemId(item), choices=[]) for item in one.armour]
            needs += some(one.tools_required, one.tools, "tool") + some(one.weapons_required, one.weapons, "weapon")
            self.add(one.name, SetNeeds(of_set=one, needs=needs))
