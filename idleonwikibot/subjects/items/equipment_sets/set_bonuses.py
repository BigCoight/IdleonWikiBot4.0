"""``Module:SetBonuses/data.json``: every equipment set and the bonus it gives (`SetNeedsRepo`): its armour
(all worn), so many of its tools and weapons (``1 tool`` of the choices listed), and its bonus's words with
the value its mark stands for."""

from __future__ import annotations

from idleonwikibot.core.wiki import declare as d
from idleonwikibot.core.wiki.source import Source
from idleonwikibot.core.wiki.words import counted
from idleonwikibot.models._core.types import ItemId
from idleonwikibot.models.items.equipment_sets.set_needs import SetChoice, SetNeed
from idleonwikibot.repos.items.equipment_sets import index as sets


class NeedShown(d.Shown[SetNeed]):
    """A need with its heading: ``1 tool`` over a set's choices, none over an armour piece."""

    kind: str
    name: ItemId | None
    head: str | None
    choices: list[SetChoice]

    @classmethod
    def of(cls, one: SetNeed, source: Source, **given: object) -> NeedShown:
        return super().of(one, source, head=counted(one.count, one.of))


class SetShown(d.Shown[sets.SetNeeds]):
    """A set, each need headed."""

    needs: list[NeedShown]


class SetBonuses(d.Subject):
    """Each set's pieces, the tools and weapons it needs, and its bonus."""

    place = d.Place("Equipment Sets")

    sets = d.Table(sets.SetNeedsRepo, key="name", row=SetShown, notes=False)
